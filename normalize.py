final_name = {
    # fragrance
    "parfum": "fragrance",
    "perfume": "fragrance",
    "fragrance": "fragrance",

    # preservatives
    "methylisothiazolinone": "methylisothiazolinone",
    "methylchloroisothiazolinone": "methylchloroisothiazolinone",
    "mi": "methylisothiazolinone",
    "mci": "methylchloroisothiazolinone",

    "dmdm hydantoin": "dmdm hydantoin",
    "imidazolidinyl urea": "imidazolidinyl urea",
    "diazolidinyl urea": "diazolidinyl urea",
    "quaternium 15": "quaternium-15",
    "quaternium-15": "quaternium-15",

    # formaldehyde
    "formaldehyde": "formaldehyde",

    # essential oils (common INCI names)
    "lavandula angustifolia oil": "lavender oil",
    "lavender oil": "lavender oil",
    "mentha piperita oil": "peppermint oil",
    "peppermint oil": "peppermint oil",
    "eucalyptus globulus leaf oil": "eucalyptus oil",
    "eucalyptus oil": "eucalyptus oil",
    "melaleuca alternifolia leaf oil": "tea tree oil",
    "tea tree oil": "tea tree oil",
    "citrus aurantium dulcis peel oil": "citrus oil",
    "citrus oil": "citrus oil",

    # alcohols
    "alcohol denat": "alcohol denat",
    "denatured alcohol": "alcohol denat",
    "ethanol": "ethanol",
    "isopropyl alcohol": "isopropyl alcohol",

    # surfactants
    "sodium lauryl sulfate": "sodium lauryl sulfate",
    "sls": "sodium lauryl sulfate",
    "ammonium lauryl sulfate": "ammonium lauryl sulfate",

    # acids
    "glycolic acid": "glycolic acid",
    "salicylic acid": "salicylic acid",
    "lactic acid": "lactic acid",

    # preservatives / solvents
    "benzyl alcohol": "benzyl alcohol",
    "phenoxyethanol": "phenoxyethanol",
    "propylene glycol": "propylene glycol",

    # actives
    "retinol": "retinol",
    "retinal": "retinal",
    "retinaldehyde": "retinal",
    "tretinoin": "tretinoin"
}


def clean_ingredient_name(name):
    name = name.lower().strip()
    name = name.replace("(", "").replace(")", "")
    return name


def normalize_ingredient(name):
    name = clean_ingredient_name(name)
    if name in final_name:
        return final_name[name]
    
    return name