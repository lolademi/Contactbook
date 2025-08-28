from fasthtml.common import *

def render(contact):
    return Li(
        f"{contact.name} - {contact.email} ",
        A("Delete", hx_delete=f"/{contact.id}", hx_swap="outerHTML", target_id=f'contact-{contact.id}'),
        id=f'contact-{contact.id}'
    )

app,rt,contacts,Contact = fast_app(
    'contacts.db',
    live=True,
    render=render,
    id=int,
    name=str,
    email=str,
    pk='id'
)

def create_contacts():
    if len(contacts()) == 0:
        contacts.insert(Contact(name="Lolade", email="shitturidwan@gmail.com"))
        contacts.insert(Contact(name="john", email="john@gmail.com"))

def reset_name_input():
    return Input(id="name", placeholder="Name", hx_swap_oob="true")
def reset_email_input():
    return Input(id="email", placeholder="Email", hx_swap_oob="true")
 

@rt('/')
def get():
    
    create_contacts()
    
    """Render the main page."""
    return Titled("LOLADE Contact Book", Div(
        Ul(
            Li(A("Home", href="/")),
            Li(A("About", href="/about")),
            Li(A("Contact", href="/contact"))
        ),
        H2("Welcome to Lolade's Contact Book"),
        P("This is a simple contact book application."),
        H3("Contact List:"), 
        Ul(*contacts(), id="contact_list"),
        H3("Add a new contact:"),
        Form(
            reset_name_input(),
            reset_email_input(),
            Button('Add Contact', hx_post='/', target_id='contact_list', hx_swap='beforeend')
        ),
    )
)   
    


    
@rt('/') 
def post(contact: Contact):
    """Handle form submission to add a new contact."""
    contacts.insert(contact)
    return contact, reset_name_input(), reset_email_input()

@rt('/{id}')
def delete(id: int):
    """Handle deletion of a contact."""
    contacts.delete(id)


    
serve()