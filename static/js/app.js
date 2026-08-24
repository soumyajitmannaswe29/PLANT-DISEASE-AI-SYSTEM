/**
 * 🌿 PLANT DOCTOR AI - FRONTEND APPLICATION JAVASCRIPT
 * Handles native camera capture, gallery selection, drag-and-drop,
 * client validation, async neural inference, result rendering, and AI chat.
 */

document.addEventListener('DOMContentLoaded', () => {
    // State management - Purged "Tomato___healthy" default
    let selectedFile = null;
    let currentDetectedDisease = "General___Plant_Care";
    let currentDetectedName = "General Plant Care";
    let chatHistory = [];
    let isAnalyzing = false;
    let isChatting = false;

    // DOM Elements - Inputs
    const fileInput = document.getElementById('file-input');
    const cameraInput = document.getElementById('camera-input');
    const galleryInput = document.getElementById('gallery-input');
    const dropzone = document.getElementById('dropzone');
    const btnBrowse = document.getElementById('btn-browse');

    // DOM Elements - Mobile Buttons
    const btnMobileCamera = document.getElementById('btn-mobile-camera');
    const btnMobileGallery = document.getElementById('btn-mobile-gallery');

    // DOM Elements - Preview
    const previewContainer = document.getElementById('preview-container');
    const previewImage = document.getElementById('preview-image');
    const previewFilename = document.getElementById('preview-filename');
    const previewFilesize = document.getElementById('preview-filesize');
    const btnChangeImage = document.getElementById('btn-change-image');
    const btnRemoveImage = document.getElementById('btn-remove-image');
    const btnAnalyze = document.getElementById('btn-analyze');
    const analyzingOverlay = document.getElementById('analyzing-overlay');

    // DOM Elements - Results
    const resultsSection = document.getElementById('results-section');
    const resultMainImg = document.getElementById('result-main-image');
    const resultStatusBadge = document.getElementById('result-status-badge');
    const resultPlantBadge = document.getElementById('result-plant-badge');
    const resultCategoryBadge = document.getElementById('result-category-badge');
    const resultConfidenceCategoryBadge = document.getElementById('result-confidence-category-badge');
    const resultEngineBadge = document.getElementById('result-engine-badge');
    const resultWarningBanner = document.getElementById('result-warning-banner');
    const resultWarningText = document.getElementById('result-warning-text');
    const topCandidatesCard = document.getElementById('top-candidates-card');
    const resultCandidatesList = document.getElementById('result-candidates-list');
    const resultTitle = document.getElementById('result-title');
    const resultConfidenceVal = document.getElementById('result-confidence-val');
    const resultConfidenceBar = document.getElementById('result-confidence-bar');
    const resultOverview = document.getElementById('result-overview');
    const resultSymptomsList = document.getElementById('result-symptoms-list');
    const resultCausesList = document.getElementById('result-causes-list');
    const resultTreatmentList = document.getElementById('result-treatment-list');
    const resultPreventionList = document.getElementById('result-prevention-list');
    const resultAdvice = document.getElementById('result-advice');
    const btnAnalyzeAnother = document.getElementById('btn-analyze-another');
    const btnScrollToChat = document.getElementById('btn-scroll-to-chat');

    // DOM Elements - Gemini Vision
    const btnRunVision = document.getElementById('btn-run-vision');
    const visionResultContent = document.getElementById('vision-result-content');
    const visionLoading = document.getElementById('vision-loading');
    let lastUploadedImagePath = "";

    // DOM Elements - Chatbot
    const chatContextBadge = document.getElementById('chat-context-badge');
    const chatMessages = document.getElementById('chat-messages');
    const chatTyping = document.getElementById('chat-typing');
    const chatSuggestions = document.getElementById('chat-suggestions');
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');

    // DOM Elements - Navigation
    const mobileMenuToggle = document.getElementById('mobile-menu-toggle');
    const mobileNavDrawer = document.getElementById('mobile-nav-drawer');

    if (mobileMenuToggle && mobileNavDrawer) {
        mobileMenuToggle.addEventListener('click', () => {
            mobileNavDrawer.classList.toggle('open');
        });

        document.querySelectorAll('.mobile-nav-link').forEach(link => {
            link.addEventListener('click', () => {
                mobileNavDrawer.classList.remove('open');
            });
        });
    }

    if (btnBrowse) {
        btnBrowse.addEventListener('click', (e) => {
            e.stopPropagation();
            fileInput.click();
        });
    }

    if (dropzone) {
        dropzone.addEventListener('click', () => fileInput.click());

        ['dragenter', 'dragover'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.add('dragover');
            });
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                e.stopPropagation();
                dropzone.classList.remove('dragover');
            });
        });

        dropzone.addEventListener('drop', (e) => {
            const dt = e.dataTransfer;
            const files = dt.files;
            if (files && files.length > 0) {
                handleFileSelection(files[0]);
            }
        });
    }

    if (btnMobileCamera && cameraInput) {
        btnMobileCamera.addEventListener('click', () => {
            cameraInput.click();
        });
    }

    if (btnMobileGallery && galleryInput) {
        btnMobileGallery.addEventListener('click', () => {
            galleryInput.click();
        });
    }

    [fileInput, cameraInput, galleryInput].forEach(input => {
        if (input) {
            input.addEventListener('change', (e) => {
                if (e.target.files && e.target.files.length > 0) {
                    handleFileSelection(e.target.files[0]);
                }
            });
        }
    });

    function formatFileSize(bytes) {
        if (bytes < 1024) return bytes + ' B';
        if (bytes < 1024 * 1024) return (bytes / 1024).toFixed(1) + ' KB';
        return (bytes / (1024 * 1024)).toFixed(2) + ' MB';
    }

    function handleFileSelection(file) {
        const validTypes = ['image/jpeg', 'image/jpg', 'image/png', 'image/webp'];
        if (!validTypes.includes(file.type.toLowerCase()) && !file.name.match(/\.(jpg|jpeg|png|webp)$/i)) {
            showToast("Invalid file format. Please choose a JPG, PNG, or WEBP photo.", "error");
            return;
        }

        if (file.size > 15 * 1024 * 1024) {
            showToast("File is too large. Maximum supported image size is 15MB.", "error");
            return;
        }

        selectedFile = file;

        const reader = new FileReader();
        reader.onload = (e) => {
            previewImage.src = e.target.result;
            previewFilename.textContent = file.name || "leaf_photo.jpg";
            previewFilesize.textContent = formatFileSize(file.size);
            
            previewContainer.classList.add('active');
            dropzone.style.display = 'none';
            if (document.querySelector('.mobile-input-bar')) {
                document.querySelector('.mobile-input-bar').style.display = 'none';
            }

            previewContainer.scrollIntoView({ behavior: 'smooth', block: 'center' });
        };
        reader.readAsDataURL(file);
    }

    if (btnChangeImage) {
        btnChangeImage.addEventListener('click', () => {
            fileInput.click();
        });
    }

    if (btnRemoveImage) {
        btnRemoveImage.addEventListener('click', () => {
            resetUploadState();
        });
    }

    function resetUploadState() {
        selectedFile = null;
        fileInput.value = "";
        if (cameraInput) cameraInput.value = "";
        if (galleryInput) galleryInput.value = "";
        
        previewContainer.classList.remove('active');
        dropzone.style.display = 'block';
        if (document.querySelector('.mobile-input-bar')) {
            document.querySelector('.mobile-input-bar').style.display = 'grid';
        }
    }

    if (btnAnalyze) {
        btnAnalyze.addEventListener('click', async () => {
            if (!selectedFile || isAnalyzing) return;

            isAnalyzing = true;
            btnAnalyze.disabled = true;
            analyzingOverlay.classList.add('active');

            const formData = new FormData();
            formData.append('img', selectedFile);

            try {
                const response = await fetch('/upload/', {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'Accept': 'application/json'
                    }
                });

                const data = await response.json();

                if (!response.ok || !data.success) {
                    throw new Error(data.error || "Prediction request failed.");
                }

                renderPredictionResults(data.imagepath, data.prediction);
                showToast("Analysis complete! Plant diagnosis generated.", "success");

            } catch (err) {
                console.error("[Plant Doctor AI] Analysis error:", err);
                showToast(err.message || "Failed to analyze leaf image. Please try again.", "error");
            } finally {
                isAnalyzing = false;
                btnAnalyze.disabled = false;
                analyzingOverlay.classList.remove('active');
            }
        });
    }

    function renderPredictionResults(imagePath, pred) {
        // Sync state strictly with predicted disease
        currentDetectedDisease = pred.raw_name || pred.display_name || "General___Plant_Care";
        currentDetectedName = pred.display_name || "Plant Condition";
        lastUploadedImagePath = imagePath;

        if (visionResultContent) {
            visionResultContent.innerHTML = "";
            visionResultContent.style.display = "none";
        }
        if (visionLoading) {
            visionLoading.style.display = "none";
        }
        if (btnRunVision) {
            btnRunVision.disabled = false;
            btnRunVision.style.display = "block";
        }

        resultMainImg.src = imagePath;

        resultStatusBadge.className = 'status-badge ' + (pred.status || 'diseased');
        if (pred.status === 'healthy') {
            resultStatusBadge.innerHTML = '✅ Healthy Foliage';
        } else if (pred.status === 'invalid') {
            resultStatusBadge.innerHTML = '⚠️ Non-Leaf Object';
        } else {
            resultStatusBadge.innerHTML = '🌿 Disease Detected';
        }

        resultPlantBadge.textContent = pred.plant || "Plant";
        resultCategoryBadge.textContent = pred.category || "Condition";
        
        const confVal = pred.confidence !== undefined ? parseFloat(pred.confidence) : 92.0;

        // Confidence Category Badge
        if (resultConfidenceCategoryBadge) {
            const cat = pred.confidence_category || (confVal >= 90 ? "High Confidence" : (confVal >= 70 ? "Good Confidence" : (confVal >= 50 ? "Moderate Confidence" : "Low Confidence")));
            resultConfidenceCategoryBadge.textContent = cat;
            if (confVal < 50) {
                resultConfidenceCategoryBadge.style.color = "#991b1b";
                resultConfidenceCategoryBadge.style.background = "#fee2e2";
                resultConfidenceCategoryBadge.style.borderColor = "#fca5a5";
            } else if (confVal < 70) {
                resultConfidenceCategoryBadge.style.color = "#92400e";
                resultConfidenceCategoryBadge.style.background = "#fef3c7";
                resultConfidenceCategoryBadge.style.borderColor = "#fde68a";
            } else {
                resultConfidenceCategoryBadge.style.color = "#065f46";
                resultConfidenceCategoryBadge.style.background = "rgba(16, 185, 129, 0.12)";
                resultConfidenceCategoryBadge.style.borderColor = "rgba(16, 185, 129, 0.25)";
            }
        }

        // Engine Badge
        if (resultEngineBadge) {
            const isCloud = (pred.ai_engine || "").toLowerCase().includes("gemini");
            if (isCloud) {
                resultEngineBadge.style.color = "#0e7490";
                resultEngineBadge.style.background = "rgba(14, 116, 144, 0.1)";
                resultEngineBadge.style.borderColor = "rgba(14, 116, 144, 0.25)";
                resultEngineBadge.innerHTML = `🤖 Powered by ${pred.ai_engine || "Gemini AI"}`;
            } else {
                resultEngineBadge.style.color = "#9a3412";
                resultEngineBadge.style.background = "rgba(251, 146, 60, 0.15)";
                resultEngineBadge.style.borderColor = "rgba(251, 146, 60, 0.35)";
                resultEngineBadge.innerHTML = `🧠 Powered by Local CNN (Offline Fallback)`;
            }
        }

        // Quality & Confidence Warnings
        if (resultWarningBanner && resultWarningText) {
            let warnHtml = "";
            if (pred.confidence_warning) {
                warnHtml += `<div style="margin-bottom: 0.25rem;">⚠️ <strong>Diagnostic Notice:</strong> ${pred.confidence_warning}</div>`;
            }
            if (pred.quality_warnings && pred.quality_warnings.length > 0) {
                pred.quality_warnings.forEach(qw => {
                    warnHtml += `<div style="margin-bottom: 0.25rem;">📸 <strong>Photo Quality:</strong> ${qw}</div>`;
                });
            }
            if (warnHtml) {
                resultWarningText.innerHTML = warnHtml;
                resultWarningBanner.style.display = "block";
            } else {
                resultWarningBanner.style.display = "none";
            }
        }

        // Top Candidates Neural Distribution
        if (topCandidatesCard && resultCandidatesList) {
            if (pred.top_candidates && pred.top_candidates.length > 0) {
                resultCandidatesList.innerHTML = "";
                pred.top_candidates.forEach(cand => {
                    const li = document.createElement('li');
                    li.innerHTML = `<strong>${cand.display_name || cand.label}</strong>: ${cand.confidence}% probability`;
                    resultCandidatesList.appendChild(li);
                });
                topCandidatesCard.style.display = "block";
            } else {
                topCandidatesCard.style.display = "none";
            }
        }

        resultTitle.textContent = pred.display_name;
        
        resultConfidenceVal.textContent = confVal.toFixed(1) + '%';
        resultConfidenceBar.style.width = '0%';
        setTimeout(() => {
            resultConfidenceBar.style.width = Math.min(confVal, 100) + '%';
        }, 100);

        resultOverview.textContent = pred.description || "Diagnosis details unavailable.";

        populateList(resultSymptomsList, pred.symptoms);
        populateList(resultCausesList, pred.causes);
        populateList(resultTreatmentList, pred.treatment);
        populateList(resultPreventionList, pred.prevention);

        resultAdvice.textContent = pred.professional_advice || "Consult your local agricultural extension service for specific local recommendations.";

        resultsSection.classList.add('active');
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });

        updateChatbotContext(pred);
    }

    if (btnRunVision) {
        btnRunVision.addEventListener('click', async () => {
            if (!lastUploadedImagePath) return;

            btnRunVision.disabled = true;
            btnRunVision.style.display = "none";
            visionLoading.style.display = "block";
            visionResultContent.style.display = "none";

            try {
                const res = await fetch('/api/vision-inspect', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ imagepath: lastUploadedImagePath })
                });

                const data = await res.json();
                if (data.success && data.report) {
                    visionResultContent.innerHTML = parseSimpleMarkdown(data.report);
                    visionResultContent.style.display = "block";
                    
                    // Sync active chat context with Vision inspection result
                    if (data.raw_name || data.display_name) {
                        currentDetectedDisease = data.raw_name || data.display_name;
                        currentDetectedName = data.display_name || data.raw_name;
                        if (chatContextBadge) {
                            chatContextBadge.textContent = `Diagnosed: ${currentDetectedName}`;
                        }
                    }
                    showToast("Gemini Vision inspection complete!", "success");
                } else {
                    visionResultContent.innerHTML = `<p style="color: #b91c1c;">⚠️ ${data.error || "Vision analysis failed."}</p>`;
                    visionResultContent.style.display = "block";
                    btnRunVision.disabled = false;
                    btnRunVision.style.display = "block";
                }
            } catch (err) {
                console.error("[Plant Doctor AI] Vision inspection error:", err);
                visionResultContent.innerHTML = `<p style="color: #b91c1c;">⚠️ Network error during vision inspection.</p>`;
                visionResultContent.style.display = "block";
                btnRunVision.disabled = false;
                btnRunVision.style.display = "block";
            } finally {
                visionLoading.style.display = "none";
            }
        });
    }

    function populateList(container, items) {
        if (!container) return;
        container.innerHTML = "";
        if (!items || items.length === 0) {
            container.innerHTML = "<li>Information not specified.</li>";
            return;
        }
        items.forEach(item => {
            const li = document.createElement('li');
            li.textContent = item;
            container.appendChild(li);
        });
    }

    if (btnAnalyzeAnother) {
        btnAnalyzeAnother.addEventListener('click', () => {
            resetUploadState();
            resultsSection.classList.remove('active');
            
            currentDetectedDisease = "General___Plant_Care";
            currentDetectedName = "General Plant Care";
            lastUploadedImagePath = "";
            chatHistory = [];
            if (chatContextBadge) {
                chatContextBadge.textContent = "General Care";
            }

            document.getElementById('detect').scrollIntoView({ behavior: 'smooth', block: 'center' });
        });
    }

    if (btnScrollToChat) {
        btnScrollToChat.addEventListener('click', () => {
            document.getElementById('chat-section').scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
    }

    function updateChatbotContext(pred) {
        if (chatContextBadge) {
            chatContextBadge.textContent = `Diagnosed: ${pred.display_name}`;
        }

        const introText = pred.status === 'healthy'
            ? `I have analyzed your **${pred.plant}** leaf and confirmed it is in **healthy condition**! I can help with optimal watering, fertilizer schedules, or seasonal maintenance tips.`
            : `I have updated my diagnostic context for **${pred.display_name}**. I can answer specific questions regarding organic treatments, safe fungicides, pruning techniques, or how to stop this from spreading to other plants.`;

        appendChatMessage('bot', introText);

        renderSuggestionChips(pred.quick_questions || [
            "How do I treat this?",
            "What caused this disease?",
            "How do I prevent it from spreading?"
        ]);
    }

    function renderSuggestionChips(questions) {
        if (!chatSuggestions) return;
        chatSuggestions.innerHTML = "";
        questions.forEach(q => {
            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'suggestion-chip';
            btn.textContent = q;
            btn.addEventListener('click', () => {
                chatInput.value = q;
                handleChatSubmit();
            });
            chatSuggestions.appendChild(btn);
        });
    }

    function appendChatMessage(sender, text) {
        const bubble = document.createElement('div');
        bubble.className = `chat-bubble ${sender}`;
        
        if (sender === 'bot') {
            bubble.innerHTML = parseSimpleMarkdown(text);
        } else {
            bubble.textContent = text;
        }

        chatMessages.appendChild(bubble);
        chatMessages.scrollTop = chatMessages.scrollHeight;

        chatHistory.push({ sender, text });
    }

    function parseSimpleMarkdown(md) {
        if (!md) return "";
        let html = md
            .replace(/^### (.*$)/gim, '<h3>$1</h3>')
            .replace(/^## (.*$)/gim, '<h3>$1</h3>')
            .replace(/\*\*(.*?)\*\*/gim, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/gim, '<em>$1</em>')
            .replace(/^\- (.*$)/gim, '<li>$1</li>')
            .replace(/^\d+\. (.*$)/gim, '<li>$1</li>')
            .replace(/\n\n/gim, '</p><p>')
            .replace(/\n/gim, '<br>');

        return `<p>${html}</p>`.replace(/<p><\/p>/g, '');
    }

    async function handleChatSubmit() {
        const message = chatInput.value.trim();
        if (!message || isChatting) return;

        isChatting = true;
        chatInput.value = "";
        
        appendChatMessage('user', message);

        if (chatTyping) {
            chatTyping.classList.add('active');
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }

        try {
            const res = await fetch('/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    message: message,
                    disease: currentDetectedDisease,
                    history: chatHistory
                })
            });

            const data = await res.json();

            if (data.success && data.response) {
                appendChatMessage('bot', data.response);
                if (data.quick_questions && data.quick_questions.length > 0) {
                    renderSuggestionChips(data.quick_questions);
                }
            } else {
                appendChatMessage('bot', "I'm having trouble analyzing that question right now. Please try asking about treatment, cause, or prevention.");
            }
        } catch (err) {
            console.error("[Plant Doctor AI Chat] Error:", err);
            appendChatMessage('bot', "Connection error. Please check your network and try again.");
        } finally {
            isChatting = false;
            if (chatTyping) {
                chatTyping.classList.remove('active');
            }
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }
    }

    if (chatForm) {
        chatForm.addEventListener('submit', (e) => {
            e.preventDefault();
            handleChatSubmit();
        });
    }

    function showToast(message, type = 'info') {
        let container = document.querySelector('.toast-container');
        if (!container) {
            container = document.createElement('div');
            container.className = 'toast-container';
            document.body.appendChild(container);
        }

        const toast = document.createElement('div');
        toast.className = `toast ${type}`;
        
        const icon = type === 'error' ? '⚠️' : '🌿';
        toast.innerHTML = `<span>${icon}</span> <span>${message}</span>`;
        
        container.appendChild(toast);

        setTimeout(() => {
            toast.style.opacity = '0';
            toast.style.transform = 'translateX(100%)';
            toast.style.transition = 'all 0.3s ease';
            setTimeout(() => toast.remove(), 300);
        }, 4000);
    }
});