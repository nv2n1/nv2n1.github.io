---
title: "Curses::Widgets::ListBox(3)"
name: "curses-widgets-listbox"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-listbox/"
description: "Curses::Widgets::ListBox – List Box Widgets"
---

<p>Curses::Widgets::ListBox – List Box Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: ListBox.pm,v 1.104 2002/11/14 01:20:28 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::ListBox;
  $lb = Curses::Widgets::ListBox-&gt;new({
    CAPTION     =&gt; 'List',
    CAPTIONCOL  =&gt; 'yellow',
    COLUMNS     =&gt; 10,
    LINES       =&gt; 3,
    VALUE       =&gt; 0,
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; 'white',
    BACKGROUND  =&gt; 'black',
    SELECTEDCOL =&gt; 'green',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; 'red',
    FOCUSSWITCH =&gt; "\t",
    X           =&gt; 1,
    Y           =&gt; 1,
    TOPELEMENT  =&gt; 0,
    LISTITEMS   =&gt; [@list],
    });
  $lb-&gt;draw($mwh, 1);
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::ListBox provides simplified OO access to Curses-based single/multi-select list boxes. Each object maintains its own state information.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $tm = Curses::Widgets::ListBox-&gt;new({
    CAPTION     =&gt; 'List',
    CAPTIONCOL  =&gt; 'yellow',
    COLUMNS     =&gt; 10,
    LINES       =&gt; 3,
    VALUE       =&gt; 0,
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; 'white',
    BACKGROUND  =&gt; 'black',
    SELECTEDCOL =&gt; 'green',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; 'red',
    FOCUSSWITCH =&gt; &quot;\t&quot;,
    X           =&gt; 1,
    Y           =&gt; 1,
    TOPELEMENT  =&gt; 0,
    LISTITEMS   =&gt; [@list],
    });
</pre>
<p>The new method instantiates a new ListBox object. The only mandatory key/value pairs in the configuration hash are <b>X</b> and <b>Y</b>. All others have the following defaults:</p>

<pre>  Key           Default   Description
  ============================================================
  CAPTION         undef   Caption superimposed on border
  CAPTIONCOL      undef   Foreground colour for caption text
  COLUMNS            10   Number of columns displayed
  LINES               3   Number of lines in the window
  INPUTFUNC   \&amp;scankey   Function to use to scan for keystrokes
  FOREGROUND      undef   Default foreground colour
  BACKGROUND      undef   Default background colour
  SELECTEDCOL     undef   Default colour of selected items
  BORDER              1   Display a border around the field
  BORDERCOL       undef   Foreground colour for border
  FOCUSSWITCH      &quot;\t&quot;   Characters which signify end of input
  TOPELEMENT          0   Index of element displayed on line 1
  LISTITEMS          []   List of list items
  MULTISEL            0   Whether or not multiple items can be 
                          selected
  TOGGLE         &quot;\n\s&quot;   What input toggles selection of the 
                          current item
  VALUE         0 or []   Index(es) of selected items
  CURSORPOS           0   Index of the item the cursor is 
                          currently on
</pre>
<p>The <b>CAPTION</b> is only valid when the <b>BORDER</b> is enabled. If the border is disabled, the field will be underlined, provided the terminal supports it.</p>
<p>The value of <b>VALUE</b> should be an array reference when in multiple selection mode. Otherwise it should either undef or an integer.</p> <h3>draw</h3>
<pre>  $lb-&gt;draw($mwh, 1);
</pre>
<p>The draw method renders the list box in its current state. This requires a valid handle to a curses window in which it will render itself. The optional second argument, if true, will cause the field's text cursor to be rendered as well.</p> <h2>HISTORY</h2>
<dl> 
<dt>1999/12/29 -- Original list box widget in functional model</dt> 
 
<dt>2001/07/05 -- First incarnation in OO architecture</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
