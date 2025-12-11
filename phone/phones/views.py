from django.shortcuts import render

phones = [
    {
        "name": "iPhone 15 Pro",
        "slug": "iphone-15-pro",
        "image_url": "https://media.istockphoto.com/id/1688218978/photo/antalya-turkey-newly-released-natural-titanium-iphone-15-pro-mockup-set-with-back-and-front.jpg?s=612x612&w=0&k=20&c=-7R4UHjlol6hJqnvYYHrzeWYDqa-O1pE0ktxigCEqNg=",
        "specifications": {
            "display": "6.7-inch Super Retina XDR",
            "processor": "A17 Pro chip",
            "ram": "8GB",
            "storage": "128GB/256GB/512GB/1TB",
            "camera": "48MP Main + 12MP Ultra Wide + 12MP 5x Telephoto",
            "battery": "4422 mAh",
            "os": "iOS 17"
        }
    },
    {
        "name": "Samsung Galaxy S24 Ultra",
        "slug": "samsung-galaxy-s24-ultra",
        "image_url": "https://media.istockphoto.com/id/1962578428/photo/varna-bulgaria-25th-january-2024-new-smartphone-samsung-galaxy-s24-ultra-with-s-pen-on-screen.jpg?s=612x612&w=0&k=20&c=IE78vpPWA8VA-bvfa0DAbqq_ac-7ErNe2D266nRIDTk=",
        "specifications": {
            "display": "6.8-inch Dynamic AMOLED 2X",
            "processor": "Snapdragon 8 Gen 3",
            "ram": "12GB",
            "storage": "256GB/512GB/1TB",
            "camera": "200MP Main + 12MP Ultra Wide + 50MP 5x Telephoto + 10MP 3x Telephoto",
            "battery": "5000 mAh",
            "os": "Android 14 (One UI 6.1)"
        }
    },
   
    {
        "name": "OnePlus 12",
        "slug": "oneplus-12",
        "image_url": "https://media.istockphoto.com/id/1310360482/photo/oneplus-9-pro-5g-in-pine-green-color.jpg?s=612x612&w=0&k=20&c=dG-o0XHDzJFqIILOCu_Cs57giXoR44SA1mpS5KjJRUg=",
        "specifications": {
            "display": "6.82-inch LTPO AMOLED",
            "processor": "Snapdragon 8 Gen 3",
            "ram": "12GB/16GB/24GB",
            "storage": "256GB/512GB/1TB",
            "camera": "50MP Main + 48MP Ultra Wide + 64MP 3x Telephoto",
            "battery": "5400 mAh",
            "os": "Android 14 (OxygenOS 14)"
        }
    },
    {
        "name": "Xiaomi 14 Pro",
        "slug": "xiaomi-14-pro",
        "image_url": "https://media.istockphoto.com/id/2152858381/photo/smartphone-xiaomi-13t-meadow-green-close-up-camera.jpg?s=612x612&w=0&k=20&c=8q5ks3CtIToVL2qz7Yp8dyb8D9u9eA3iSwiqBXp6pxQ=",
        "specifications": {
            "display": "6.73-inch LTPO AMOLED",
            "processor": "Snapdragon 8 Gen 3",
            "ram": "12GB/16GB",
            "storage": "256GB/512GB/1TB",
            "camera": "50MP Main + 50MP Ultra Wide + 50MP Telephoto",
            "battery": "4880 mAh",
            "os": "Android 14 (HyperOS)"
        }
    },
    {
        "name": "Samsung Galaxy Z Fold 5",
        "slug": "samsung-galaxy-z-fold-5",
        "image_url": "https://media.istockphoto.com/id/1459395392/photo/brand-new-samsung-galaxy-z-fold-4-in-grey-green-color-smartphone-folding-screen-open-position.jpg?s=612x612&w=0&k=20&c=JR5MbsZ7Kv0bFuloa7ZKkOrOahmYS3RCGcg_-uhp9eA=",
        "specifications": {
            "display": "7.6-inch Main + 6.2-inch Cover",
            "processor": "Snapdragon 8 Gen 2",
            "ram": "12GB",
            "storage": "256GB/512GB/1TB",
            "camera": "50MP Main + 12MP Ultra Wide + 10MP Telephoto",
            "battery": "4400 mAh",
            "os": "Android 13 (One UI 5.1.1)"
        }
    },
    {
        "name": "iPhone 14",
        "slug": "iphone-14",
        "image_url": "https://media.istockphoto.com/id/1360563991/photo/iphone-13-pro-in-white-background-new-smartphone-from-apple-company-close-up.jpg?s=612x612&w=0&k=20&c=TmlB8YCgRjHOAHUe3cOJ0mcxGoqfliehLIUQ4vSC0Nk=",
        "specifications": {
            "display": "6.1-inch Super Retina XDR",
            "processor": "A15 Bionic",
            "ram": "6GB",
            "storage": "128GB/256GB/512GB",
            "camera": "12MP Dual (Main + Ultra Wide)",
            "battery": "3279 mAh",
            "os": "iOS 16"
        }
    },
    {
        "name": "Nothing Phone 2",
        "slug": "nothing-phone-2",
        "image_url": "https://media.istockphoto.com/id/1357855356/photo/modern-smartphones-mockup.jpg?s=612x612&w=0&k=20&c=rU_I9KVqU6POmRp3Cnw_6rtJNhD3pyzUrJ_NKs7HEEI=",
        "specifications": {
            "display": "6.7-inch LTPO OLED",
            "processor": "Snapdragon 8+ Gen 1",
            "ram": "8GB/12GB",
            "storage": "128GB/256GB/512GB",
            "camera": "50MP Main + 50MP Ultra Wide",
            "battery": "4700 mAh",
            "os": "Android 13 (Nothing OS 2.0)"
        }
    },
    {
        "name": "Asus ROG Phone 8 Pro",
        "slug": "asus-rog-phone-8-pro",
        "image_url": "https://media.istockphoto.com/id/1012695900/photo/asus-zenfone-5.jpg?s=612x612&w=0&k=20&c=FyuybxlUbyLKnZLKNWjFWvOY6OMylmeZ1fLJWrscqoE=",
        "specifications": {
            "display": "6.78-inch AMOLED",
            "processor": "Snapdragon 8 Gen 3",
            "ram": "24GB",
            "storage": "1TB",
            "camera": "50MP Main + 13MP Ultra Wide + 32MP Telephoto",
            "battery": "5500 mAh",
            "os": "Android 14"
        }
    }
   
]

def all_phones(request):
    return render(request,'all_phones.html',{'all':phones})

def detail(request,slug):
    for p in phones:
        if p['slug'] == slug:
            single_phone = p
            break
        else:
            single_phone = {}
    return render(request, 'phone_detail.html',{'single':single_phone})
# Create your views here.
