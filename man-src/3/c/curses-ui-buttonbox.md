---
title: "Curses::UI::Buttonbox(3)"
name: "curses-ui-buttonbox"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-buttonbox/"
description: "Curses::UI::Buttonbox – Create and manipulate button widgets"
---

<p>Curses::UI::Buttonbox – Create and manipulate button widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Buttonbox
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $buttons = $win-&gt;add(
        'mybuttons', 'Buttonbox',
        -buttons   =&gt; [
            { 
              -label =&gt; '&lt; Button 1 &gt;',
              -value =&gt; 1,
              -shortcut =&gt; 1 
            },{ 
              -label =&gt; '&lt; Button 2 &gt;',
              -value =&gt; 2,
              -shortcut =&gt; 2 
            }
        ]
    );
    $buttons-&gt;focus();
    my $value = $buttons-&gt;get();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Buttonbox is a widget that can be used to create an array of buttons (or, of course, only one button).</p> <h2>STANDARD OPTIONS</h2>
<p><b>-parent</b>, <b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-title</b>, <b>-titlefullwidth</b>, <b>-titlereverse</b>, <b>-onfocus</b>, <b>-onblur</b></p>
<p>For an explanation of these standard options, see Curses::UI::Widget.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<ul> <li><b>-buttons</b> &lt; ARRAYREF &gt; <p>This option takes a reference to a list of buttons. The list may contain both predefined button types and complete button definitions of your own.</p> <p>* <b>Your own button definition</b></p>  <pre>  A button definition is a reference to a hash. This
  hash can have the following key-value pairs:
  obligatory:
  -----------
  -label      This determines what text should be drawn
              on the button.
  optional:
  ---------
  -value      This determines the returnvalue for the
              get() method. If the value is not defined,
              the get() method will return the index
              of the button.
  -shortcut   The button will act as if it was pressed
              if the key defined by -shortcut is pressed 
  -onpress    If the value for -onpress is a CODE reference,
              this code will be executes if the button
              is pressed, before the buttons widget loses
              focus and returns.
    </pre> <p>* <b>Predefined button type</b></p>  <pre>  This module has a predefined list of frequently used button
  types. Using these in B&lt;-buttons&gt; makes things a lot
  easier. The predefined button types are:
  ok          -label    =&gt; '&lt; OK &gt;'
              -shortcut =&gt; 'o'
              -value    =&gt; 1
              -onpress  =&gt; undef
  cancel      -label    =&gt; '&lt; Cancel &gt;'
              -shortcut =&gt; 'c'
              -value    =&gt; 0
              -onpress  =&gt; undef
  yes         -label    =&gt; '&lt; Yes &gt;'
              -shortcut =&gt; 'y'
              -value    =&gt; 1
              -onpress  =&gt; undef
  no          -label    =&gt; '&lt; No &gt;'
              -shortcut =&gt; 'n'
              -value    =&gt; 0
              -onpress  =&gt; undef
    </pre> <p>Example:</p>  <pre>  ....
  -buttons =&gt; [
      { -label =&gt; '&lt; My own button &gt;',
        -value =&gt; 'mine!',
        -shortcut =&gt; 'm' },
      'ok',
      'cancel',
      { -label =&gt; '&lt; My second button &gt;',
        -value =&gt; 'another one',
        -shortcut =&gt; 's',
        -onpress =&gt; sub { die &quot;Do not press this button!\n&quot; } }
  ]
  ....
    </pre> </li> <li><b>-selected</b> &lt; INDEX &gt; <p>By default the first button (index = 0) is active. If you want another button to be active at creation time, add this option. The INDEX is the index of the button you want to make active.</p> </li> <li><b>-buttonalignment</b> &lt; VALUE &gt; <p>You can specify how the buttons should be aligned in the widget. Available values for VALUE are 'left', 'middle' and 'right'.</p> </li> <li><b>-vertical</b> &lt; BOOLEAN &gt; <p>When set to a true value, it will cause the buttons to be rendered with vertical instead of horizontal alignment.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>focus</b> ( )</li> <li><b>onFocus</b> ( CODEREF )</li> <li><b>onBlur</b> ( CODEREF )</li> <li><b>draw_if_visible</b> ( ) <p>These are standard methods. See Curses::UI::Widget for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will return the index of the currently active button. If a value is given for that index (using the <b>-value</b> option, see <b>-buttons</b> above), that value will be returned.</p> </li>
</ul> <h2>DEFAULT BINDINGS</h2>
<ul> <li>&lt;<b>enter</b>&gt;, &lt;<b>space</b>&gt; <p>TODO: Fix dox Call the 'loose-focus' routine. By default this routine will have the container in which the widget is loose its focus. If you do not like this behaviour, then you can have it loose focus itself by calling:</p>  <pre>    $buttonswidget-&gt;set_routine('loose-focus', 'RETURN');
    </pre> <p>For an explanation of <b>set_routine</b>, see Curses::UI::Widget.</p> </li> <li>&lt;<b>cursor left</b>&gt;, &lt;<b>h</b>&gt; <p>Call the 'previous' routine. This will make the previous button the active button. If the active button already is the first button, nothing will be done.</p> </li> <li>&lt;<b>cursor right</b>&gt;, &lt;<b>l</b> <p>Call the 'next' routine. This will make the next button the active button. If the next button already is the last button, nothing will be done.</p> </li> <li>&lt;<b>any other key</b>&gt; <p>This will call the 'shortcut' routine. This routine will handle the shortcuts that are set by the <b>-shortcuts</b> option.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Widget, Curses::UI::Common</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
