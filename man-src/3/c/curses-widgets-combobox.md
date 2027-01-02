---
title: "Curses::Widgets::ComboBox(3)"
name: "curses-widgets-combobox"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-combobox/"
description: "Curses::Widgets::ComboBox – Combo-Box Widgets"
---

<p>Curses::Widgets::ComboBox – Combo-Box Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: ComboBox.pm,v 1.103 2002/11/03 23:34:50 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::ComboBox;
  $cb = Curses::Widgets::ComboBox-&gt;new({
    CAPTION     =&gt; 'Select',
    CAPTIONCOL  =&gt; 'yellow',
    COLUMNS     =&gt; 10,
    MAXLENGTH   =&gt; 255,
    MASK        =&gt; undef,
    VALUE       =&gt; '',
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; 'white',
    BACKGROUND  =&gt; 'black',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; 'red',
    FOCUSSWITCH =&gt; "\t\n",
    CURSORPOS   =&gt; 0,
    TEXTSTART   =&gt; 0,
    PASSWORD    =&gt; 0,
    X           =&gt; 1,
    Y           =&gt; 1,
    READONLY    =&gt; 0,
    LISTITEMS   =&gt; [qw(foo bar wop)],
    });
  $cb-&gt;draw($mwh, 1);
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 
 
<dt>Curses::Widgets::TextField</dt> 
 
<dt>Curses::Widgets::ListBox</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::ComboBox provides simplified OO access to Curses-based combo-boxes. This widget essentially acts as text field widget, but upon a KEY_DOWN or &quot;\n&quot;, a drop-down list is displayed, and the item selected is put in the text field as the value.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $cb = Curses::Widgets::ComboBox-&gt;new({
    CAPTION     =&gt; 'Select',
    CAPTIONCOL  =&gt; 'yellow',
    COLUMNS     =&gt; 10,
    MAXLENGTH   =&gt; 255,
    MASK        =&gt; undef,
    VALUE       =&gt; '',
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; 'white',
    BACKGROUND  =&gt; 'black',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; 'red',
    FOCUSSWITCH =&gt; &quot;\t\n&quot;,
    CURSORPOS   =&gt; 0,
    TEXTSTART   =&gt; 0,
    PASSWORD    =&gt; 0,
    X           =&gt; 1,
    Y           =&gt; 1,
    READONLY    =&gt; 0,
    LISTITEMS   =&gt; [qw(foo bar wop)],
    });
</pre>
<p>The new method instantiates a new ComboBox object. The only mandatory key/value pairs in the configuration hash are <b>X</b> and <b>Y</b>. All others have the following defaults:</p>

<pre>  Key         Default   Description
  ============================================================
  CAPTION       undef   Caption superimposed on border
  CAPTIONCOL    undef   Foreground colour for caption text
  COLUMNS          10   Number of columns displayed
  MAXLENGTH       255   Maximum string length allowed
  MASK          undef   Not yet implemented
  VALUE            ''   Current field text
  INPUTFUNC \&amp;scankey   Function to use to scan for keystrokes
  FOREGROUND    undef   Default foreground colour
  BACKGROUND    undef   Default background colour
  BORDER            1   Display a border around the field
  BORDERCOL     undef   Foreground colour for border
  FOCUSSWITCH  &quot;\t\n&quot;   Characters which signify end of input
  CURSORPOS         0   Starting position of the cursor
  TEXTSTART         0   Position in string to start displaying
  PASSWORD          0   Subsitutes '*' instead of characters
  READONLY          0   Prevents alteration to content
  LISTLINES         5   Number of lines to display at a time 
                        in the drop-down list
  LISTCOLUMNS[COLUMNS]  Width of the drop-down list.  Defaults 
                        to the same length specified for the 
                        CombBox widget
  LISTITEMS        []   Items listed in drop-down list
</pre>
<p>The <b>CAPTION</b> is only valid when the <b>BORDER</b> is enabled. If the border is disabled, the field will be underlined, provided the terminal supports it.</p>
<p>If <b>MAXLENGTH</b> is undefined, no limit will be placed on the string length.</p> <h3>draw (inherited from Curses::Widgets::TextField)</h3>
<pre>  $cb-&gt;draw($mwh, 1);
</pre>
<p>The draw method renders the text field in its current state. This requires a valid handle to a curses window in which it will render itself. The optional second argument, if true, will cause the field's text cursor to be rendered as well.</p> <h3>popup</h3>
<pre>  $combo-&gt;popup;
</pre>
<p>This method causes the drop down list to be displayed. Since, theoretically, this list should never be seen unless it's being actively used, we will always assume that we need to draw a cursor on the list as well.</p> <h2>HISTORY</h2>
<dl> 
<dt>2001/12/09 -- First version of the combo box</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
