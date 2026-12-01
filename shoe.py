def store_bill(shoe, clothes, phone, watch, speaker=0.0):
    total = shoe + clothes + phone + watch + speaker
    return (
        f"Shoes: {shoe}\n"
        f"Clothes: {clothes}\n"
        f"Smartphone: {phone}\n"
        f"Smart Watch: {watch}\n"
        f"Bluetooth Speaker: {speaker}\n"
        f"Total Purchase Amount: {total}"
    )
