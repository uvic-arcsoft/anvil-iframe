from ._anvil_designer import IFrameTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class IFrame(IFrameTemplate):
  def __init__(self, **properties):
    self.shown = False
    self._url = None
    self._height = None

    # You must call self.init_components() before doing anything else in this function
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    
  @property
  def url(self):
    return self._url

  @property
  def height(self):
    return self._height
  
  @url.setter
  def url(self, u):
    self._url = u
    if self.shown:
      self.form_show()

  @height.setter
  def height(self, h):
    self._height = h
    if self.shown:
      self.form_show()

  def form_show(self, **event_args):
    """This method is called when the HTML panel is shown on the screen"""
    self.shown = True
    if self._url is not None and self._url != "":
      self.call_js('setURL', self._url)
    if self._height is not None and self._height != "":
      self.call_js('setHeight', self._height)
