---
title: "Curses::UI::Widget(3)"
name: "curses-ui-widget"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-widget/"
description: "Curses::UI::Widget – The base class for all widgets"
---

<p>Curses::UI::Widget – The base class for all widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget - base class
</pre> <h2>SYNOPSIS</h2>
<p>This class is not used directly by somebody who is building an application using Curses::UI. It's a base class that is expanded by the Curses::UI widgets. See WIDGET STRUCTURE below for a basic widget framework.</p><pre><code>    use Curses::UI::Widget;
    my $widget = new Curses::UI::Widget(
        -width  =&gt; 15,
        -height =&gt; 5,
        -border =&gt; 1,
    );</code></pre><h2>STANDARD OPTIONS</h2>
<p>The standard options for (most) widgets are the options that are enabled by this class. So this class doesn't really have standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2> <h3>GENERAL:</h3>
<ul> <li><b>-parent</b> &lt; OBJECTREF &gt; <p>This option specifies parent of the object. This parent is the object (Curses::UI, Window, Widget(descendant), etc.) in which the widget is drawn.</p> </li> <li><b>-intellidraw</b> &lt; BOOLEAN &gt; <p>If BOOLEAN has a true value (which is the default), the <b>intellidraw</b> method (see below) will be suported. This option is mainly used in widget building.</p> </li> <li><b>-userdata</b> &lt; SCALAR &gt; <p>This option specifies a user data that can be retrieved with the <b>userdata</b>() method. It is useful to store application's internal data that otherwise would not be accessible in callbacks.</p> </li> <li><b>-border</b> &lt; BOOLEAN &gt; <p>Each widget can be drawn with or without a border. To enable the border use a true value and to disable it use a false value for BOOLEAN. The default is not to use a border.</p> </li> <li><b>-sbborder</b> &lt; BOOLEAN &gt; <p>If no border is used, a square bracket border may be used. This is a border which is constructed from '[' and ']' characters. This type of border is especially useful for single line widgets (like text entries and popup boxes). A square bracket border can only be enabled if -border is false. The default is not to use a square bracket border.</p> </li>
</ul> <h3>POSITIONING:</h3>
<pre> +---------------------------------------------------+
 | parent                     ^                      |
 |                            |                      |
 |                            y                      |
 |                            |                      |
 |                            v                      |
 |                            ^                      |
 |                            |                      |
 |                          padtop                   |
 |                            |                      |
 |                            v                      |
 |                    +- TITLE -------+              |
 |                    | widget   ^    |              |
 |                    |          |    |              |
 |                    |          |    |              |
 |&lt;--x--&gt;&lt;--padleft--&gt;|&lt;----width----&gt;|&lt;--padright--&gt;|
 |                    |          |    |              |
 |                    |          |    |              |
 |                    |        height |              |
 |                    |          v    |              |
 |                    +---------------+              |
 |                               ^                   |
 |                               |                   |
 |                           padbottom               |
 |                               |                   |
 |                               v                   |
 +---------------------------------------------------+
</pre>
<ul> <li><b>-x</b> &lt; VALUE &gt; <p>The x-position of the widget, relative to the parent. The default is 0.</p> </li> <li><b>-y</b> &lt; VALUE &gt; <p>The y-position of the widget, relative to the parent. The default is 0.</p> </li> <li><b>-width</b> &lt; VALUE &gt; <p>The width of the widget. If the width is undefined or -1, the maximum available width will be used. By default the widget will use the maximum available width.</p> </li> <li><b>-height</b> &lt; VALUE &gt; <p>The height of the widget. If the height is undefined or -1, the maximum available height will be used. By default the widget will use the maximum available height.</p> </li>
</ul> <h3>PADDING:</h3>
<ul> <li><b>-pad</b> &lt; VALUE &gt;</li> <li><b>-padtop</b> &lt; VALUE &gt;</li> <li><b>-padbottom</b> &lt; VALUE &gt;</li> <li><b>-padleft</b> &lt; VALUE &gt;</li> <li><b>-padright</b> &lt; VALUE &gt; <p>With -pad you can specify the default padding outside the widget (the default value for -pad is 0). Using one of the -pad... options that have a direction in them, you can override the default padding.</p> </li> <li><b>-ipad</b> &lt; VALUE &gt;</li> <li><b>-ipadtop</b> &lt; VALUE &gt;</li> <li><b>-ipadbottom</b> &lt; VALUE &gt;</li> <li><b>-ipadleft</b> &lt; VALUE &gt;</li> <li><b>-ipadright</b> &lt; VALUE &gt; <p>These are almost the same as the -pad... options, except these options specify the padding _inside_ the widget. Normally the available effective drawing area for a widget will be the complete area if no border is used or else the area within the border.</p> </li>
</ul> <h3>TITLE:</h3>
<p>Remark:</p>
<p>A title is drawn in the border of a widget. So a title will only be available if -border is true.</p>
<ul> <li><b>-title</b> &lt; TEXT &gt; <p>Set the title of the widget to TEXT. If the text is longer then the available width, it will be clipped.</p> </li> <li><b>-titlereverse</b> &lt; BOOLEAN &gt; <p>The title can be drawn in normal or in reverse type. If -titlereverse is true, the text will be drawn in reverse type. The default is to use reverse type.</p> </li> <li><b>-titlefullwidth</b> &lt; BOOLEAN &gt; <p>If -titlereverse is true, the title can be stretched to fill the complete width of the widget by giving -titlefullwidth a true value. By default this option is disabled.</p> </li>
</ul> <h3>SCROLLBARS:</h3>
<p>Remark:</p>
<p>Since the user of a Curses::UI program has no real control over the so called &quot;scrollbars&quot;, they aren't really scrollbars. A better name would be something like &quot;document location indicators&quot;. But since they look so much like scrollbars I decided I could get away with this naming convention.</p>
<ul> <li><b>-vscrollbar</b> &lt; VALUE &gt; <p>VALUE can be 'left', 'right', another true value or false.</p> <p>If -vscrollbar has a true value, a vertical scrollbar will be drawn by the widget. If this true value happens to be &quot;left&quot;, the scrollbar will be drawn on the left side of the widget. In all other cases it will be drawn on the right side. The default is not to draw a vertical scrollbar.</p> <p>For widget programmers: To control the scrollbar, the widget data -vscrolllen (the total length of the content of the widget) and -vscrollpos (the current position in the document) should be set. If Curses::UI::Widget::draw is called, the scrollbar will be drawn.</p> </li> <li><b>-hscrollbar</b> &lt; VALUE &gt; <p>VALUE can be 'top', 'bottom', another true value or false.</p> <p>If -hscrollbar has a true value, a horizontal scrollbar will be drawn by the widget. If this true value happens to be &quot;top&quot;, the scrollbar will be drawn at the top of the widget. In all other cases it will be drawn at the bottom. The default is not to draw a horizontal scrollbar.</p> <p>For widget programmers: To control the scrollbar, the widget data -hscrolllen (the maximum width of the content of the widget) and -hscrollpos (the current horizontal position in the document) should be set. If Curses::UI::Widget::draw is called, the scrollbar will be drawn.</p> </li>
</ul> <h3>EVENTS</h3>
<ul> <li><b>-onfocus</b> &lt; CODEREF &gt; <p>This sets the onFocus event handler for the widget. If the widget gets the focus, the code in CODEREF will be executed. It will get the widget reference as its argument.</p> </li> <li><b>-onblur</b> &lt; CODEREF &gt; <p>This sets the onBlur event handler for the widget. If the widget loses the focus, the code in CODEREF will be executed. It will get the widget reference as its argument.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS ) <p>Create a new Curses::UI::Widget instance using the options in HASH.</p> </li> <li><b>layout</b> ( ) <p>Layout the widget. Compute the size the widget needs and see if it fits. Create the curses windows that are needed for the widget (the border and the effective drawing area).</p> </li> <li><b>draw</b> ( BOOLEAN ) <p>Draw the Curses::UI::Widget. If BOOLEAN is true, the screen will not update after drawing. By default this argument is false, so the screen will update after drawing the widget.</p> </li> <li><b>intellidraw</b> ( ) <p>If the widget is visible (it is not hidden and it is in the window that is currently on top) and if intellidraw is not disabled for it (<b>-intellidraw</b> has a true value) it is drawn and the curses routine <b>doupdate()</b> will be called to update the screen.</p> <p>This is useful if you change something in a widget and want it to update its state. If you simply call <b>draw()</b> and <b>doupdate()</b> yourself, then the widget will also be drawn if it is on a window that is currently not on top. This would result in the widget being drawn right through the contents of the window that is currently on top.</p> </li> <li><b>focus</b> ( ) <p>Give focus to the widget. In Curses::UI::Widget, this method immediately returns, so the widget will not get focused. A derived class that needs focus, must override this method.</p> </li> <li><b>focusable</b> ( [BOOLEAN] ) <p>If BOOLEAN is set to a true value the widget will be focusable, false will make it unfocusable. If not argument is given, it will return the current state.</p> </li> <li><b>lose_focus</b> ( ) <p>This method makes the current widget lose it's focus. It returns the current widget.</p> </li> <li><b>modalfocus</b> ( ) <p>Gives the widget a modal focus, i.e. no other widget can be active till this widget is removed.</p> </li> <li><b>title</b> ( TEXT ) <p>Change the title that is shown in the border of the widget to TEXT.</p> </li> <li><b>width</b> ( )</li> <li><b>height</b> ( ) <p>These methods return the total width and height of the widget. This is the space that the widget itself uses plus the space that is used by the outside padding.</p> </li> <li><b>borderwidth</b> ( )</li> <li><b>borderheight</b> ( ) <p>These methods return the width and the height of the border of the widget.</p> </li> <li><b>canvaswidth</b> ( )</li> <li><b>canvasheight</b> ( ) <p>These methods return the with and the height of the effective drawing area of the widget. This is the area where the <b>draw()</b> method of a widget may draw the contents of the widget (BTW: the curses window that is associated to this drawing area is $this-&gt;{-canvasscr}).</p> </li> <li><b>width_by_windowscrwidth</b> ( NEEDWIDTH, OPTIONS )</li> <li><b>height_by_windowscrheight</b> ( NEEDHEIGHT, OPTIONS ) <p>These methods are exported by this module. These can be used in child classes to easily compute the total width/height the widget needs in relation to the needed width/height of the effective drawing area ($this-&gt;{-canvasscr}). The OPTIONS contains the options that will be used to create the widget. So if we want a widget that has a drawing area height of 1 and that has a border, the -height option can be computed using something like:</p>  <pre>  my $height = height_by_windowscrheight(1, -border =&gt; 1);
    </pre> </li> <li><b>generic_focus</b> ( BLOCKTIME, CTRLKEYS, CURSOR, PRECALLBACK ) <p>For most widgets the <b>generic_focus</b> method will be enough to handle focusing. This method will do the following:</p> <p>It starts a loop for reading keyboard input from the user. At the start of this loop the PRECALLBACK is called. This callback can for example be used for layouting the widget. Then, the widget is drawn.</p> <p>Now a key is read or if the DO_KEY:&lt;key&gt; construction was used, the &lt;key&gt; will be used as if it was read from the keyboard (you can find more on this construction below). If the DO_KEY:&lt;key&gt; construction was not used, a key is read using the <b>get_key</b> method which is in Curses::UI::Common. The arguments BLOCKTIME, CTRLKEYS and CURSOR are passed to <b>get_key</b>.</p> <p>Now the key is checked. If the value of the key is -1, <b>get_key</b> did not read a key at all. In that case, the program will go back to the start of the loop.</p> <p>As soon as a key is read, this key will be handed to the <b>process_bindings</b> method (see below). The returnvalue of this method (called RETURN from now on) will be used to determine what to do next. We have the following cases:</p> <p>* <b>RETURN matches DO_KEY:&lt;key</b>&gt;</p> <p>The &lt;key&gt; is extracted from RETURN. The loop is restarted and &lt;key&gt; will be used as if it was entered using the keyboard.</p> <p>* <b>RETURN is a CODE reference</b></p> <p>RETURN will be returned to the caller of <b>generic_focus</b>. This will have the widget lose its focus. The caller then can execute the code.</p> <p>* <b>RETURN is a SCALAR value</b></p> <p>RETURN will be returned to the caller of <b>generic_focus</b>. This will have the widget lose its focus.</p> <p>* <b>anything else</b></p> <p>The widget will keep its focus. The loop will be restarted all over again. So, if you are writing a binding routine for a widget, you can have the focus to stay at the widget by returning the widget instance itself. Example:</p>  <pre>    sub myroutine() {
        my $this = shift;
        .... do your thing ....
        return $this;
    }
    </pre> </li> <li><b>process_bindings</b> ( KEY ) <p>KEY -&gt; maps via binding to -&gt; ROUTINE -&gt; maps to -&gt; VALUE</p> <p>This method will try to find out if there is a binding defined for the KEY. If no binding is found, the method will return the widget object itself. If a binding is found, the method will check if there is an corresponding ROUTINE. If the ROUTINE can be found it will check if it's VALUE is a code reference. If it is, the code will be executed and the returnvalue of this code will be returned. Else the VALUE will directly be returned.</p> </li> <li><b>clear_binding</b> ( ROUTINE ) <p>Clear all keybindings for routine ROUTINE.</p> </li> <li><b>set_routine</b> ( ROUTINE, VALUE ) <p>Set the routine ROUTINE to the VALUE. The VALUE may either be a scalar value or a code reference. If <b>process_bindings</b> (see above) sees a scalar value, it will return this value. If it sees a coderef, it will execute the code and return the returnvalue of this code.</p> </li> <li><b>set_binding</b> ( ROUTINE, KEYLIST ) <p>Bind the keys in the list KEYLIST to the ROUTINE. If you use an empty string for a key, then this routine will become the default routine (in case no other keybinding could be found). This is for example used in the TextEditor widget.</p> </li> <li><b>set_event</b> ( EVENT, [CODEREF] ) <p>This routine will set the callback for event EVENT to CODEREF. If CODEREF is omitted or undefined, the event will be cleared.</p> </li> <li><b>clear_event</b> ( EVENT ) <p>This will clear the callback for event EVENT.</p> </li> <li><b>run_event</b> ( EVENT ) <p>This routine will check if a callback for the event EVENT is set and if is a code reference. If this is the case, it will run the code and return its return value.</p> </li> <li><b>onFocus</b> ( CODEREF ) <p>This method can be used to set the <b>-onfocus</b> event handler (see above) after initialization of the widget.</p> </li> <li><b>onBlur</b> ( CODEREF ) <p>This method can be used to set the <b>-onblur</b> event handler (see above) after initialization of the widget.</p> </li> <li><b>parentwindow</b> ( ) <p>Returns this parent window for the widget or undef if no parent window can be found (this should not happen).</p> </li> <li><b>in_topwindow</b> ( ) <p>Returns true if the widget is in the window that is currently on top.</p> </li> <li><b>userdata</b> ( [ SCALAR ] ) <p>This method will return the user internal data stored in this widget. If a SCALAR parameter is specified it will also set the current user data to it.</p> </li> <li><b>beep_on</b> ( ) <p>This sets the data member $this-&gt;{<b>-nobeep</b>} of the class instance to a false value.</p> </li> <li><b>beep_off</b> ( ) <p>This sets the data member $this-&gt;{<b>-nobeep</b>} of the class instance to a true value.</p> </li> <li><b>dobeep</b> ( ) <p>This will call the curses <b>beep()</b> routine, but only if <b>-nobeep</b> is false.</p> </li>
</ul> <h2>WIDGET STRUCTURE</h2>
<p>Here's a basic framework for creating a new widget. You do not have to follow this framework. As long as your widget has the methods <b>new()</b>, <b>layout()</b>, <b>draw()</b> and <b>focus()</b>, it can be used in Curses::UI.</p>

<pre>    package Curses::UI::YourWidget
    use Curses;
    use Curses::UI::Widget;  
    use Curses::UI::Common; # some common widget routines
    use vars qw($VERSION @ISA);
    $VERSION = '0.01';
    @ISA = qw(Curses::UI::Widget Curses::UI::Common);
    # For a widget that can get focus, you should define
    # the routines that are used to control the widget.
    # Each routine has a name. This name is used in 
    # the definition of the bindings. 
    # The value can be a string or a subroutine reference. 
    # A string will make the widget return from focus.
    #
    my %routines = (
        'return'    =&gt; 'LOSE_FOCUS',
        'key-a'     =&gt; \&amp;key_a,
        'key-other' =&gt; \&amp;other_key
    );
    # Using the bindings, the routines can be binded to key-
    # presses. If the keypress is an empty string, this means
    # that this is the default binding. If the key is not 
    # handled by any other binding, it's handled by this
    # default binding.
    #
    my %bindings = (
        KEY_DOWN()  =&gt; 'return',   # down arrow will make the 
                                   # widget lose it's focus
        'a'         =&gt; 'key-a',    # a-key will trigger key_a()
        ''          =&gt; 'key-other' # any other key will trigger other_key()
    );
    # The creation of the widget. When doing it this way,
    # it's easy to make optional and forced arguments 
    # possible. A forced argument could for example be 
    # -border =&gt; 1, which would mean that the widget
    # always has a border, which can't be disabled by the
    # programmer. The arguments can of course be used 
    # for storing the current state of the widget.
    #
    sub new () {
        my $class = shift;
        my %args = (
            -optional_argument_1 =&gt; &quot;default value 1&quot;,
            -optional_argument_2 =&gt; &quot;default value 2&quot;,
            ....etc....
            @_,
            -forced_argument_1   =&gt; &quot;forced value 1&quot;, 
            -forced_argument_2   =&gt; &quot;forced value 2&quot;, 
            ....etc....
            -bindings            =&gt; {%bindings},
            -routines            =&gt; {%routines},
        );
        # Create the widget and do the layout of it.
        my $this = $class-&gt;SUPER::new( %args );
    $this-&gt;layout;
    return $this;
    }
    # Each widget should have a layout() routine. Here,
    # the widget itself and it's contents can be layouted.
    # In case of a very simple widget, this will only mean
    # that the Widget has to be layouted (in which case the
    # routine could be left out, since it's in the base
    # class already). In other cases you will have to add
    # your own layout code. This routine is very important,
    # since it will enable the resizeability of the widget!
    #
    sub layout () {
        my $this = shift;
        $this-&gt;SUPER::layout;
    return $this if $Curses::UI::screen_too_small;
        ....your own layout stuff....
        # If you decide that the widget does not fit on the
        # screen, then set $Curses::UI::screen_too_small
        # to a true value and return.    
        if ( ....the widget does not fit.... ) {
            $Curses::UI::screen_too_small++;
            return $this;
        }
        return $this;
    }
    # The widget is drawn by the draw() routine. The
    # $no_update part is used to disable screen flickering
    # if a lot of widgets have to be drawn at once (for
    # example on resizing or redrawing). The curses window
    # which you can use for drawing the widget's contents
    # is $this-&gt;{-canvasscr}.
    #
    sub draw(;$) {
        my $this = shift;
        my $no_doupdate = shift || 0;
        return $this if $this-&gt;hidden;
        $this-&gt;SUPER::draw(1);
        ....your own draw stuff....
        $this-&gt;{-canvasscr}-&gt;addstring(0, 0, &quot;Fixed string&quot;);
        ....your own draw stuff....
        $this-&gt;{-canvasscr}-&gt;noutrefresh;
        doupdate() unless $no_doupdate;
    return $this;
    }
    # Focus the widget. If you do not override this routine
    # from Curses::UI::Widget, the widget will not be 
    # focusable. Mostly you will use the generic_focus() method.
    #
    sub focus()
    {
        my $this = shift;
        $this-&gt;show; # makes the widget visible if it was invisible
        return $this-&gt;generic_focus(
            undef,             # delaytime, default = 2 (1/10 second).
            NO_CONTROLKEYS,    # disable controlkeys like CTRL+C. To enable
                               # them use CONTROLKEYS instead.
            CURSOR_INVISIBLE,  # do not show the cursor (if supported). To
                               # show the cursor use CURSOR_VISIBLE.
            \&amp;pre_key_routine, # optional callback routine to execute
                               # before a key is read. Mostly unused.
        );
    }  
    ....your own widget handling routines....
</pre> <h2>SEE ALSO</h2>
<p>Curses::UI</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
