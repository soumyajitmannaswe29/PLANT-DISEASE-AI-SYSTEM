"""
Plant Doctor AI - Comprehensive Agronomic Knowledge Base
Covers all 39 classes recognized by the TensorFlow Plant Disease Recognition Model.
"""

DISEASE_KNOWLEDGE_BASE = {
    
    # ------------------------------------------------------------------------
    # BARLEY
    # ------------------------------------------------------------------------
    "Barley___Net_Blotch": {
        "plant": "Barley",
        "display_name": "Barley — Net Blotch",
        "botanical_name": "Hordeum vulgare (Host) / Pyrenophora teres (Pathogen)",
        "condition": "Net Blotch",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate to Severe",
        "description": "Net blotch is a major fungal disease of barley caused by Pyrenophora teres, characterized by dark brown spots and streaks forming a distinct net-like cross-hatched pattern on foliage.",
        "symptoms": [
            "Dark brown necrotic lesions with characteristic net-like patterns.",
            "Chlorotic yellow halos surrounding infected blade areas.",
            "Premature leaf yellowing, senescence, and grain fill reduction."
        ],
        "causes": [
            "Fungal pathogen Pyrenophora teres surviving on crop residue.",
            "Prolonged leaf wetness, high humidity, and temperatures between 15°C–25°C.",
            "Continuous barley cropping without rotation."
        ],
        "treatment": [
            "Apply foliar fungicides such as prothioconazole, azoxystrobin, or fluxapyroxad at early onset.",
            "Utilize certified fungicide-treated seed stocks prior to sowing.",
            "Prune or remove severely diseased lower canopy leaves where feasible."
        ],
        "prevention": [
            "Practice 2- to 3-year crop rotation with non-host crops like canola or legumes.",
            "Plant certified disease-resistant barley cultivars.",
            "Manage crop stubble through residue decomposition or tillage."
        ],
        "quick_questions": [
            "Which fungicides work best for Barley Net Blotch?",
            "How does Net Blotch spread across fields?",
            "Can I save seeds from infected barley plants?"
        ]
    },
    "Barley___Powdery_Mildew": {
        "plant": "Barley",
        "display_name": "Barley — Powdery Mildew",
        "botanical_name": "Blumeria graminis f. sp. hordei",
        "condition": "Powdery Mildew",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate",
        "description": "Powdery mildew appears as white to grey powdery fungal patches on the upper leaf surface, leaching nutrients from the barley plant.",
        "symptoms": [
            "White or light grey fluffy fungal pustules on leaves and sheaths.",
            "Chlorosis and premature death of heavily infected leaves.",
            "Stunted crop growth and reduced tiller production."
        ],
        "causes": [
            "Airborne conidia spores of Blumeria graminis.",
            "High humidity accompanied by dense crop canopies and excessive nitrogen application."
        ],
        "treatment": [
            "Apply triazole or strobilurin-based foliar fungicides at early infection stages.",
            "Optimize plant spacing to improve airflow through the canopy."
        ],
        "prevention": [
            "Select resistant barley varieties featuring Mlo gene resistance.",
            "Avoid over-fertilization with nitrogen."
        ],
        "quick_questions": [
            "How do I control powdery mildew organically?",
            "Does high nitrogen increase powdery mildew?"
        ]
    },
    "Barley___healthy": {
        "plant": "Barley",
        "display_name": "Barley — Healthy",
        "botanical_name": "Hordeum vulgare",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Crop",
        "severity": "None",
        "description": "Vibrant green barley foliage showing no symptoms of fungal, bacterial, viral, or pest damage.",
        "symptoms": ["Leaf blades display uniform green color without lesions or discoloration."],
        "causes": ["Optimal soil nutrients, balanced moisture, and good field management."],
        "treatment": ["No chemical treatment required. Maintain current watering and fertilization routines."],
        "prevention": ["Regular field scouting and balanced NPK soil nutrition."],
        "quick_questions": [
            "What fertilizer ratio is best for healthy barley?",
            "When should I scout for early disease signs?"
        ]
    },
    "Apple___Apple_scab": {
        "display_name": "Apple — Apple Scab",
        "plant": "Apple",
        "condition": "Apple Scab",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate to High",
        "description": "Apple scab is a widespread fungal disease caused by Venturia inaequalis. It affects leaves, fruit, and twigs, resulting in olive-green to dark brown scabby lesions that can cause premature defoliation and severe fruit deformation.",
        "symptoms": [
            "Olive-green to velvety dark brown spots on upper leaf surfaces",
            "Yellowing and premature leaf drop during mid-summer",
            "Cracked, corky brown lesions on maturing apples",
            "Distorted or stunted young shoot growth"
        ],
        "causes": [
            "Fungal pathogen: Venturia inaequalis",
            "Prolonged leaf wetness (6+ hours) during early spring",
            "Overwintering fungal spores on fallen leaf litter"
        ],
        "treatment": [
            "Apply targeted fungicides such as captan, myclobutanil, or copper-based sprays during bud break.",
            "Prune infected twigs and branches to improve air penetration.",
            "Rake and destroy or compost deeply all fallen leaves in autumn to eliminate primary spore reservoirs."
        ],
        "prevention": [
            "Plant scab-resistant apple cultivars (e.g., Enterprise, Liberty, Freedom, GoldRush).",
            "Maintain open tree canopy with regular winter pruning to accelerate canopy drying.",
            "Avoid overhead sprinkler irrigation that wets foliage for prolonged periods."
        ],
        "professional_advice": "Consult your local county extension office if defoliation exceeds 30% or if fruit cracking is severe despite fungicide applications.",
        "quick_questions": [
            "What organic fungicides work best for apple scab?",
            "How do I prune my apple tree to stop fungal spread?",
            "Will apple scab harm next season's harvest?"
        ]
    },
    "Apple___Black_rot": {
        "display_name": "Apple — Black Rot (Frogeye Leaf Spot)",
        "plant": "Apple",
        "condition": "Black Rot",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "High",
        "description": "Black rot, caused by Botryosphaeria obtusa, attacks apple fruit, leaves (causing 'frogeye leaf spot'), and branches (cankers). The disease can lead to fruit mummification and branch dieback.",
        "symptoms": [
            "Small purple specks on leaves expanding into circular tan lesions with dark purple borders ('frogeye')",
            "Firm brown rot on fruit that eventually turns black and shrivels into mummies",
            "Sunken reddish-brown cankers on bark and larger limbs"
        ],
        "causes": [
            "Fungal pathogen: Botryosphaeria obtusa",
            "Warm, humid weather (20°C - 27°C)",
            "Entry through mechanical wounds, frost cracks, or fire blight damage"
        ],
        "treatment": [
            "Prune out dead wood, cankers, and mummified fruit at least 15 cm (6 inches) below infected margins.",
            "Apply protective fungicides (e.g., captan, thiophanate-methyl, or sulfur) from tight cluster through cover sprays.",
            "Disinfect pruning shears with 70% isopropyl alcohol between cuts."
        ],
        "prevention": [
            "Promptly remove dead brush, wild brambles, and abandoned fruit trees near the orchard.",
            "Maintain tree vigor through balanced fertilization without excessive nitrogen.",
            "Protect trunks from winter sunscald and mechanical mower damage."
        ],
        "professional_advice": "Seek expert diagnosis if deep trunk cankers threaten the main scaffold limbs.",
        "quick_questions": [
            "How do I distinguish Black Rot from Apple Scab?",
            "When is the best time to spray for Black Rot?",
            "Can mummified apples spread the disease across winter?"
        ]
    },
    # ------------------------------------------------------------------------
    # COTTON (Kharif Cash Crop)
    # ------------------------------------------------------------------------
    "Cotton___Bacterial_Blight": {
        "plant": "Cotton",
        "display_name": "Cotton — Bacterial Leaf Blight (Karpa)",
        "botanical_name": "Gossypium hirsutum / Xanthomonas citri pv. malvacearum",
        "condition": "Bacterial Blight",
        "status": "diseased",
        "category": "Bacterial Infection",
        "severity": "High",
        "description": "Bacterial Blight (locally known as Karpa in Maharashtra) causes angular water-soaked leaf spots, vein browning, and boll rot, leading to severe yield loss in humid weather.",
        "symptoms": [
            "Angular water-soaked spots bounded by leaf veins on lower surfaces.",
            "Blackening of leaf veins leading to premature leaf drop (Black Arm stage).",
            "Sunken dark circular lesions on cotton bolls."
        ],
        "causes": [
            "Bacterial pathogen Xanthomonas carried via infected seeds or crop residue.",
            "High relative humidity (>85%) and temperature between 25°C–30°C."
        ],
        "treatment": [
            "Spray Copper Oxychloride 50% WP (2.5 g/L) mixed with Streptocycline (0.1 g/L).",
            "Remove and safely burn infected plant residue after harvest."
        ],
        "prevention": [
            "Treat seeds with acid delinting and Streptocycline prior to sowing.",
            "Plant resistant Bt cotton hybrids recommended by Dr. PDKV / MPKV universities."
        ],
        "quick_questions": [
            "How do I control Karpa disease on Bt Cotton?",
            "What is the correct spray dose for Copper Oxychloride and Streptocycline?"
        ]
    },
    "Cotton___Grey_Mildew": {
        "plant": "Cotton",
        "display_name": "Cotton — Grey Mildew (Dahiya)",
        "botanical_name": "Gossypium hirsutum / Ramularia areola",
        "condition": "Grey Mildew",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate",
        "description": "Grey Mildew (Dahiya) manifests as powdery white-grey angular patches on the underside of lower leaves, causing early defoliation during late Kharif.",
        "symptoms": [
            "Angular white-grey frosty fungal growth on the lower surface of leaves.",
            "Yellowing and premature shedding of lower canopy foliage."
        ],
        "causes": [
            "Fungal spores spreading through wind and high atmospheric moisture post-monsoon."
        ],
        "treatment": [
            "Spray Water Soluble Sulphur 80% WP (3 g/L) or Carbendazim 50% WP (1 g/L).",
            "Apply Kresoxim-methyl or Azoxystrobin for severe late-stage outbreaks."
        ],
        "prevention": [
            "Maintain optimal plant spacing to allow adequate ventilation.",
            "Avoid excessive foliage growth from over-application of nitrogen."
        ],
        "quick_questions": [
            "Why do lower cotton leaves develop white dust?",
            "When should I spray Sulphur for Dahiya disease?"
        ]
    },
    "Cotton___healthy": {
        "plant": "Cotton",
        "display_name": "Cotton — Healthy Foliage",
        "botanical_name": "Gossypium hirsutum",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Crop",
        "severity": "None",
        "description": "Clean, dark green foliage with robust boll development and no pest or disease marks.",
        "symptoms": ["Uniform green canopy without chlorosis, spots, or leaf curling."],
        "causes": ["Balanced NPK management and timely pest scouting."],
        "treatment": ["No chemical treatment required. Maintain balanced irrigation."],
        "prevention": ["Scout weekly for sucking pests like whiteflies and thrips."],
        "quick_questions": ["What micronutrients improve cotton boll retention?"]
    },

    # ------------------------------------------------------------------------
    # SOYBEAN (Kharif Oilseed Crop)
    # ------------------------------------------------------------------------
    "Soybean___Yellow_Mosaic": {
        "plant": "Soybean",
        "display_name": "Soybean — Yellow Mosaic Virus (Tambda / Pila Roga)",
        "botanical_name": "Glycine max / Mungbean yellow mosaic India virus",
        "condition": "Yellow Mosaic Virus",
        "status": "diseased",
        "category": "Viral Infection",
        "severity": "Critical",
        "description": "Transmitted by whiteflies, Yellow Mosaic Virus causes bright yellow mottling across leaves, severely stunting pod formation and seed weight.",
        "symptoms": [
            "Bright yellow patches intermixed with green areas on young leaves.",
            "Complete yellowing and puckering of newly emerging canopy leaves.",
            "Stunted growth with empty or small underdeveloped pods."
        ],
        "causes": [
            "Geminivirus transmitted rapidly by Whitefly (Bemisia tabaci) vectors."
        ],
        "treatment": [
            "Control whitefly vector by spraying Thiamethoxam 25% WG (0.2 g/L) or Acetamiprid 20% SP (0.2 g/L).",
            "Immediately rogue out and destroy yellow infected plants to curb vector spread."
        ],
        "prevention": [
            "Install yellow sticky traps (15–20 per acre) across the field.",
            "Sow resistant varieties like JS 335, MAUS 71, or JS 93-05."
        ],
        "quick_questions": [
            "How do I control whiteflies spreading Yellow Mosaic in soybean?",
            "Can a yellow mosaic infected plant recover?"
        ]
    },
    "Soybean___Rust": {
        "plant": "Soybean",
        "display_name": "Soybean — Asian Soybean Rust (Tambaera)",
        "botanical_name": "Glycine max / Phakopsora pachyrhizi",
        "condition": "Soybean Rust",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Critical",
        "description": "Soybean Rust (Tambaera) causes reddish-brown raised pustules under leaves, driving massive defoliation during moist Kharif conditions in western Maharashtra.",
        "symptoms": [
            "Tiny tan to reddish-brown raised pustules on lower leaf undersides.",
            "Rapid leaf yellowing and heavy premature leaf drop."
        ],
        "causes": [
            "Windborne spores favored by continuous humidity and mild temperatures."
        ],
        "treatment": [
            "Spray Hexaconazole 5% EC (1 ml/L) or Tebuconazole 25.9% EC (1.5 ml/L).",
            "Repeat spray after 12–15 days if cloudy weather continues."
        ],
        "prevention": [
            "Avoid late sowing in rust-prone belts like Kolhapur and Sangli.",
            "Monitor field lower canopy starting at 35–40 days after sowing."
        ],
        "quick_questions": [
            "Which fungicide stops Tambaera rust on soybean?",
            "What weather triggers soybean rust outbreak?"
        ]
    },
    "Soybean___healthy": {
        "plant": "Soybean",
        "display_name": "Soybean — Healthy Crop",
        "botanical_name": "Glycine max",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Crop",
        "severity": "None",
        "description": "Healthy trifoliate leaves with vibrant green coloration and uniform canopy.",
        "symptoms": ["No pustules, yellowing, or leaf distortion present."],
        "causes": ["Good field drainage and proactive vector control."],
        "treatment": ["No spray needed. Apply 19:19:19 foliar spray if under vegetative growth."],
        "prevention": ["Keep field borders free of weeds."],
        "quick_questions": ["When is the best time for foliar NPK spray on soybean?"]
    },

    # ------------------------------------------------------------------------
    # ONION (Rabi & Kharif Horticultural Crop)
    # ------------------------------------------------------------------------
    "Onion___Purple_Blotch": {
        "plant": "Onion",
        "display_name": "Onion — Purple Blotch (Karbuk/Tambera)",
        "botanical_name": "Allium cepa / Alternaria porri",
        "condition": "Purple Blotch",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "High",
        "description": "Purple Blotch attacks onion foliage and seed stalks, producing oval purplish sunken spots that collapse leaves and reduce bulb size.",
        "symptoms": [
            "Small water-soaked lesions developing purplish-brown centers.",
            "Concentric dark rings within lesions leading to leaf bending and dieback.",
            "Bulb neck rotting during post-harvest storage."
        ],
        "causes": [
            "Fungal infection driven by thrips feeding injury combined with rain/dew."
        ],
        "treatment": [
            "Spray Mancozeb 75% WP (2.5 g/L) or Tebuconazole + Trifloxystrobin (0.7 g/L) mixed with a sticky spreader (Sticker).",
            "Tank mix with Fipronil or Lambda-cyhalothrin to suppress vector thrips."
        ],
        "prevention": [
            "Avoid dense planting and maintain raised bed nursery drainage.",
            "Follow 3-year crop rotation with non-allium crops."
        ],
        "quick_questions": [
            "How do I prevent onion leaf tip burning and purple blotch?",
            "Why is sticker adjuvant necessary for onion sprays?"
        ]
    },
    "Onion___healthy": {
        "plant": "Onion",
        "display_name": "Onion — Healthy Foliage",
        "botanical_name": "Allium cepa",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Crop",
        "severity": "None",
        "description": "Upright, tubular green leaves without white thrips streaks or purple lesions.",
        "symptoms": ["Clean tubular foliage with active neck development."],
        "causes": ["Controlled irrigation and effective thrips management."],
        "treatment": ["Maintain micro-irrigation and balanced Potash fertilization."],
        "prevention": ["Use blue and yellow sticky traps for thrips monitoring."],
        "quick_questions": ["How much Potash is required for optimal onion bulb size?"]
    },

    # ------------------------------------------------------------------------
    # POMEGRANATE (Major Fruit Export Crop)
    # ------------------------------------------------------------------------
    "Pomegranate___Bacterial_Blight": {
        "plant": "Pomegranate",
        "display_name": "Pomegranate — Bacterial Blight (Telya / KANKE)",
        "botanical_name": "Punica granatum / Xanthomonas axonopodis pv. punicae",
        "condition": "Bacterial Blight (Telya)",
        "status": "diseased",
        "category": "Bacterial Infection",
        "severity": "Critical",
        "description": "Telya is the most destructive disease of pomegranate in Maharashtra (Solapur, Nashik, Sangli), creating dark oily spots on leaves, twigs, and fruit cracking.",
        "symptoms": [
            "Water-soaked oily dark brown spots on leaves, branches, and fruits.",
            "L-shaped or Y-shaped cracking on ripening pomegranate fruits.",
            "Blackening and dieback of whole branches (Nodes)."
        ],
        "causes": [
            "Bacterial infection spreading via rain splashes, infected secateurs, and high temperature (30°C–35°C) with high humidity."
        ],
        "treatment": [
            "Prune infected twigs 2 inches below infection using shears disinfected with 1% Sodium Hypochlorite.",
            "Spray Streptocycline (0.2 g/L) + Copper Oxychloride (2 g/L) or Bronopol (0.5 g/L)."
        ],
        "prevention": [
            "Select disease-free tissue culture saplings (e.g., Bhagwa variety).",
            "Adopt strict orchard sanitation and rest trees during high-risk monsoon periods."
        ],
        "quick_questions": [
            "How can I manage Telya disease in Bhagwa pomegranate?",
            "How to sanitize pruning tools to prevent spreading bacterial blight?"
        ]
    },
    "Pomegranate___healthy": {
        "plant": "Pomegranate",
        "display_name": "Pomegranate — Healthy Tree",
        "botanical_name": "Punica granatum",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Crop",
        "severity": "None",
        "description": "Glossy green foliage with glossy, spot-free fruit skin.",
        "symptoms": ["No oily brown spots on foliage or fruit surfaces."],
        "causes": ["Proper Hastha/Mrig bahar management and clean pruning."],
        "treatment": ["Apply organic bio-fertilizers and maintain drip schedule."],
        "prevention": ["Maintain balanced Calcium and Boron foliar sprays for rind strength."],
        "quick_questions": ["How to prevent pomegranate fruit splitting organically?"]
    },

    # ------------------------------------------------------------------------
    # SUGARCANE (Perennial Commercial Crop)
    # ------------------------------------------------------------------------
    "Sugarcane___Red_Rot": {
        "plant": "Sugarcane",
        "display_name": "Sugarcane — Red Rot (Tambora)",
        "botanical_name": "Saccharum officinarum / Colletotrichum falcatum",
        "condition": "Red Rot",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Critical",
        "description": "Red Rot causes reddening of internal stalk tissue with characteristic white cross-bands, leading to stalk wilting, sour alcoholic odor, and severe sugar reduction.",
        "symptoms": [
            "Yellowing and drying of third and fourth leaves from top canopy down.",
            "Internal stalk turns red with distinct horizontal white patch bands.",
            "Stalk emits sour, fermented alcoholic odor when split open."
        ],
        "causes": [
            "Infected seed setts, waterlogging, and continuous ratooning."
        ],
        "treatment": [
            "Uproot and destroy infected cane clumps completely; do not take ratoon crop.",
            "Drench soil with Carbendazim 50% WP (1 g/L) or Trichoderma viride."
        ],
        "prevention": [
            "Use certified seed setts treated with Moist Hot Air Treatment (MHAT).",
            "Plant resistant varieties like Co 86032, CoM 0265, or Co 11015."
        ],
        "quick_questions": [
            "How to identify Red Rot internal white bands in sugarcane?",
            "What seed sett treatment prevents sugarcane Red Rot?"
        ]
    },
    "Sugarcane___healthy": {
        "plant": "Sugarcane",
        "display_name": "Sugarcane — Healthy Crop",
        "botanical_name": "Saccharum officinarum",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Crop",
        "severity": "None",
        "description": "Vibrant, broad green canopy with thick, solid stalks.",
        "symptoms": ["Leaves show no drying, midrib lesions, or wilting."],
        "causes": ["Good field drainage and certified sett selection."],
        "treatment": ["Apply earthing up and balanced NPK fertigation."],
        "prevention": ["Avoid long-term field water stagnation."],
        "quick_questions": ["What is the ideal NPK dose per acre for Co 86032 sugarcane?"]
    },
    "Apple___Cedar_apple_rust": {
        "display_name": "Apple — Cedar Apple Rust",
        "plant": "Apple",
        "condition": "Cedar Apple Rust",
        "status": "diseased",
        "category": "Fungal Infection (Heteroecious)",
        "severity": "Moderate",
        "description": "Cedar apple rust is caused by Gymnosporangium juniperi-virginianae. It requires two hosts—Eastern red cedar/juniper and apple/crabapple—to complete its two-year life cycle. Bright orange-yellow spots on leaves reduce photosynthesis.",
        "symptoms": [
            "Bright yellow-orange spots on upper leaf surfaces appearing in late spring",
            "Raised orange pustules on the underside of leaves with tiny tube-like structures (aecia)",
            "Swollen, blemished fruit near the calyx end",
            "Premature defoliation in severe infections"
        ],
        "causes": [
            "Fungal pathogen: Gymnosporangium juniperi-virginianae",
            "Windblown spores originating from gelatinous cedar galls during warm spring rains",
            "Proximity of Eastern red cedar or ornamental junipers within 1–2 miles"
        ],
        "treatment": [
            "Apply immunizing fungicides (e.g., myclobutanil or propiconazole) starting when cedar galls become active in early spring.",
            "Remove gall-bearing cedar trees within 500 feet of the orchard where feasible."
        ],
        "prevention": [
            "Plant rust-immune varieties such as Enterprise, Freedom, Redfree, or William's Pride.",
            "Avoid landscaping with ornamental juniper species near apple orchards."
        ],
        "professional_advice": "Consult an arborist if you cannot eliminate adjacent juniper hosts or if standard spray timings fail.",
        "quick_questions": [
            "How far do cedar apple rust spores travel?",
            "Can infected apples still be consumed safely?",
            "What is the exact timing for myclobutanil spray?"
        ]
    },
    "Apple___healthy": {
        "display_name": "Apple — Healthy Foliage",
        "plant": "Apple",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The apple leaf shows excellent vitality, normal chlorophyll distribution, smooth leaf margins, and no visible fungal spots, bacterial lesions, or pest damage.",
        "symptoms": [
            "Vibrant green leaf coloration",
            "Intact cuticle and clear venation",
            "Absence of necrotic patches, spots, or powdery growth"
        ],
        "causes": [
            "Optimal environmental conditions and effective orchard management."
        ],
        "treatment": [
            "No disease treatment required.",
            "Continue standard seasonal irrigation and balanced fertilization (N-P-K)."
        ],
        "prevention": [
            "Perform dormant oil spray in early spring to suppress overwintering insect pests.",
            "Maintain annual pruning for maximum sun penetration and air circulation.",
            "Monitor periodically for early signs of scab or aphids."
        ],
        "professional_advice": "Keep regular seasonal maintenance logs and soil test records every 2–3 years.",
        "quick_questions": [
            "What seasonal fertilizer should I apply for healthy apple trees?",
            "How often should I inspect leaves during fruiting?",
            "What preventive sprays keep apple leaves healthy?"
        ]
    },
    "Background_without_leaves": {
        "display_name": "Non-Leaf / Background Detected",
        "plant": "None",
        "condition": "No Leaf Detected",
        "status": "invalid",
        "category": "Non-Plant Object",
        "severity": "None",
        "description": "The uploaded image does not appear to contain a clear plant leaf or crop foliage. The model detected background elements, inanimate objects, or an out-of-focus view.",
        "symptoms": [
            "No clear leaf structure, veins, or plant tissue detected"
        ],
        "causes": [
            "Image was taken without a plant subject in focus, or captured non-plant items."
        ],
        "treatment": [
            "Please take or upload a clear, well-lit photo focusing directly on a single leaf or cluster of foliage."
        ],
        "prevention": [
            "Hold the camera steady 15–30 cm (6–12 in) from the leaf surface in natural light.",
            "Ensure the leaf fills at least 60% of the camera frame."
        ],
        "professional_advice": "Re-upload a clear plant leaf photo to receive an accurate diagnosis.",
        "quick_questions": [
            "How should I position the camera for the best leaf analysis?",
            "Which plant species does this AI recognize?",
            "Can I upload fruit or bark photos?"
        ]
    },
    "Blueberry___healthy": {
        "display_name": "Blueberry — Healthy Foliage",
        "plant": "Blueberry",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The blueberry foliage is healthy, showing rich green leaves with crisp margins, proper nutrient absorption, and no signs of mummy berry, leaf rust, or stem blight.",
        "symptoms": [
            "Uniform glossy green leaf surface",
            "Normal turgor pressure with no wilting or chlorosis",
            "No fungal spots or insect webbing"
        ],
        "causes": [
            "Good soil acidity (pH 4.5–5.2) and adequate moisture management."
        ],
        "treatment": [
            "No corrective treatment needed.",
            "Maintain acidic soil conditions using sulfur or acidifying organic mulch (pine bark/needles)."
        ],
        "prevention": [
            "Mulch with 5–10 cm of organic pine bark to retain root moisture and buffer pH.",
            "Water regularly with drip irrigation to avoid wetting leaves."
        ],
        "professional_advice": "Check soil pH annually to ensure it stays in the optimal 4.5 to 5.2 range for blueberry vigor.",
        "quick_questions": [
            "What soil pH is required for blueberries?",
            "How much water do blueberry bushes need per week?",
            "What mulch is recommended for blueberry shrubs?"
        ]
    },
    "Cherry___Powdery_mildew": {
        "display_name": "Cherry — Powdery Mildew",
        "plant": "Cherry",
        "condition": "Powdery Mildew",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate",
        "description": "Powdery mildew of cherry is caused by Podosphaera clandestina. It produces powdery white fungal colonies on young leaves, shoots, and fruit, causing upward leaf curling and stunted growth.",
        "symptoms": [
            "White to grayish talcum powder-like fungal patches on leaf surfaces",
            "Leaves curling upward and becoming distorted or brittle",
            "Infected fruit exhibiting sunken blemishes or poor ripening",
            "Stunted terminal shoot growth"
        ],
        "causes": [
            "Fungal pathogen: Podosphaera clandestina",
            "Warm days (18°C–28°C) with high relative humidity and shaded foliage",
            "Poor air circulation inside dense tree canopies"
        ],
        "treatment": [
            "Apply horticultural oils, potassium bicarbonate, or sulfur sprays at early onset.",
            "Use systemic fungicides (e.g., quinoxyfen, tebuconazole) where disease pressure is high.",
            "Prune water sprouts and interior sucker growth to open canopy."
        ],
        "prevention": [
            "Ensure proper tree spacing and annual canopy thinning.",
            "Avoid late-summer nitrogen applications that generate tender susceptible flush."
        ],
        "professional_advice": "Consult an extension specialist if powdery mildew affects fruit surfaces before harvest.",
        "quick_questions": [
            "Can neem oil treat powdery mildew on cherry leaves?",
            "How does powdery mildew affect cherry yield?",
            "Is sulfur spray safe for sweet cherry trees?"
        ]
    },
    "Cherry___healthy": {
        "display_name": "Cherry — Healthy Foliage",
        "plant": "Cherry",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The cherry leaf demonstrates healthy physiological characteristics with deep green pigmentation, intact margins, and zero evidence of fungal mildew, shot hole, or black knot.",
        "symptoms": [
            "Smooth deep green surface without discolorations",
            "Vigorous shoot growth and strong petiole attachment",
            "Zero lesions or spotting"
        ],
        "causes": [
            "Well-drained soil, adequate sunlight, and proper orchard hygiene."
        ],
        "treatment": [
            "No chemical intervention needed.",
            "Maintain regular deep watering schedule during dry spells."
        ],
        "prevention": [
            "Apply copper spray during dormant winter period to prevent bacterial canker.",
            "Keep base of trunk clear of weeds and mulched appropriately."
        ],
        "professional_advice": "Maintain standard stone-fruit spray and monitoring schedule.",
        "quick_questions": [
            "When should I prune cherry trees?",
            "What dormant spray schedule protects cherries best?",
            "How do I protect cherry leaves from Japanese beetles?"
        ]
    },
    "Corn___Cercospora_leaf_spot Gray_leaf_spot": {
        "display_name": "Corn — Gray Leaf Spot (Cercospora)",
        "plant": "Corn",
        "condition": "Gray Leaf Spot",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "High",
        "description": "Gray leaf spot is caused by Cercospora zeae-maydis. It is one of the most destructive foliar diseases in maize, causing rectangular necrotic lesions that run parallel to leaf veins and severely limit grain filling.",
        "symptoms": [
            "Small, tan spots with yellow halos expanding into long, rectangular gray lesions bounded by leaf veins",
            "Lesions measuring 1–6 cm in length coalescing to cause extensive blighting",
            "Premature senescence of ear leaf and upper foliage",
            "Stalk lodging due to reduced carbohydrate translocation"
        ],
        "causes": [
            "Fungal pathogen: Cercospora zeae-maydis",
            "High humidity (90%+) and warm temperatures (24°C–32°C)",
            "Continuous no-till corn production where corn residue remains on soil"
        ],
        "treatment": [
            "Apply strobilurin (QoI) or triazole (DMI) foliar fungicides at the VT-R1 (tassel to silk) growth stage if disease is present on third leaf below ear.",
            "Harvest heavily infected fields early to avoid loss from severe stalk lodging."
        ],
        "prevention": [
            "Plant corn hybrids with high Gray Leaf Spot tolerance ratings.",
            "Rotate crops with non-host species (soybean, small grains) for at least 1–2 years.",
            "Perform conventional tillage in severe outbreak fields to incorporate crop residue."
        ],
        "professional_advice": "Consult your agronomy crop advisor for economic threshold guidelines before applying aerial fungicides.",
        "quick_questions": [
            "When is the most critical window to spray corn for Gray Leaf Spot?",
            "How does Gray Leaf Spot reduce bushel yield?",
            "Can crop rotation with soybean eliminate the fungus?"
        ]
    },
    "Corn___Common_rust": {
        "display_name": "Corn — Common Rust",
        "plant": "Corn",
        "condition": "Common Rust",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate",
        "description": "Common rust in corn is caused by Puccinia sorghi. It is recognized by cinnamon-brown, powdery pustules that erupt on both the upper and lower leaf surfaces.",
        "symptoms": [
            "Oval to elongate cinnamon-brown pustules scattered across both leaf surfaces",
            "Pustules erupting through leaf epidermis, turning brownish-black late in season",
            "Chlorosis and localized leaf death when pustules coalesce densely"
        ],
        "causes": [
            "Fungal pathogen: Puccinia sorghi",
            "Moderate temperatures (16°C–25°C) with high relative humidity and dew",
            "Windblown urediniospores transported northward from southern growing regions"
        ],
        "treatment": [
            "Foliar fungicides (e.g., azoxystrobin, pyraclostrobin, or propiconazole) are effective if applied when rust pustules first appear on lower leaves prior to silking.",
            "Usually sweet corn requires more frequent treatment than commercial field corn hybrids."
        ],
        "prevention": [
            "Select resistant or tolerant hybrids (bearing Rp resistance genes).",
            "Plant early in the season to allow crop development prior to heavy spore migration."
        ],
        "professional_advice": "Field corn rarely suffers economic yield loss from common rust unless infection begins well before tasseling.",
        "quick_questions": [
            "How do I distinguish Common Rust from Southern Rust?",
            "Do I need to spray field corn for common rust?",
            "Can rust survive in soil over winter?"
        ]
    },
    "Corn___Northern_Leaf_Blight": {
        "display_name": "Corn — Northern Corn Leaf Blight (NCLB)",
        "plant": "Corn",
        "condition": "Northern Leaf Blight",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "High",
        "description": "Northern Corn Leaf Blight is caused by Exserohilum turcicum. It causes large, characteristic cigar-shaped grayish-green to tan lesions that can quickly devastate photosynthetic leaf area.",
        "symptoms": [
            "Long, elliptical, cigar-shaped lesions (2.5 to 15 cm long)",
            "Lesions starting grayish-green, turning tan or grayish as tissue dies",
            "Dark, olive-colored fungal sporulation visible inside lesions under humid conditions",
            "Extensive leaf burning if multiple lesions coalesce"
        ],
        "causes": [
            "Fungal pathogen: Exserohilum turcicum",
            "Moderate temperatures (18°C–27°C) and extended wet periods (6–18 hours)",
            "Infected residue left from previous corn harvest"
        ],
        "treatment": [
            "Apply labeled premix fungicides (strobilurin + triazole) around silking if disease reaches ear leaf threshold.",
            "Ensure thorough canopy coverage."
        ],
        "prevention": [
            "Plant resistant hybrids featuring Ht1, Ht2, or Ht3 gene traits.",
            "Implement a minimum 1-year crop rotation out of corn.",
            "Tillage to bury infected corn residue accelerates pathogen degradation."
        ],
        "professional_advice": "Scout fields weekly starting at V8 stage through R2 to track lesion progression.",
        "quick_questions": [
            "What makes Northern Corn Leaf Blight lesions look like cigars?",
            "How does NCLB compare to Gray Leaf Spot?",
            "What fungicide timing gives the highest return on investment?"
        ]
    },
    "Corn___healthy": {
        "display_name": "Corn — Healthy Maize Foliage",
        "plant": "Corn",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The corn leaf is healthy and robust, displaying rich chlorophyll green across wide leaf blades with clean, parallel veins and no signs of rust, blight, or nutrient chlorosis.",
        "symptoms": [
            "Broad, unblemished green leaf blades",
            "Strong central midrib and clean leaf sheaths",
            "No rust pustules or necrotic lesions"
        ],
        "causes": [
            "Adequate nitrogen fertility, balanced moisture, and strong hybrid genetics."
        ],
        "treatment": [
            "No treatment required.",
            "Maintain scheduled side-dress nitrogen and micro-nutrient applications according to crop stage."
        ],
        "prevention": [
            "Conduct routine scouting throughout the vegetative and tasseling growth phases.",
            "Maintain soil drainage and optimal plant population density."
        ],
        "professional_advice": "Check tissue nutrient analysis at V6 stage to optimize side-dress fertilization.",
        "quick_questions": [
            "When should side-dress nitrogen be applied to corn?",
            "How do I scout corn for early foliar diseases?",
            "What are the ideal growing conditions for maize?"
        ]
    },
    "Grape___Black_rot": {
        "display_name": "Grape — Black Rot",
        "plant": "Grape",
        "condition": "Black Rot",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "High",
        "description": "Grape Black Rot, caused by Guignardia bidwellii, is one of the most destructive vineyard diseases in warm, humid regions. It infects leaves, shoots, tendrils, and berries, turning succulent fruit into hard, shriveled black mummies.",
        "symptoms": [
            "Circular reddish-tan leaf spots with dark brown margins and tiny black dots (pycnidia)",
            "Girdling lesions on shoots and petioles",
            "Infected berries turning brown, rapidly decaying, and shriveling into wrinkled black mummies"
        ],
        "causes": [
            "Fungal pathogen: Guignardia bidwellii",
            "Warm (21°C–32°C), wet weather during early vine development",
            "Overwintered mummified berries left on the vine or ground"
        ],
        "treatment": [
            "Apply protective fungicides (e.g., mancozeb, captan, or kresoxim-methyl) starting at 2-inch shoot growth through post-bloom.",
            "Remove all mummies from the vine during winter pruning and disk soil to bury ground mummies."
        ],
        "prevention": [
            "Implement vineyard canopy training (e.g., VSP) to maximize air movement and rapid drying.",
            "Keep vineyard floor mowed and clear of tall weeds."
        ],
        "professional_advice": "Fungicide protection is paramount from immediate pre-bloom through 4 weeks post-bloom.",
        "quick_questions": [
            "Can mummified grapes on the trellis restart the disease?",
            "Which fungicides work best for organic grape vineyards?",
            "How often should I spray vines during bloom?"
        ]
    },
    "Grape___Esca_(Black_Measles)": {
        "display_name": "Grape — Esca (Black Measles / Trunk Disease)",
        "plant": "Grape",
        "condition": "Esca (Black Measles)",
        "status": "diseased",
        "category": "Fungal Trunk Complex",
        "severity": "Critical",
        "description": "Esca (Black Measles) is a complex grapevine trunk disease involving Phaeomoniella chlamydospora, Phaeoacremonium aleophilum, and Fomitiporia mediterranea. It produces classic 'tiger-stripe' leaf patterns and spotty dark specks on berries.",
        "symptoms": [
            "'Tiger-stripe' foliar symptoms with chlorotic and necrotic interveinal zones",
            "Dark purple or black spotting ('measles') on berry skin",
            "Sudden apoplexy (complete vine collapse in mid-summer heat)",
            "Dark vascular streaking and spongy white wood rot in trunk cross-sections"
        ],
        "causes": [
            "Fungal complex entering through large pruning wounds during wet winter periods",
            "Old vine age and accumulated wood stress"
        ],
        "treatment": [
            "Prune out infected cordons and renew trunks using basal sucker shoots.",
            "Seal all large pruning wounds immediately with wound sealant or antifungal paste containing tebuconazole / boron.",
            "Practice delayed pruning or double pruning to avoid peak spore release windows in early winter."
        ],
        "prevention": [
            "Avoid making large pruning cuts close to the main trunk in wet weather.",
            "Disinfect pruning shears regularly.",
            "Replace vines showing terminal apoplexy."
        ],
        "professional_advice": "Consult a viticulture specialist for trunk renewal and remedial surgery protocols.",
        "quick_questions": [
            "Can an Esca-infected grapevine recover with trunk surgery?",
            "What pruning wound sealant is most effective?",
            "How does Esca affect wine quality?"
        ]
    },
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": {
        "display_name": "Grape — Leaf Blight (Isariopsis Leaf Spot)",
        "plant": "Grape",
        "condition": "Leaf Blight (Isariopsis)",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate",
        "description": "Grape Leaf Blight is caused by Pseudocercospora vitis (syn. Isariopsis clavispora). It manifests as irregular dark brown to black spots with distinct borders on older leaves, leading to late-season defoliation.",
        "symptoms": [
            "Irregular, angular dark brown or reddish-brown leaf spots (2–8 mm)",
            "Lesions coalescing into large necrotic zones, causing leaf margins to curl and dry out",
            "Premature defoliation compromising vine cold hardiness and cluster ripening"
        ],
        "causes": [
            "Fungal pathogen: Pseudocercospora vitis",
            "Warm temperatures and late-season rainfall or high humidity",
            "Dense canopy shading lower and interior leaves"
        ],
        "treatment": [
            "Apply copper-based fungicides, mancozeb, or strobilurin sprays.",
            "Ensure post-harvest foliar protection if defoliation starts early."
        ],
        "prevention": [
            "Perform leaf pulling in the fruit zone to promote sunlight and wind flow.",
            "Incorporate fallen leaves in vineyard rows to suppress overwintering inocula."
        ],
        "professional_advice": "Monitor vines in late summer, especially in humid regions with heavy canopy growth.",
        "quick_questions": [
            "How does Isariopsis leaf spot differ from Black Rot?",
            "Does post-harvest spray help control leaf blight?",
            "How much leaf pulling is safe around grape bunches?"
        ]
    },
    "Grape___healthy": {
        "display_name": "Grape — Healthy Vine Foliage",
        "plant": "Grape",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The grapevine foliage displays prime health with robust green palmate leaves, clean petioles, strong shoot growth, and zero symptoms of mildew, black rot, or trunk disease.",
        "symptoms": [
            "Deep green leaves with uniform coloration",
            "Crisp margins and healthy serrations",
            "No powdery coating, chlorotic spots, or dead margins"
        ],
        "causes": [
            "Balanced vine nutrition, proper canopy shoot positioning, and good vineyard air drainage."
        ],
        "treatment": [
            "No corrective treatment needed.",
            "Continue standard trellis management, shoot positioning, and deficit irrigation as planned."
        ],
        "prevention": [
            "Maintain proactive canopy management (tucking, hedging, and selective basal leaf removal).",
            "Follow integrated pest management (IPM) spray programs for preventative protection."
        ],
        "professional_advice": "Perform petiole nutrient sampling at veraison to guide post-harvest fertilizer programs.",
        "quick_questions": [
            "What is the best trellis system for good airflow?",
            "How often should grape petiole analysis be performed?",
            "When should canopy hedging be done in summer?"
        ]
    },
    "Orange___Haunglongbing_(Citrus_greening)": {
        "display_name": "Orange — Citrus Greening (Huanglongbing / HLB)",
        "plant": "Orange / Citrus",
        "condition": "Citrus Greening (HLB)",
        "status": "diseased",
        "category": "Bacterial Infection (Insect-vectored)",
        "severity": "Critical",
        "description": "Huanglongbing (HLB) is caused by the bacterium Candidatus Liberibacter asiaticus and transmitted by the Asian citrus psyllid. It causes asymmetric blotchy mottle on leaves, small misshapen bitter fruit, and eventual tree decline.",
        "symptoms": [
            "Asymmetrical blotchy mottle chlorosis on leaves across leaf veins",
            "Yellow shoots and upright, stunted 'rabbit-ear' leaves",
            "Small, lopsided fruit that stays green at the bottom with dark aborted seeds",
            "Twig dieback, root loss, and progressive tree decline"
        ],
        "causes": [
            "Bacterium: Candidatus Liberibacter asiaticus",
            "Vectored by the Asian Citrus Psyllid (Diaphorina citri)",
            "Grafting with infected budwood"
        ],
        "treatment": [
            "No known cure exists for systemic HLB infection.",
            "Manage psyllid vector populations aggressively using coordinated systemic insecticide rotations (e.g., imidacloprid, spirotetramat).",
            "Apply enhanced foliar nutrition (micronutrients: Zn, Mn, Fe, B) to prolong productivity of infected trees.",
            "Remove severely declining trees to reduce vector inoculum source."
        ],
        "prevention": [
            "Plant only certified disease-free citrus nursery stock.",
            "Install protective screens (Citrus Under Protective Screen / CUPS) where feasible.",
            "Release biological control agents (Tamarixia radiata parasitoid wasps)."
        ],
        "professional_advice": "Report suspected HLB infections to your state department of agriculture or citrus pest management board immediately.",
        "quick_questions": [
            "How do I identify the Asian Citrus Psyllid?",
            "Can foliar nutrition save HLB-infected orange trees?",
            "Are there any HLB-resistant citrus rootstocks available?"
        ]
    },
    "Peach___Bacterial_spot": {
        "display_name": "Peach — Bacterial Spot",
        "plant": "Peach",
        "condition": "Bacterial Spot",
        "status": "diseased",
        "category": "Bacterial Infection",
        "severity": "High",
        "description": "Bacterial spot of peach is caused by Xanthomonas arboricola pv. pruni. It causes water-soaked angular leaf lesions that drop out to leave a 'shot-hole' appearance, as well as cratered fruit lesions.",
        "symptoms": [
            "Small, angular, water-soaked purple-brown lesions on leaves",
            "Centers of leaf lesions falling out, creating a 'shot-hole' effect with yellowing leaf tips",
            "Sunken, gumming, cracked dark spots on peach fruit skin",
            "Twig cankers ('spring cankers') on previous season's growth"
        ],
        "causes": [
            "Bacterial pathogen: Xanthomonas arboricola pv. pruni",
            "Blowing rain, sand abrasion, and warm humid weather (21°C–30°C)",
            "Overwintering in twig cankers and bud scales"
        ],
        "treatment": [
            "Apply dormant copper sprays in late autumn and at bud swell in early spring.",
            "Use low-rate oxytetracycline (Mycoshield) or copper + mancozeb during the growing season from shuck split through cover sprays.",
            "Avoid high copper rates on active peach foliage to prevent phytotoxicity."
        ],
        "prevention": [
            "Plant resistant peach varieties (e.g., Candor, Dixired, Harrow Beauty, Reliance).",
            "Establish windbreaks in sandy soils to minimize abrasive wind-driven sand injuries.",
            "Avoid excessive nitrogen applications that promote late, succulent growth."
        ],
        "professional_advice": "Rotate bactericide modes of action to prevent oxytetracycline tolerance in orchard populations.",
        "quick_questions": [
            "How can I prevent copper spray burn on peach leaves?",
            "What peach varieties have the best resistance to bacterial spot?",
            "Can bacterial spot on peach fruit spread in storage?"
        ]
    },
    "Peach___healthy": {
        "display_name": "Peach — Healthy Foliage",
        "plant": "Peach",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The peach foliage shows excellent vigor, displaying lanceolate bright green leaves with clean margins and no shot-holes, leaf curl, or bacterial spots.",
        "symptoms": [
            "Vibrant, glossy lanceolate leaves",
            "Intact leaf margins and supple petioles",
            "Absence of puckering, red blisters, or necrotic perforations"
        ],
        "causes": [
            "Optimal orchard sunlight, good soil drainage, and timely preventative maintenance."
        ],
        "treatment": [
            "No corrective treatment needed.",
            "Continue standard water management and balanced stone-fruit fertilization."
        ],
        "prevention": [
            "Apply dormant copper/chlorothalonil spray before bud swell in winter to prevent Peach Leaf Curl.",
            "Maintain an open center (vase) tree training system for sunlight penetration."
        ],
        "professional_advice": "Check branch scaffolds during winter pruning to maintain strong crotch angles.",
        "quick_questions": [
            "When should I spray for Peach Leaf Curl prevention?",
            "What is the best pruning shape for peach trees?",
            "How much water does a bearing peach tree require?"
        ]
    },
    "Pepper,_bell___Bacterial_spot": {
        "display_name": "Bell Pepper — Bacterial Spot",
        "plant": "Bell Pepper",
        "condition": "Bacterial Spot",
        "status": "diseased",
        "category": "Bacterial Infection",
        "severity": "High",
        "description": "Bacterial spot on bell pepper is caused by Xanthomonas euvesicatoria / vesicatoria. It produces small, water-soaked, blistering lesions on leaves and fruit, causing severe defoliation and sunscalded fruit.",
        "symptoms": [
            "Small (1–3 mm), dark brown, water-soaked circular to irregular lesions on leaves",
            "Spots on undersides of leaves appearing slightly raised or scab-like",
            "Extensive leaf yellowing and rapid defoliation",
            "Rough, raised, warty lesions on pepper fruit"
        ],
        "causes": [
            "Bacterial pathogen: Xanthomonas campestris pv. vesicatoria",
            "Warm, rainy, humid conditions with splashing rain or overhead irrigation",
            "Contaminated seeds or infected transplant seedlings"
        ],
        "treatment": [
            "Apply fixed copper bactericides tank-mixed with mancozeb for improved efficacy.",
            "Apply plant defense activators like acibenzolar-S-methyl (Actigard) preventatively.",
            "Remove and destroy severely infected individual plants to contain localized spread."
        ],
        "prevention": [
            "Use certified pathogen-free, hot-water treated seeds or resistant pepper hybrids (with race resistance 1–10).",
            "Use drip irrigation rather than overhead sprinklers to keep leaves dry.",
            "Rotate out of solanaceous crops (tomato, potato, eggplant) for at least 2 years."
        ],
        "professional_advice": "Ensure greenhouse transplant trays are sanitized thoroughly before each growing season.",
        "quick_questions": [
            "Why is copper mixed with mancozeb for bacterial spot?",
            "Can bacterial spot survive on dried pepper seeds?",
            "What are the best resistant bell pepper varieties?"
        ]
    },
    "Pepper,_bell___healthy": {
        "display_name": "Bell Pepper — Healthy Foliage",
        "plant": "Bell Pepper",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The bell pepper leaf exhibits superb health with smooth, deep green foliage, robust turgor, and no indication of bacterial spotting, phytophthora blight, or viral mottling.",
        "symptoms": [
            "Broad, unblemished emerald green leaves",
            "Even texture and strong leaf turgor",
            "No chlorosis, leaf curl, or necrotic margins"
        ],
        "causes": [
            "Well-balanced soil fertility, consistent drip irrigation, and good temperature regulation."
        ],
        "treatment": [
            "No disease treatment required.",
            "Provide consistent soil moisture and side-dress with calcium/potassium during fruit set."
        ],
        "prevention": [
            "Mulch with plastic or straw to prevent soil splashing onto lower foliage.",
            "Scout weekly for aphids and thrips to prevent virus vectoring."
        ],
        "professional_advice": "Monitor calcium levels to prevent blossom end rot in developing fruit.",
        "quick_questions": [
            "How do I prevent blossom end rot on bell peppers?",
            "What fertilizer ratio is best when peppers begin blooming?",
            "How much direct sunlight do bell peppers need?"
        ]
    },
    "Potato___Early_blight": {
        "display_name": "Potato — Early Blight",
        "plant": "Potato",
        "condition": "Early Blight",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate to High",
        "description": "Potato Early Blight is caused by Alternaria solani. It appears as dark brown to black circular lesions with characteristic concentric rings ('target board' pattern), typically starting on older lower foliage.",
        "symptoms": [
            "Dark brown circular spots with distinct concentric rings ('target board' pattern)",
            "Yellow chlorotic halos surrounding lesions",
            "Premature senescence of lower leaves moving upward",
            "Sunken, corky, dark lesions on tubers"
        ],
        "causes": [
            "Fungal pathogen: Alternaria solani",
            "Alternating periods of wet and dry weather under warm temperatures (24°C–29°C)",
            "Plant stress from heavy tuber bulking, low nitrogen, or drought"
        ],
        "treatment": [
            "Apply protective fungicides (chlorothalonil, mancozeb) or systemic fungicides (azoxystrobin, difenoconazole, boscalid) at first sign of lower leaf spots.",
            "Maintain adequate nitrogen and potassium fertility to reduce plant stress."
        ],
        "prevention": [
            "Plant certified disease-free seed potatoes.",
            "Practice a minimum 3-year crop rotation avoiding other Solanaceae crops.",
            "Use drip irrigation to prevent long leaf wetness durations."
        ],
        "professional_advice": "Apply fungicide before row closure when lower canopy becomes humid and susceptible.",
        "quick_questions": [
            "How do concentric rings form in Early Blight lesions?",
            "What is the difference between Early and Late Blight on potatoes?",
            "Can Early Blight infect the potato tubers underground?"
        ]
    },
    "Potato___Late_blight": {
        "display_name": "Potato — Late Blight",
        "plant": "Potato",
        "condition": "Late Blight",
        "status": "diseased",
        "category": "Oomycete Pathogen (High Risk)",
        "severity": "Critical",
        "description": "Potato Late Blight is caused by Phytophthora infestans (the pathogen responsible for the Irish Potato Famine). It is an extremely destructive water-mold disease that can destroy entire potato crops within days under cool, wet conditions.",
        "symptoms": [
            "Water-soaked, dark olive-brown to purplish-black lesions on leaves and stems",
            "Delicate white fungal-like sporulation on undersides of leaves during humid mornings",
            "Rapid collapse, blackening, and foul-smelling rot of the entire canopy",
            "Tubers developing a granular reddish-brown dry rot extending into flesh"
        ],
        "causes": [
            "Oomycete pathogen: Phytophthora infestans",
            "Cool (10°C–20°C), wet, foggy, or rainy weather with relative humidity above 90%",
            "Infected seed tubers or volunteer potato plants"
        ],
        "treatment": [
            "Apply targeted anti-oomycete fungicides (e.g., cymoxanil, mandipropamid, fluopicolide, or metalaxyl/mefenoxam) immediately.",
            "Destroy and bury severely infected patches immediately to prevent airborne spore release.",
            "Kill vines with desiccant 2–3 weeks before harvest to prevent tuber contamination at digging."
        ],
        "prevention": [
            "Plant certified late-blight-free seed tubers.",
            "Eliminate cull potato piles and volunteer potatoes in spring.",
            "Monitor local late blight forecasting decision support systems (e.g., BlightCast)."
        ],
        "professional_advice": "Report late blight sightings to regional extension services immediately to alert local growers.",
        "quick_questions": [
            "Why is Late Blight considered a plant pandemic risk?",
            "How quickly can Late Blight destroy a potato field?",
            "Can Late Blight survive in soil without tubers?"
        ]
    },
    "Potato___healthy": {
        "display_name": "Potato — Healthy Foliage",
        "plant": "Potato",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The potato foliage shows prime physiological health with deep green compound leaves, strong erect stems, and no signs of early blight target spots, late blight necrosis, or mosaic viruses.",
        "symptoms": [
            "Lush, uniformly green compound leaves",
            "Firm upright stems with healthy branching",
            "Zero lesions, sporulation, or leaf edge curling"
        ],
        "causes": [
            "Good soil hilling, balanced macronutrient supply, and consistent moisture management."
        ],
        "treatment": [
            "No disease treatment required.",
            "Maintain proper hilling around plant bases to protect developing tubers from sunlight exposure."
        ],
        "prevention": [
            "Perform regular preventative scouting during tuber initiation.",
            "Scout for Colorado potato beetle larvae and treat with Spinosad if necessary."
        ],
        "professional_advice": "Maintain balanced moisture during the critical tuber bulking period.",
        "quick_questions": [
            "When should I hill potatoes for maximum tuber growth?",
            "How often should potato foliage be inspected for blight?",
            "What soil nutrients are most important during tuber bulking?"
        ]
    },
    "Raspberry___healthy": {
        "display_name": "Raspberry — Healthy Cane Foliage",
        "plant": "Raspberry",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The raspberry foliage displays excellent cane vigor with vibrant serrated green leaves, clean canes, and no symptoms of spur blight, cane botrytis, rust, or root rot.",
        "symptoms": [
            "Healthy trifoliate leaves with vibrant green color",
            "Strong, upright primocanes and floricanes",
            "No purplish lesions, leaf scorch, or powdery mildew"
        ],
        "causes": [
            "Well-aerated loamy soil, good trellis support, and timely cane pruning."
        ],
        "treatment": [
            "No disease treatment required.",
            "Ensure regular irrigation through drip lines to support berry sizing."
        ],
        "prevention": [
            "Prune spent floricanes immediately after summer harvest to ground level.",
            "Maintain cane row width under 45 cm (18 inches) to ensure sunlight and air penetration."
        ],
        "professional_advice": "Mulch cane rows to suppress weeds and conserve soil moisture.",
        "quick_questions": [
            "When should spent raspberry floricanes be pruned?",
            "How wide should raspberry cane rows be kept?",
            "What trellis system works best for everbearing raspberries?"
        ]
    },
    "Soybean___healthy": {
        "display_name": "Soybean — Healthy Foliage",
        "plant": "Soybean",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The soybean plant shows optimal physiological development with rich green trifoliate leaves, healthy nodules, and zero symptoms of Asian soybean rust, frogeye leaf spot, or sudden death syndrome.",
        "symptoms": [
            "Uniform green trifoliate foliage",
            "Intact leaf margins and healthy pod development",
            "Absence of interveinal necrosis or rust pustules"
        ],
        "causes": [
            "Proper Bradyrhizobium inoculation, good drainage, and optimal planting depth."
        ],
        "treatment": [
            "No disease treatment required.",
            "Monitor pod development through R3–R5 growth stages."
        ],
        "prevention": [
            "Maintain crop rotation with corn or small grains.",
            "Scout for soybean aphids and stink bugs during seed fill."
        ],
        "professional_advice": "Perform tissue testing at R1/R2 to evaluate potassium and sulfur levels.",
        "quick_questions": [
            "What are the critical scouting stages for soybean diseases?",
            "How does nitrogen fixation work in healthy soybean nodules?",
            "What row spacing produces the highest soybean canopy density?"
        ]
    },
    "Squash___Powdery_mildew": {
        "display_name": "Squash — Powdery Mildew",
        "plant": "Squash / Cucurbit",
        "condition": "Powdery Mildew",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate to High",
        "description": "Powdery mildew of cucurbits is caused by Podosphaera xanthii and Erysiphe cichoracearum. It creates characteristic white, powdery talc-like patches on both sides of leaves, petioles, and stems, leading to early vine decline.",
        "symptoms": [
            "Circular white powdery fungal spots on upper and lower leaf surfaces",
            "Leaves turning yellow, then brown, brittle, and drying out prematurely",
            "Sunscalded, poorly flavored, or undersized squash fruit due to leaf loss"
        ],
        "causes": [
            "Fungal pathogens: Podosphaera xanthii and Erysiphe cichoracearum",
            "High relative humidity coupled with warm temperatures (20°C–27°C) and shade",
            "Unlike most fungi, powdery mildew does not require standing water on leaves to infect"
        ],
        "treatment": [
            "Spray organic treatments such as potassium bicarbonate (Kaligreen), neem oil, or sulfur at first spot appearance.",
            "Apply systemic fungicides (e.g., quinoxyfen, triflumizole, fluxapyroxad) in commercial production.",
            "Do not spray sulfur when temperatures exceed 30°C (85°F) to avoid phytotoxicity."
        ],
        "prevention": [
            "Plant powdery mildew-resistant squash varieties (e.g., Success PM, Dunja, Expedition).",
            "Ensure wide plant spacing (at least 90–120 cm between rows) for air movement.",
            "Plant in full sun locations."
        ],
        "professional_advice": "Rotate fungicide chemical classes (FRAC groups) to prevent powdery mildew resistance.",
        "quick_questions": [
            "Can baking soda spray cure powdery mildew on squash?",
            "What temperature is too hot for sulfur spray?",
            "How do resistant squash varieties fight off powdery mildew?"
        ]
    },
    "Strawberry___Leaf_scorch": {
        "display_name": "Strawberry — Leaf Scorch",
        "plant": "Strawberry",
        "condition": "Leaf Scorch",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate",
        "description": "Strawberry Leaf Scorch is caused by Diplocarpon earlianum. It produces numerous small, irregular dark purple to reddish blotches that can coalesce, causing the leaf margins to curl upward and look 'scorched'.",
        "symptoms": [
            "Small, irregular purple spots (1–5 mm) scattered over the upper leaf surface",
            "Centers of spots remaining dark purple to brownish (without the white center of leaf spot)",
            "Leaves curling upward along margins and taking on a burnt, scorched appearance",
            "Infection on calyx (cap) causing brown discoloration and unmarketable fruit"
        ],
        "causes": [
            "Fungal pathogen: Diplocarpon earlianum",
            "Frequent rainfall or overhead irrigation with long leaf wetness periods",
            "Overcrowded strawberry matted rows with stagnant air"
        ],
        "treatment": [
            "Apply protective fungicides (captan, pyraclostrobin, or copper) early in spring.",
            "Mow and renovate matted row beds immediately after harvest, removing infected foliage."
        ],
        "prevention": [
            "Plant resistant strawberry cultivars (e.g., Allstar, Earliglow, Tribute).",
            "Use drip tape irrigation rather than overhead sprinklers.",
            "Maintain narrow bed widths (30–45 cm) and thin runner plants."
        ],
        "professional_advice": "Post-harvest renovation and leaf destruction significantly suppresses the primary inoculum for next spring.",
        "quick_questions": [
            "How do I tell Strawberry Leaf Scorch from Common Leaf Spot?",
            "What is post-harvest bed renovation for strawberries?",
            "Does leaf scorch harm strawberry root crowns?"
        ]
    },
    "Strawberry___healthy": {
        "display_name": "Strawberry — Healthy Foliage",
        "plant": "Strawberry",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The strawberry foliage exhibits excellent health with rich green trifoliate leaves, robust crowns, clean petioles, and zero signs of leaf scorch, leaf spot, or powdery mildew.",
        "symptoms": [
            "Glossy dark green leaves with sharp, uniform serrations",
            "Strong crown development and clean runner stolons",
            "Absence of purple spots or brown scorched margins"
        ],
        "causes": [
            "Raised bed plasticulture or clean straw mulch, good soil drainage, and proper sunlight."
        ],
        "treatment": [
            "No disease treatment required.",
            "Maintain uniform drip moisture, especially during flowering and fruit ripening."
        ],
        "prevention": [
            "Mulch beds with clean wheat straw or black plastic to keep fruit and leaves off bare soil.",
            "Renew older planting beds every 3–4 years to maintain high vigor."
        ],
        "professional_advice": "Check soil electrical conductivity and nitrogen levels periodically.",
        "quick_questions": [
            "What mulch is best for backyard strawberry beds?",
            "How many years do strawberry plants remain productive?",
            "How much water do strawberries need when fruiting?"
        ]
    },
    "Tomato___Bacterial_spot": {
        "display_name": "Tomato — Bacterial Spot",
        "plant": "Tomato",
        "condition": "Bacterial Spot",
        "status": "diseased",
        "category": "Bacterial Infection",
        "severity": "High",
        "description": "Bacterial spot of tomato is caused by four species of Xanthomonas (X. euvesicatoria, X. perforans, X. gardneri, X. vesicatoria). It causes small, dark, water-soaked leaf spots and scabby lesions on green fruit, resulting in severe defoliation and sunscald.",
        "symptoms": [
            "Small (1–3 mm), circular, dark brown to black water-soaked spots on leaves",
            "Spots surrounded by distinct yellow chlorotic halos",
            "Leaves becoming severely blighted, turning brown and dropping prematurely",
            "Fruit developing small, slightly raised, blister-like dark scabs with rough margins"
        ],
        "causes": [
            "Bacterial pathogens: Xanthomonas species",
            "Warm, humid, rainy weather (24°C–30°C) with wind-driven rain",
            "Infected seed lots or contaminated transplants"
        ],
        "treatment": [
            "Apply copper-based bactericides combined with mancozeb (which increases available copper ions).",
            "Apply biological controls like Bacillus amyloliquefaciens (Serenade ASO) or bacteriophage products (AgriPhage).",
            "Avoid handling or pruning wet tomato plants."
        ],
        "prevention": [
            "Use certified disease-free, hot-water treated seeds and inspected transplants.",
            "Implement a minimum 2 to 3-year crop rotation out of solanaceous crops.",
            "Water with drip irrigation only; avoid all overhead watering."
        ],
        "professional_advice": "Bacterial spot spreads rapidly via water droplets; sanitize tomato cages and stakes at end of season.",
        "quick_questions": [
            "Why is overhead watering dangerous for tomato plants?",
            "Can bacteriophage sprays cure bacterial spot?",
            "How do I sanitize tomato stakes and cages?"
        ]
    },
    "Tomato___Early_blight": {
        "display_name": "Tomato — Early Blight",
        "plant": "Tomato",
        "condition": "Early Blight",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate to High",
        "description": "Early blight is a common fungal disease of tomatoes caused by Alternaria linariae (formerly A. solani). It begins on the oldest lower leaves with circular brown lesions with distinct concentric target rings.",
        "symptoms": [
            "Circular brown-to-black spots with concentric target-like rings on lower leaves",
            "Yellow chlorotic halos surrounding lesions",
            "Lower foliage yellowing, dying, and dropping off from bottom up",
            "Dark, leathery, sunken cankers at the stem base or calyx end of fruit"
        ],
        "causes": [
            "Fungal pathogen: Alternaria linariae / Alternaria solani",
            "Warm temperatures (24°C–29°C) with wet foliage from dew or rain",
            "Soil splash carrying overwintered fungal spores onto bottom leaves"
        ],
        "treatment": [
            "Prune off and discard the lowest 30 cm (12 inches) of infected bottom leaves.",
            "Apply fungicides such as chlorothalonil, copper, or biofungicides (Bacillus subtilis) at 7–10 day intervals.",
            "Mulch around plant bases immediately to stop soil splash."
        ],
        "prevention": [
            "Stake or cage tomato plants to keep foliage elevated off the ground.",
            "Space plants at least 60–90 cm apart for strong cross-ventilation.",
            "Rotate crops annually and clean up all tomato vine debris in autumn."
        ],
        "professional_advice": "Early blight is manageable if caught early by pruning bottom leaves and maintaining consistent mulch cover.",
        "quick_questions": [
            "How high should I prune lower tomato leaves to prevent blight?",
            "What organic mulch best prevents soil splash?",
            "Can tomato early blight live in garden soil over winter?"
        ]
    },
    "Tomato___Late_blight": {
        "display_name": "Tomato — Late Blight",
        "plant": "Tomato",
        "condition": "Late Blight",
        "status": "diseased",
        "category": "Oomycete Pathogen (High Risk)",
        "severity": "Critical",
        "description": "Late blight is a catastrophic disease caused by the oomycete Phytophthora infestans. Under cool, wet conditions, it can infect all plant parts, turning leaves and stems black and rotting green fruit within a few days.",
        "symptoms": [
            "Large, irregular, water-soaked greasy gray-green lesions on leaves",
            "Lesions turning dark brown to purplish-black rapidly",
            "White, frosty fungal sporulation on leaf undersides in humid conditions",
            "Dark brown, greasy, firm rot on green and ripe tomato fruit",
            "Entire plant wilting and collapsing as if killed by frost"
        ],
        "causes": [
            "Oomycete pathogen: Phytophthora infestans",
            "Cool (15°C–22°C), wet, rainy, or overcast weather with continuous high humidity",
            "Airborne sporangia blown from nearby infected potato or tomato fields"
        ],
        "treatment": [
            "Apply specialized late blight fungicides (e.g., mandipropamid, cyazofamid, chlorothalonil, or copper) immediately upon regional disease alert.",
            "Remove and bag infected plants immediately during dry midday weather to avoid spreading airborne spores.",
            "Do NOT compost late blight-infected plants in home compost piles."
        ],
        "prevention": [
            "Plant resistant tomato varieties (e.g., Mountain Magic, Defiant PhR, Plum Regal, Iron Lady).",
            "Keep foliage completely dry by growing under high tunnels or using drip irrigation.",
            "Destroy all volunteer tomatoes and potatoes in spring."
        ],
        "professional_advice": "Check regional late-blight tracking maps (usablight.org) and act immediately if reports occur within 30 miles.",
        "quick_questions": [
            "What should I do immediately if my tomato has Late Blight?",
            "Can I eat green tomatoes picked from a late blight infected vine?",
            "Which tomato cultivars are most resistant to Late Blight?"
        ]
    },
    "Tomato___Leaf_Mold": {
        "display_name": "Tomato — Leaf Mold",
        "plant": "Tomato",
        "condition": "Leaf Mold",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate",
        "description": "Tomato leaf mold is caused by Passalora fulva (syn. Cladosporium fulvum). It primarily affects greenhouse, high tunnel, or densely planted outdoor tomatoes where relative humidity stays above 85%.",
        "symptoms": [
            "Pale green to yellowish spots with indefinite margins on upper leaf surfaces",
            "Dense, velvety olive-green to brownish-gray mold growth on leaf undersides",
            "Leaves yellowing, curling, withering, and dropping prematurely",
            "Fruit symptoms are rare, but blossom drop can reduce overall yield"
        ],
        "causes": [
            "Fungal pathogen: Passalora fulva",
            "High relative humidity (>85%) and moderate temperatures (21°C–24°C)",
            "Poor air circulation inside greenhouses and high tunnels"
        ],
        "treatment": [
            "Increase greenhouse ventilation by opening ridge vents, end walls, and running horizontal airflow fans.",
            "Apply copper fungicides or biofungicides (Bacillus subtilis, Trichoderma harzianum).",
            "Prune suckers and lower foliage to promote air movement."
        ],
        "prevention": [
            "Plant tomato varieties with genetic resistance to multiple races of Passalora fulva (Cf genes).",
            "Space plants generously in protected cultivation.",
            "Avoid overhead watering and heat greenhouses slightly at sunset to prevent condensation."
        ],
        "professional_advice": "Manage humidity below 85% in greenhouses to break the fungal sporulation cycle completely.",
        "quick_questions": [
            "How do I lower greenhouse humidity to stop tomato leaf mold?",
            "What do olive-green patches on leaf undersides mean?",
            "Which greenhouse tomato varieties are leaf mold resistant?"
        ]
    },
    "Tomato___Septoria_leaf_spot": {
        "display_name": "Tomato — Septoria Leaf Spot",
        "plant": "Tomato",
        "condition": "Septoria Leaf Spot",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate to High",
        "description": "Septoria leaf spot is caused by the fungus Septoria lycopersici. It is one of the most destructive foliar diseases of tomatoes in humid climates, causing hundreds of tiny circular spots on lower leaves that lead to rapid defoliation.",
        "symptoms": [
            "Numerous small (2–3 mm), circular spots with grayish-white centers and dark brown borders",
            "Tiny black specks (pycnidia) visible inside the center of each spot using a hand lens",
            "Leaves yellowing and dropping rapidly starting from the bottom of the plant",
            "Stems showing similar small elongated dark lesions; fruit is rarely infected directly"
        ],
        "causes": [
            "Fungal pathogen: Septoria lycopersici",
            "Warm temperatures (20°C–26°C) and extended wet weather or heavy dew",
            "Spreading by splashing rain from soil and handling wet foliage"
        ],
        "treatment": [
            "Remove heavily spotted lower leaves immediately.",
            "Apply protective fungicides (chlorothalonil, copper octanoate, mancozeb) at first symptom onset on a 7–14 day schedule.",
            "Apply thick organic mulch (straw, wood shavings) under plants to prevent spore splash."
        ],
        "prevention": [
            "Stake and cage plants to keep foliage off the ground.",
            "Water strictly at the soil level using drip irrigation.",
            "Practice a 3-year crop rotation out of solanaceous vegetables."
        ],
        "professional_advice": "Septoria leaf spot does not directly rot fruit, but loss of leaf canopy causes severe sunscald on ripening tomatoes.",
        "quick_questions": [
            "How does Septoria spot differ from Early Blight?",
            "What are the tiny black specks inside Septoria lesions?",
            "How do I protect tomato fruit from sunscald after defoliation?"
        ]
    },
    "Tomato___Spider_mites Two-spotted_spider_mite": {
        "display_name": "Tomato — Two-Spotted Spider Mites",
        "plant": "Tomato",
        "condition": "Two-Spotted Spider Mites",
        "status": "diseased",
        "category": "Pest Infestation",
        "severity": "Moderate to High",
        "description": "Two-spotted spider mites (Tetranychus urticae) are tiny arachnids that feed by piercing plant cells and sucking out chlorophyll. They proliferate rapidly in hot, dry, dusty weather, causing fine yellow stippling and silky webbing.",
        "symptoms": [
            "Fine yellow or white stippling (pinpoint speckling) across the upper leaf surface",
            "Leaves turning bronze, pale yellow, or scorched as populations rise",
            "Fine silky webbing visible on leaf undersides and branch tips",
            "Tiny moving specks (yellowish-green with two dark spots) visible under magnification"
        ],
        "causes": [
            "Pest: Tetranychus urticae (Two-Spotted Spider Mite)",
            "Hot (30°C+), dry, and dusty environmental conditions",
            "Overuse of broad-spectrum synthetic insecticides (e.g., pyrethroids) that kill natural predatory mites"
        ],
        "treatment": [
            "Spray insecticidal soap, neem oil, or horticultural mineral oil, ensuring direct coverage of leaf undersides.",
            "Release biological control agents such as predatory mites (Phytoseiulus persimilis or Neoseiulus californicus).",
            "Wash plants with a strong jet of water in home gardens to disrupt webbing and dislodge mites."
        ],
        "prevention": [
            "Keep greenhouse and garden areas adequately humidified and free of dust.",
            "Avoid broad-spectrum pyrethroid sprays that trigger severe mite flare-ups.",
            "Keep plants well-watered to prevent drought stress."
        ],
        "professional_advice": "Rotate miticides with different modes of action (e.g., bifenazate, spiromesifen) to avoid rapid resistance development.",
        "quick_questions": [
            "Why do spider mite outbreaks happen after spraying insecticides?",
            "How do predatory mites control two-spotted spider mites?",
            "How often should I spray insecticidal soap for spider mites?"
        ]
    },
    "Tomato___Target_Spot": {
        "display_name": "Tomato — Target Spot",
        "plant": "Tomato",
        "condition": "Target Spot",
        "status": "diseased",
        "category": "Fungal Infection",
        "severity": "Moderate to High",
        "description": "Target spot is caused by the fungus Corynespora cassiicola. It attacks tomato foliage, stems, and fruit, producing circular brown lesions with subtle concentric rings that can lead to rapid canopy thinning in warm, humid climates.",
        "symptoms": [
            "Small pinpoint brown spots on leaves expanding into larger circular brown lesions with light brown centers and dark borders",
            "Lesions displaying faint concentric rings resembling a target board",
            "Upper canopy defoliation in severe outbreaks",
            "Small, sunken, circular lesions on green and ripe fruit"
        ],
        "causes": [
            "Fungal pathogen: Corynespora cassiicola",
            "Warm temperatures (20°C–28°C) accompanied by high humidity (>80%) and long dew periods",
            "Dense, unpruned canopies that trap moisture"
        ],
        "treatment": [
            "Apply fungicides such as azoxystrobin + difenoconazole, penthiopyrad, or copper + mancozeb.",
            "Prune lower suckers and inner foliage to maximize airflow.",
            "Remove and destroy infected leaf litter."
        ],
        "prevention": [
            "Maintain wide plant spacing (60–90 cm) in rows.",
            "Use drip irrigation exclusively to prevent leaf wetting.",
            "Rotate crops with non-host plants (e.g., corn, grass covers)."
        ],
        "professional_advice": "Differentiate target spot from early blight and bacterial spot by laboratory culturing or microscopic inspection of Corynespora conidia.",
        "quick_questions": [
            "How can I tell Target Spot apart from Early Blight?",
            "Can Target Spot infect tomato fruit before harvest?",
            "What fungicide rotation works best for Corynespora?"
        ]
    },
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": {
        "display_name": "Tomato — Yellow Leaf Curl Virus (TYLCV)",
        "plant": "Tomato",
        "condition": "Tomato Yellow Leaf Curl Virus",
        "status": "diseased",
        "category": "Viral Infection (Insect-vectored)",
        "severity": "Critical",
        "description": "Tomato Yellow Leaf Curl Virus (TYLCV) is a devastating begomovirus transmitted by the sweetpotato whitefly (Bemisia tabaci). It stunts plants drastically and causes upward leaf curling with severe chlorosis, resulting in almost complete yield loss.",
        "symptoms": [
            "Severe upward curling and cupping of leaf margins (boat-shaped leaves)",
            "Interveinal chlorosis and yellowing along leaf margins",
            "Severe stunting and bushy, erect 'bonsai-like' plant architecture",
            "Heavy blossom drop with few or no fruit setting if infected early"
        ],
        "causes": [
            "Begomovirus: Tomato Yellow Leaf Curl Virus (TYLCV)",
            "Vectored by Sweetpotato/Silverleaf Whitefly (Bemisia tabaci)",
            "Not seed-transmitted; requires insect vector or vegetative propagation"
        ],
        "treatment": [
            "No chemical cure exists once a plant is infected with TYLCV.",
            "Rogue (remove and destroy) infected plants immediately in plastic bags to prevent whiteflies from vectoring the virus to neighboring plants.",
            "Control whitefly populations using systemic insecticides (e.g., dinotefuran, cyantraniliprole) or insecticidal soaps and yellow sticky traps."
        ],
        "prevention": [
            "Plant TYLCV-resistant tomato cultivars (e.g., Tycoon, Charger, Skyway, Red Bounty, Tribute).",
            "Use fine insect netting (50-mesh) on greenhouse and high tunnel openings.",
            "Maintain a weed-free zone around fields to remove alternate whitefly hosts."
        ],
        "professional_advice": "Planting resistant varieties is the single most effective long-term management strategy against TYLCV.",
        "quick_questions": [
            "Can a tomato plant recover from Yellow Leaf Curl Virus?",
            "How do whiteflies spread TYLCV between gardens?",
            "What are the best TYLCV-resistant tomato cultivars?"
        ]
    },
    "Tomato___Tomato_mosaic_virus": {
        "display_name": "Tomato — Tomato Mosaic Virus (ToMV)",
        "plant": "Tomato",
        "condition": "Tomato Mosaic Virus",
        "status": "diseased",
        "category": "Viral Infection (Mechanical Transmission)",
        "severity": "High",
        "description": "Tomato Mosaic Virus (ToMV) is a highly stable tobamovirus. It causes mottled light and dark green patterns on leaves, distortion (strapping/'shoestringing'), and internal browning of fruit. It spreads easily on hands, tools, and clothing.",
        "symptoms": [
            "Mottled light and dark green mosaic patterns on leaves",
            "Leaf distortion, blistering, puckering, or fern-like 'shoestring' narrowing",
            "Stunted plant growth and reduced vigor",
            "Uneven fruit ripening, brown necrotic streaks, and internal browning of fruit walls"
        ],
        "causes": [
            "Tobamovirus: Tomato Mosaic Virus (ToMV)",
            "Mechanical transmission via contaminated hands, pruning shears, stakes, or smokers' tobacco products",
            "Infected seed coats or root-to-root contact"
        ],
        "treatment": [
            "No chemical treatment can cure a virus-infected plant.",
            "Immediately remove and burn/bag infected plants to stop transmission to adjacent vines.",
            "Disinfect all tools, wire cages, and hands with a 20% non-fat dry milk solution or 10% trisodium phosphate (TSP)."
        ],
        "prevention": [
            "Plant resistant tomato varieties labeled with 'ToMV' or 'TMV'.",
            "Wash hands thoroughly with soap before handling tomato plants, especially if using tobacco products.",
            "Buy certified pathogen-free seeds from reputable seed suppliers."
        ],
        "professional_advice": "Tobamoviruses remain infectious on dried plant debris and tools for years; thorough tool sanitation is critical.",
        "quick_questions": [
            "Why is milk solution used to sanitize tools against mosaic virus?",
            "Can smoking cigarettes spread mosaic virus to tomato vines?",
            "How do I sanitize tomato pots and stakes after a ToMV outbreak?"
        ]
    },
    "Tomato___healthy": {
        "display_name": "Tomato — Healthy Foliage",
        "plant": "Tomato",
        "condition": "Healthy",
        "status": "healthy",
        "category": "Healthy Plant",
        "severity": "None",
        "description": "The tomato plant shows prime health and vigor with rich green pinnate leaves, robust stems, strong blossom clusters, and no signs of bacterial spotting, blights, or viral mosaic.",
        "symptoms": [
            "Lush, deeply colored green foliage with crisp edges",
            "Strong central stems with active apical growth",
            "Clean leaf undersides with no mold or insect pests"
        ],
        "causes": [
            "Optimal sunlight (6–8+ hours), regular watering, and balanced soil fertility."
        ],
        "treatment": [
            "No disease treatment required.",
            "Maintain consistent drip watering and apply balanced tomato fertilizer (with adequate calcium and potassium)."
        ],
        "prevention": [
            "Prune suckers and lowest foliage to maintain strong airflow.",
            "Maintain a 5–7 cm layer of organic mulch to regulate soil temperature and moisture.",
            "Support plants with sturdy stakes, trellises, or cages."
        ],
        "professional_advice": "Consistent watering helps prevent physiological disorders like blossom end rot and fruit splitting.",
        "quick_questions": [
            "How often should I fertilize healthy tomato plants?",
            "What is the proper way to prune tomato suckers?",
            "How do I prevent blossom end rot in tomatoes?"
        ]
    }
}

def get_disease_info(label_key: str) -> dict:
    """
    Retrieve structured agronomic information for a given model label.
    Falls back gracefully if an unknown label is passed.
    """
    if not label_key:
        label_key = "General___Plant_Care"

    if label_key in DISEASE_KNOWLEDGE_BASE:
        data = dict(DISEASE_KNOWLEDGE_BASE[label_key])
        data["raw_name"] = label_key
        data["disease_key"] = label_key
        return data

    # Try case-insensitive and normalized lookup
    lower_map = {k.lower(): k for k in DISEASE_KNOWLEDGE_BASE}
    if label_key.lower() in lower_map:
        matched_key = lower_map[label_key.lower()]
        data = dict(DISEASE_KNOWLEDGE_BASE[matched_key])
        data["raw_name"] = matched_key
        data["disease_key"] = matched_key
        return data

    norm_key = label_key.replace(" — ", "___").replace(" - ", "___").replace(" ", "_")
    if norm_key in DISEASE_KNOWLEDGE_BASE:
        data = dict(DISEASE_KNOWLEDGE_BASE[norm_key])
        data["raw_name"] = norm_key
        data["disease_key"] = norm_key
        return data
    if norm_key.lower() in lower_map:
        matched_key = lower_map[norm_key.lower()]
        data = dict(DISEASE_KNOWLEDGE_BASE[matched_key])
        data["raw_name"] = matched_key
        data["disease_key"] = matched_key
        return data
    
    # Generic fallback
    clean_title = label_key.replace("___", " — ").replace("_", " ")
    return {
        "raw_name": label_key,
        "display_name": clean_title,
        "plant": clean_title.split(" — ")[0] if " — " in clean_title else "Plant",
        "condition": clean_title.split(" — ")[1] if " — " in clean_title else clean_title,
        "status": "healthy" if "healthy" in label_key.lower() else "diseased",
        "category": "Healthy Plant" if "healthy" in label_key.lower() else "Plant Condition",
        "severity": "None" if "healthy" in label_key.lower() else "Moderate",
        "description": f"Condition detected: {clean_title}. Consult an agricultural specialist for localized diagnosis.",
        "symptoms": ["Visible irregularities on foliage"],
        "causes": ["Pathogen infection or environmental condition"],
        "treatment": ["Isolate affected plants and apply appropriate agricultural treatments."],
        "prevention": ["Maintain good cultural practices, sanitation, and balanced nutrition."],
        "professional_advice": "Consult your local agricultural extension service.",
        "quick_questions": [
            "What are the best general care steps for this plant?",
            "How do I prevent diseases in this crop?",
            "What organic solutions protect this plant?"
        ]
    }
