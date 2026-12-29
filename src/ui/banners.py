# ui
from .console import Colors

# core
from core import settings 


class Banners:
    # Banner original da ferramenta
    TOOL_LOGO = f"""
        {Colors.UI_TWO}██████╗ ███████╗██╗   ██╗{Colors.UI_ONE} ██████╗ ██████╗ ██████╗ ███████╗
        {Colors.UI_TWO}██╔══██╗██╔════╝██║   ██║{Colors.UI_ONE}██╔════╝██╔═══██╗██╔══██╗██╔════╝
        {Colors.UI_TWO}██║  ██║█████╗  ██║   ██║{Colors.UI_ONE}██║     ██║   ██║██████╔╝█████╗  
        {Colors.UI_TWO}██║  ██║██╔══╝  ╚██╗ ██╔╝{Colors.UI_ONE}██║     ██║   ██║██╔══██╗██╔══╝  
        {Colors.UI_TWO}██████╔╝███████╗ ╚████╔╝ {Colors.UI_ONE}╚██████╗╚██████╔╝██║  ██║███████╗
        {Colors.UI_TWO}╚═════╝ ╚══════╝  ╚═══╝  {Colors.UI_ONE} ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝"""

    # Banner personalizado
    XZY_LOGO = f"""
              {Colors.UI_ONE}██{Colors.UI_TWO}╗  {Colors.UI_ONE}██{Colors.UI_TWO}╗{Colors.UI_ONE}███████{Colors.UI_TWO}╗{Colors.UI_ONE}██{Colors.UI_TWO}╗  {Colors.UI_ONE}██{Colors.UI_TWO}╗{Colors.UI_ONE}██{Colors.UI_TWO}╗   {Colors.UI_ONE}██{Colors.UI_TWO}╗ {Colors.UI_ONE}█████{Colors.UI_TWO}╗ {Colors.UI_ONE}███{Colors.UI_TWO}╗   {Colors.UI_ONE}██{Colors.UI_TWO}╗
              {Colors.UI_TWO}╚{Colors.UI_ONE}██{Colors.UI_TWO}╗{Colors.UI_ONE}██{Colors.UI_TWO}╔╝{Colors.UI_TWO}╚══{Colors.UI_ONE}███{Colors.UI_TWO}╔╝{Colors.UI_ONE}██{Colors.UI_TWO}║  {Colors.UI_ONE}██{Colors.UI_TWO}║{Colors.UI_TWO}╚{Colors.UI_ONE}██{Colors.UI_TWO}╗ {Colors.UI_ONE}██{Colors.UI_TWO}╔╝{Colors.UI_ONE}██{Colors.UI_TWO}╔══{Colors.UI_ONE}██{Colors.UI_TWO}╗{Colors.UI_ONE}████{Colors.UI_TWO}╗  {Colors.UI_ONE}██{Colors.UI_TWO}║
               {Colors.UI_TWO}╚{Colors.UI_ONE}███{Colors.UI_TWO}╔╝   {Colors.UI_ONE}███{Colors.UI_TWO}╔╝ {Colors.UI_ONE}███████{Colors.UI_TWO}║ {Colors.UI_TWO}╚{Colors.UI_ONE}████{Colors.UI_TWO}╔╝ {Colors.UI_ONE}███████{Colors.UI_TWO}║{Colors.UI_ONE}██{Colors.UI_TWO}╔{Colors.UI_ONE}██{Colors.UI_TWO}╗ {Colors.UI_ONE}██{Colors.UI_TWO}║
               {Colors.UI_ONE}██{Colors.UI_TWO}╔{Colors.UI_ONE}██{Colors.UI_TWO}╗  {Colors.UI_ONE}███{Colors.UI_TWO}╔╝  {Colors.UI_ONE}██{Colors.UI_TWO}╔══{Colors.UI_ONE}██{Colors.UI_TWO}║  {Colors.UI_TWO}╚{Colors.UI_ONE}██{Colors.UI_TWO}╔╝  {Colors.UI_ONE}██{Colors.UI_TWO}╔══{Colors.UI_ONE}██{Colors.UI_TWO}║{Colors.UI_ONE}██{Colors.UI_TWO}║{Colors.UI_TWO}╚{Colors.UI_ONE}██{Colors.UI_TWO}╗{Colors.UI_ONE}██{Colors.UI_TWO}║
              {Colors.UI_ONE}██{Colors.UI_TWO}╔╝ {Colors.UI_ONE}██{Colors.UI_TWO}╗{Colors.UI_ONE}███████{Colors.UI_TWO}╗{Colors.UI_ONE}██{Colors.UI_TWO}║  {Colors.UI_ONE}██{Colors.UI_TWO}║   {Colors.UI_ONE}██{Colors.UI_TWO}║   {Colors.UI_ONE}██{Colors.UI_TWO}║  {Colors.UI_ONE}██{Colors.UI_TWO}║{Colors.UI_ONE}██{Colors.UI_TWO}║ {Colors.UI_TWO}╚{Colors.UI_ONE}████{Colors.UI_TWO}║
              {Colors.UI_TWO}╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═══╝"""

    # Texto de creditos
    CREDITS = f"{Colors.TEXT_ONE}Developed by {Colors.TEXT_TWO}{settings.AUTHOR} {Colors.TEXT_ONE}- version: {Colors.TEXT_TWO}{settings.VERSION}"
