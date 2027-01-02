---
title: "Curses::Widgets(3)"
name: "curses-widgets"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets/"
description: "Curses::Widgets – Base widget class for use with the Curses::Application framework"
---

<p>Curses::Widgets – Base widget class for use with the Curses::Application framework</p> <h2>MODULE VERSION</h2>
<p>$Id: Widgets.pm,v 1.997 2002/11/14 01:30:19 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets;
  $rv = test_colour();
  test_color();
  $colpr = select_colour($fore, $back);
  $colpr = select_color($fore, $back);
  $key = scankey($mwh);
  @lines = textwrap($text, 40);
  # The following are provided for use with descendent
  # classes, and while they are not expected to be 
  # overridden, they can be.
  $obj = Curses::Widgets-&gt;new({KEY =&gt; 'value'});
  $obj-&gt;_copy($href1, $href2);
  $obj-&gt;reset;
  $obj-&gt;input($string);
  $value = $obj-&gt;getField('VALUE');
  $obj-&gt;setField(
    'FIELD1'  =&gt; 1,
    'FIELD2'  =&gt; 'value'
    );
  $obj-&gt;execute($mwh);
  $obj-&gt;draw($mwh, 1);
  @geom = $obj-&gt;_geometry;
  @geom = $obj-&gt;_cgeometry;
  $dwh = $obj-&gt;_canvas($mwh, @geom);
  $obj-&gt;_save($mwh);
  $obj-&gt;_restore($mwh);
  $obj-&gt;_border($mwh);
  $obj-&gt;_caption
  # The following are provided for use with descendent
  # classes, and are expected to be overridden.
  $obj-&gt;_conf(%conf);
  $obj-&gt;input_key($ch);
  $obj-&gt;_content($mwh);
  $obj-&gt;_cursor</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>This module serves two purposes: to provide a framework for creating custom widget classes, and importing a few useful functions for global use.</p>
<p>Widget specific methods are documented in each Widget's pod, of which the following widgets are currently available:</p>
<dl> 
<dt>Button Set (Curses::Widgets::ButtonSet)</dt> 
 
<dt>Calendar (Curses::Widgets::Calendar)</dt> 
 
<dt>Combo-Box (Curses::Widgets::ComboBox)</dt> 
 
<dt>Label (Curses::Widgets::Label)</dt> 
 
<dt>List Box (Curses::Widgets::ListBox)</dt> 
 
<dt>Multicolumn List Box (Curses::Widgets::ListBox::MultiColumn)</dt> 
 
<dt>Menu (Curses::Widgets::Menu)</dt> 
 
<dt>Progress Bar (Curses::Widgets::ProgressBar)</dt> 
 
<dt>Text Field (Curses::Widgets::TextField)</dt> 
 
<dt>Text Memo (Curses::Widgets::TextMemo)</dt> 

</dl>
<p>The following tutorials are available:</p>
<dl> 
<dt>Widget Usage -- General Usage &amp; Tips (Curses::Widgets::Tutorial)</dt> 
 
<dt>Widget Creation (Curses::Widgets::Tutorial::Creation)</dt> 
 
<dt>Widget Creation -- ComboBox Example (Curses::Widgets::Tutorial::ComboBox)</dt> 

</dl>
<p>For even higher (and simpler) level control over collections of widgets on &quot;forms&quot;, please see <b>Curses::Forms</b>, which uses this module as well.</p> <h2>EXPORTED FUNCTIONS</h2> <h3>test_colour/test_color</h3>
<pre>  $rv = test_colour();
  test_color();
</pre>
<p>This function tests the console for colour capability, and if found, it will set <b></b><b>$Curses::Widgets::DEFAULTFG</b><b></b> and <b></b><b>$Curses::Widgets::DEFAULTBG</b><b></b> to the default foreground and background colour, respectively.</p>
<p>It also calls the Curses <b>start_color</b> for you. Unless you need to know the default foreground/background colours ahead of time, you won't need to call this, <b>select_colour</b> will do it for you the first time it's called, if necessary.</p>
<p>This function returns a true or false, designating colour support.</p> <h3>select_colour/select_color</h3>
<pre>  $colpr = select_colour($fore, $back);
  $colpr = select_color($fore, $back);
</pre>
<p>This function returns the number of the specified colour pair. In doing so, it saves quite a few steps.</p>
<p>After the initial colour test, this function will safely (and quietly) return on all subsequent calls if no colour support is found. It returns '0', which is hardwired to your terminal default. If colour support is present, it allocates the colour pair using (n)curses <b>init_pair</b> for you, if it hasn't been done already.</p>
<p>Most terminals have a limited number of colour pairs that can be defined. Because of this 0 (the terminal default colour pair) will be returned in lieu of attempting to allocate more colour pairs than the terminal supports. If you need a specific set of colours to be available, you might want allocate each pair ahead of time using this function to prevent less important pairs from running you out of pairs.</p>
<p>As a final note, yes, both the British and American spellings of 'colo(u)r' are supported.</p>
<p>Known colours:</p>

<pre>  black           cyan
  green           magenta
  red             white
  yellow          blue
</pre>
<p>The colours are not case sensitive.</p> <h3>scankey</h3>
<pre>  $key = scankey($mwh);
</pre>
<p>The scankey function returns the key pressed, when it does. All it does is loop over a (n)curses <b>getch</b> call until something other than -1 is returned. Whether or not the <b>getch</b> call is (half)-blocking or cooked output is determined by how the (n)curses environment was initialised by your application. This is provided only to provide the most basic input functionality to your application, should you decide not to implement your own.</p>
<p>The only argument is a handle to a curses/window object.</p> <h3>textwrap</h3>
<pre>  @lines = textwrap($text, 40);
</pre>
<p>The textwrap function takes a string and splits according to the passed column limit, splitting preferrably along whitespace. Newlines are preserved.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $obj = Curses::Widgets-&gt;new({KEY =&gt; 'value'});
</pre>
<p>The new class method provides a basic constructor for all descendent widget classes. Internally, it assumes any configuration information to be passed in a hash ref as the sole argument. It dereferences that ref and passes it to the internal method <b>_conf</b>, which is expected to do any input validation/initialisation required by your widget. That method should return a 1 or 0, which will determine if <b>new</b> returns a handle to the new object.</p>
<p>If <b>_conf</b> returns a 1, the <b>_copy</b> is called to back up the initial state information.</p>
<p>If descendent widgets use the methods provided in the class (instead of overriding them) then the following keys should always be recognised:</p>

<pre>  Key             Description
  ====================================================
  FOREGROUND      Foreground colour
  BACKGROUND      Background colour
  BORDERCOL       Border (foreground) colour
  CAPTIONCOL      Caption (foreground) colour
  BORDER          Whether or not to display a border
  CAPTION         The string to use as the caption
</pre>
<p>The colours will default to the terminal foreground/background defaults. Other arguments may have defaults defined by the descendent classes.</p> <h3>_conf</h3>
<pre>  $obj-&gt;_conf(%conf);
</pre>
<p>This method should be overridden in your descendant class. As mentioned above, it should do any initialisation and validation required, based on the passed configuration hash. It should return a 1 or 0, depending on whether any critical errors were encountered during instantiation.</p>
<p><b>Note:</b> your <b>_conf</b> method should call, as a last act, <b>SUPER::_conf</b>. This is important to do, since this method takes care of some colour initialisation steps for you automatically. The following keys are known by this module, and are used by certain rendering and initiation methods:</p>

<pre>  Field              Default      Description
  ============================================================
  FOREGROUND   (terminal default) Default foreground colour
  BACKGROUND   (terminal default) Default background colour
  BORDERCOL       (FOREGROUND)    Default border colour
  CAPTIONCOL      (FOREGROUND)    Default caption colour
</pre>
<p>As a final note, here are some rules regarding the structure of your configuration hash. You *must* save your state information in this hash. Another subroutine will copy that information after object instantiation in order to support the reset method. Also note that everything stored in this should *not* be more than one additional level deep (in other words, values can be hash or array refs, but none of the values in *that* structure should be refs), otherwise those refs will be copied over, instead of the data inside the structure. This essentially destroys your backup.</p>
<p>If you have special requirements, override the _copy method as well.</p> <h3>_copy</h3>
<pre>  $obj-&gt;_copy($href1, $href2);
</pre>
<p>This method copies the contents of $href1 to $href2. This will only copy two levels of data, so any reference values deeper than that will be passed by reference, not as a copy of reference's (dereferenced) value.</p> <h3>reset</h3>
<pre>  $obj-&gt;reset;
</pre>
<p>The reset method resets the object back to the original state by copying the original configuration information into the working hash.</p> <h3>input_key</h3>
<pre>  $obj-&gt;input_key($ch);
</pre>
<p>The input_key method should be overridden in all descendent classes. This method should accept character input and update it's internal state information appropriately. This method will be used in both interactive and non-interactive modes to send keystrokes to the widget.</p> <h3>input</h3>
<pre>  $obj-&gt;input($string);
</pre>
<p>The input method provides a non-interactive method for sending input to the widget. This is essentially just a wrapper for the <b>input_key</b> method, but will accept any number of string arguments at once. It splits all of the input into separate characters for feeding to the <b>input_key</b> method.</p> <h3>execute</h3>
<pre>  $obj-&gt;execute($mwh);
</pre>
<p>This method puts the widget into interactive mode, which consists of calling the <b>draw</b> method, scanning for keyboard input, feeding it to the <b>input_key</b> method, and redrawing.</p>
<p>execute uses the widget's configuration information to allow easy modification of its behavoiur. First, it checks for the existance of a INPUTFUNC key. Setting its value to a subroutine reference allows you to substitute any custom keyboard scanning/polling routine in leiu of the default <b>scankey</b> provided by this module.</p>
<p>Second, it checks the return value of the input function against the regular expression stored in FOCUSSWITCH, if any. Any matches against that expression will tell this method to exit, returning the key that matches it. This effectively causes the widget to 'lose focus'.</p>
<p>The only argument is a handle to a valid curses window object.</p>
<p><b>NOTE</b>: If \t is in your regex, KEY_STAB will also be a trigger for a focus switch.</p> <h3>getField</h3>
<pre>  $value = $obj-&gt;getField('VALUE');
</pre>
<p>The getField method retrieves the value(s) for every field requested that exists in the configuration hash.</p> <h3>setField</h3>
<pre>  $obj-&gt;setField(
    'FIELD1'  =&gt; 1,
    'FIELD2'  =&gt; 'value'
    );
</pre>
<p>The setField method sets the value for every key/value pair passed.</p> <h3>draw</h3>
<pre>  $obj-&gt;draw($mwh, 1);
</pre>
<p>The draw method can be overridden in each descendant class. It is reponsible for the rendering of the widget, and only that. The first argument is mandatory, being a valid window handle with which to create the widget's derived window. The second is optional, but if set to true, will tell the widget to draw itself in an 'active' state. For instance, the TextField widget will also render a cursor, while a ButtonSet widget will render the selected button in standout mode.</p>
<p>The rendering sequence defined in this class is as follows:</p>

<pre>  # Get the canvas geometry and create a window handle to it
  $dwh = $self-&gt;_canvas($mwh, $self-&gt;_geometry);
  return 0 unless $dwh;
  $self-&gt;_init($dwh);
  $self-&gt;_border($dwh);
  $self-&gt;_caption($dwh);
  # Get the content area geometry and create a window handle to it
  $cwh = $self-&gt;_canvas($dwh, $self-&gt;_cgeometry);
  unless (defined $cwh) {
    $dwh-&gt;delwin;
    return 0;
  }
  $self-&gt;_content($cwh);
  $self-&gt;_cursor($cwh) if $active;
</pre> <h3>_geometry</h3>
<pre>  @geom = $obj-&gt;_geometry;
</pre>
<p>This method returns the size of the canvas, with dimensions adjusted to account for a border (based on the value of <b>BORDER</b> in the configuration hash).</p> <h3>_cgeometry</h3>
<pre>  @geom = $obj-&gt;_cgeometry;
</pre>
<p>This method returns the size of the content area. The Y and X coordinates are adjusted appropriately for rendering in a widget canvas. (0, 0) is returned for widgets with no border, and (1, 1) is returned for widgets with a border (based on the value of <b>BORDER</b> in the configuration hash).</p> <h3>_canvas</h3>
<pre>  $dwh = $obj-&gt;_canvas($mwh, @geom);
</pre>
<p>This method returns a window handle to a derived window in the passed window, using the specified geometry. This will return undef and produce a warning if the call fails for any reason.</p> <h3>_init</h3>
<pre>  $obj-&gt;_init($mwh);
</pre>
<p>This method erases the window and sets the foreground/background colours as found in the configuration hash.</p> <h3>_save</h3>
<pre>  $obj-&gt;_save($mwh);
</pre>
<p>This method saves the current attributes and colour pair in the passed window. This method would typically be called by the draw routine after _init is called on the derived window (though the current _init method calls this for you).</p> <h3>_restore</h3>
<pre>  $obj-&gt;_restore($mwh);
</pre>
<p>This method restores the last saved attributes and colour pair used in the window. This should be called at the end of any rendering phase that may alter the default colour and attribute settings.</p> <h3>_border</h3>
<pre>  $obj-&gt;_border($mwh);
</pre>
<p>This method draws the border around the passed window if <b>BORDER</b> is true within the configuration hash.</p> <h3>_caption</h3>
<pre>  $obj-&gt;_caption
</pre>
<p>This method draws a caption on the first line of the passed window if <b>CAPTION</b> is defined within the configuration hash.</p> <h3>_content</h3>
<pre>  $obj-&gt;_content($mwh);
</pre>
<p>This method should be overridden in all descendent classes, and should render any content in the passed window. The <b>draw</b> method, as defined in this class, will pass a window the exact size of the content area, so no adjustments will need to be made to accommodate a border.</p> <h3>_cursor</h3>
<pre>  $obj-&gt;_cursor
</pre>
<p>This method should be overridden in all descendent classes that display a cursor in the content area. The <b>draw</b> method, as defined in this class, calls this method after the content is rendered, and passes it a window handle the exact size of the content area.</p> <h2>HISTORY</h2>
<dl> 
<dt>2001/07/05 -- First implementation of the base class.</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
