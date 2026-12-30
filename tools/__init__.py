from tools.agenda import create_event
from tools.docs import search_documents
from tools.emails import list_emails, read_email, send_email
from tools.files import delete_file, list_files, read_file

ALL_TOOLS = [list_emails, read_email, send_email, list_files, read_file, delete_file,
             create_event, search_documents]
