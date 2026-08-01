from extract import extract_data

def transform_data():
    df = extract_data()
    df = df.drop_duplicates().reset_index(drop=True)
    """
    Cleans and transforms the logistics dataset.
    Returns a cleaned pandas DataFrame.
    """
    # Translate shipment types
    shipment_type_mapping = {
        "Kara": "Road",
        "Deniz": "Sea",
        "Hava": "Air"  
    }
    # Translate customer segments
    customer_segment_mapping = {
        "Bireysel": "Individual",
        "Kurumsal": "Corporate"
    }

    #Translate delivery status
    on_time_mapping = {
        1: "On Time",
        0: "Late"
    }


    df["Shipment_Type"] = df["Shipment_Type"].replace(shipment_type_mapping)
    df["Customer_Segment"] = df["Customer_Segment"].replace(customer_segment_mapping)
    df["On_Time"] = df["On_Time"].replace(on_time_mapping)
    return df