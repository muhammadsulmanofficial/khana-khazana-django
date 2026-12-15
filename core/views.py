from django.shortcuts import render

def home(request):
    # 1. Dishes ka data
    dishes = [
        {
            "title": "Chicken Karahi",
            "desc": "Desi ghee, fresh tamatar aur hari mirch ke sath.",
            "price": "Rs. 1200",
            "rating": "4.9 ★",
            "image": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600&q=80",
        },
        {
            "title": "Chicken Biryani",
            "desc": "Khushab ki mashhoor biryani, raita ke sath.",
            "price": "Rs. 350",
            "rating": "4.8 ★",
            "image": "https://images.unsplash.com/photo-1606491956689-2ea866880c84?w=600&q=80",
        },
        {
            "title": "Zinger Burger",
            "desc": "Crispy chicken, cheese aur special sauce.",
            "price": "Rs. 550",
            "rating": "4.7 ★",
            "image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600&q=80",
        },
    ]

    # 2. How It Works ka data
    steps = [
        {"number": "1", "title": "Dish Select Karo", "desc": "Menu se apni pasand ki dish chuno."},
        {"number": "2", "title": "Address Likho", "desc": "Apna naam aur address likho, Cash on Delivery bhi hai."},
        {"number": "3", "title": "Khana Enjoy Karo", "desc": "30 minute me garam khana aa jayega."},
    ]

    # 3. Testimonials ka data
    reviews = [
        {"text": "Khushab me is jesi Karahi kahin nahi mili. Bilkul Ammi ke hath jesa zaiqa.", "name": "Ahmed, Khushab"},
        {"text": "Delivery bohot fast hai. Maine 7 baje order kiya, 7:25 pe khana aa gaya.", "name": "Sara, Khushab"},
    ]

    context = {
        'dishes': dishes,
        'steps': steps,
        'reviews': reviews
    }

    return render(request, 'core/home.html', context)

def menu(request):
    # Menu ke 6 dishes ka data
    dishes = [
        {
            "title": "Chicken Handi",
            "desc": "Malai aur makhan me bani narm handi.",
            "price": "Rs. 1400",
            "rating": "4.9 ★",
            "image": "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=600&q=80",
        },
        {
            "title": "Mutton Karahi",
            "desc": "Desi bakre ki karahi, dum pe bani hui.",
            "price": "Rs. 2200",
            "rating": "5.0 ★",
            "image": "https://images.unsplash.com/photo-1603360946369-dc9bb6258143?w=600&q=80",
        },
        {
            "title": "Seekh Kabab",
            "desc": "Koylon pe sikhe, dhuwan wale kabab.",
            "price": "Rs. 750",
            "rating": "4.8 ★",
            "image": "https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=600&q=80",
        },
        {
            "title": "Chicken Shawarma",
            "desc": "Garlic sauce aur crispy chicken wala.",
            "price": "Rs. 400",
            "rating": "4.7 ★",
            "image": "https://images.unsplash.com/photo-1529006557810-274b9b2fc783?w=600&q=80",
        },
        {
            "title": "Beef Haleem",
            "desc": "8 ghante dum pe bana, desi haleem.",
            "price": "Rs. 600",
            "rating": "4.9 ★",
            "image": "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=600&q=80",
        },
        {
            "title": "Special Falooda",
            "desc": "Thandi kulfi, doodh aur seviyan.",
            "price": "Rs. 300",
            "rating": "4.8 ★",
            "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600&q=80",
        },
    ]

    context = {
        'dishes': dishes
    }
    return render(request, 'core/menu.html', context)

def about(request):
    # Hamare Ustaad ka data - List ke andar Dictionary
    chefs = [
        {
            "name": "Ustaad Rafiq",
            "role": "Karahi Specialist",
            "image": "https://i.pravatar.cc/150?img=12",
        },
        {
            "name": "Ammi Jaan",
            "role": "Recipe Expert",
            "image": "https://i.pravatar.cc/150?img=32",
        },
        {
            "name": "Bilal",
            "role": "Fast Food Chef",
            "image": "https://i.pravatar.cc/150?img=45",
        },
    ]

    # Stats ka data bhi yahin daal diya, taake wo bhi Data-Driven ho jaye
    stats = [
        {"value": "10+", "label": "Saal"},
        {"value": "2000+", "label": "Customers"},
        {"value": "50+", "label": "Dishes"},
    ]

    context = {
        'chefs': chefs,
        'stats': stats,
    }

    return render(request, 'core/about.html', context)

def contact(request):
    return render(request, 'core/contact.html')