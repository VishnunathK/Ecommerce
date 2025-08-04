from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from myapp.models import Myprojectdb,Categories,Product,Cartdata,ContactMessage,Order
# Create your views here.
def home(req):
    return render (req,"home.html")
def signin(req):
    return render (req,"signin.html")
def userdata(req):
    if req.method=="POST":
        un=req.POST.get('uname')
        eml=req.POST.get('email')
        psd=req.POST.get('pwd')
        cnpwd=req.POST.get('cpwd')
        obj=Myprojectdb(username=un,email=eml,password=psd,confirmpassword=cnpwd)
        obj.save()
        messages.success(req,"signup successfully")
        return redirect(signin)
def login(req):
    if req.method=="POST":
        un=req.POST.get('uname')
        pswd=req.POST.get('pwd')
        if Myprojectdb.objects.filter(username=un,password=pswd).exists():
            req.session['Uname']=un
            req.session['Pwd']=pswd
            messages.success(req,"login successfully")
            return redirect(index)
        else:
            messages.error(req,"incorrect password or username")
            return redirect(signin)
    return redirect(signin)
def logout(req):
    del req.session['Uname']
    del req.session['Pwd']
    return redirect(signin)
def index(req):
    data=Categories.objects.all()
    product=Product.objects.all()
    return render (req,"index.html",{"data":data,"product":product})
def contact(req):
    return render (req,"contact.html")
def contactdata(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        obj=ContactMessage(name=name,email=email,subject=subject,message=message)
        obj.save()
        return redirect(contact)
def checkout(request):
    data = Cartdata.objects.filter(username=request.session['Uname'])
    subtotal = sum(item.totalprice for item in data)
    shipping = 50  # Flat shipping or 0 if you want free shipping
    total = subtotal + shipping
    categories = Categories.objects.all()
    return render(request, "checkout.html", {
        "subtotal": subtotal,
        "shipping": shipping,
        "total": total,
        "categories": categories
    })
def cart(req):
    data=Cartdata.objects.filter(username=req.session['Uname'])
    subtotal = sum(item.totalprice for item in data)
    categories = Categories.objects.all()
    return render (req,"cart.html",{"data":data,"subtotal":subtotal,"categories":categories})
def detail(req):
    return render (req,"detail.html")
def categories(req, catname):
    data=Categories.objects.all()
    pro = Product.objects.filter(category__c_name=catname)
    return render(req, "categories.html", {"pro": pro,"data":data})
def detail(request, product_id):
    data=Categories.objects.all()
    product = Product.objects.get(id=product_id)
    return render(request, "detail.html", {"data":data,"product": product})
def add_to_cart(request):
    if request.method == "POST":
        Uname = request.session.get("Uname")  # ✅ fetch from session
        p_name = request.POST.get("product_name")
        b_name = request.POST.get("brand_name")
        dscrptn = request.POST.get("description")
        price = request.POST.get("price")
        qty = request.POST.get("quantity")
        tprice = request.POST.get("totalprice")

        obj = Cartdata(
            product_name=p_name,
            brand_name=b_name,
            description=dscrptn,
            price=price,
            quantity=qty,
            totalprice=tprice,
            username=Uname  # ✅ now correctly stores username
        )
        obj.save()
        messages.success(request, "Added To Cart")
        return redirect(cart)
def remove_cart_item(request, i_id):
    item = get_object_or_404(Cartdata, id=i_id)
    item.delete()
    return redirect('cart')
def place_order(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        address = request.POST.get("address1")
        city = request.POST.get("city")
        state = request.POST.get("state")
        total = request.POST.get("total_amount")

        order = Order(
            name=name,
            email=email,
            mobile=mobile,
            address=address,
            city=city,
            state=state,
            total_amount=total
        )
        order.save()
        messages.success(request, "Your order has been placed!")
        return redirect("index")