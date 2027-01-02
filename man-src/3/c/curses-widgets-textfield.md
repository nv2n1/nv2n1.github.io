---
title: "Curses::Widgets::TextField(3)"
name: "curses-widgets-textfield"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-textfield/"
description: "Curses::Widgets::TextField – Text Field Widgets"
---

<p>Curses::Widgets::TextField – Text Field Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: TextField.pm,v 1.103 2002/11/04 00:35:44 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::TextField;
  $tf = Curses::Widgets::TextField-&gt;new({
    CAPTION     =&gt; 'Name',
    CAPTIONCOL  =&gt; 'yellow',
    COLUMNS     =&gt; 10,
    MAXLENGTH   =&gt; 255,
    MASK        =&gt; undef,
    VALUE       =&gt; '',
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; undef,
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
    });
  $tf-&gt;draw($mwh, 1);
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::TextField provides simplified OO access to Curses-based single line text fields. Each object maintains its own state information.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $tf = Curses::Widgets::TextField-&gt;new({
    CAPTION     =&gt; 'Name',
    CAPTIONCOL  =&gt; 'yellow',
    COLUMNS     =&gt; 10,
    MAXLENGTH   =&gt; 255,
    MASK        =&gt; undef,
    VALUE       =&gt; '',
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; undef,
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
    });
</pre>
<p>The new method instantiates a new TextField object. The only mandatory key/value pairs in the configuration hash are <b>X</b> and <b>Y</b>. All others have the following defaults:</p>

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
</pre>
<p>The <b>CAPTION</b> is only valid when the <b>BORDER</b> is enabled. If the border is disabled, the field will be underlined, provided the terminal supports it.</p>
<p>If <b>MAXLENGTH</b> is undefined, no limit will be placed on the string length.</p>
<p>If <b>BORDER</b> is true, the widget will be enlarged to three columns and two more columns to make room for the border.</p> <h3>draw</h3>
<pre>  $tf-&gt;draw($mwh, 1);
</pre>
<p>The draw method renders the text field in its current state. This requires a valid handle to a curses window in which it will render itself. The optional second argument, if true, will cause the field's text cursor to be rendered as well.</p> <h2>HISTORY</h2>
<dl> 
<dt>1999/12/29 -- Original text field widget in functional model</dt> 
 
<dt>2001/07/05 -- First incarnation in OO architecture</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
