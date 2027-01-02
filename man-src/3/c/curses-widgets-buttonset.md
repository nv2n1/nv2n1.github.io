---
title: "Curses::Widgets::ButtonSet(3)"
name: "curses-widgets-buttonset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-buttonset/"
description: "Curses::Widgets::ButtonSet – Button Set Widgets"
---

<p>Curses::Widgets::ButtonSet – Button Set Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: ButtonSet.pm,v 1.103 2002/11/03 23:31:26 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::ButtonSet;
  $btns = Curses::Widgets::ButtonSet-&gt;({
    LENGTH      =&gt; 10,
    VALUE       =&gt; 0,
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; 'white',
    BACKGROUND  =&gt; 'black',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; 'red',
    FOCUSSWITCH =&gt; "\t\n",
    HORIZONTAL  =&gt; 1,
    PADDING     =&gt; 1,
    X           =&gt; 1,
    Y           =&gt; 1,
    LABELS      =&gt; [qw(OK CANCEL)],
    });
  $btns-&gt;draw($mwh, 1);
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::ButtonSet provides simplified OO access to Curses-based button sets. Each object maintains it's own state information.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $btns = Curses::Widgets::ButtonSet-&gt;({
    LENGTH      =&gt; 10,
    VALUE       =&gt; 0,
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; 'white',
    BACKGROUND  =&gt; 'black',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; 'red',
    FOCUSSWITCH =&gt; &quot;\t\n&quot;,
    HORIZONTAL  =&gt; 1,
    PADDING     =&gt; 1,
    X           =&gt; 1,
    Y           =&gt; 1,
    LABELS      =&gt; [qw(OK CANCEL)],
    });
</pre>
<p>The new method instantiates a new ButtonSet object. The only mandatory key/value pairs in the configuration hash are <b>X</b>, <b>Y</b>, and <b>LABELS</b>. All others have the following defaults:</p>

<pre>  Key         Default    Description
  ============================================================
  LENGTH             10  Number of columns for each button label
  VALUE               0  Button selected (0-based indexing)
  INPUTFUNC   \&amp;scankey  Function to use to scan for keystrokes
  FOREGROUND      undef  Default foreground colour
  BACKGROUND      undef  Default blackground colour
  BORDER              1  Display border around the set
  BORDERCOL       undef  Foreground colour for border
  FOCUSSWITCH    &quot;\t\n&quot;  Characters which signify end of input
  HORIZONTAL          1  Horizontal orientation for set
  PADDING             1  Number of spaces between buttons
</pre>
<p>The last option, <b>PADDING</b>, is only applicable to horizontal sets without borders.</p> <h3>draw</h3>
<pre>  $btns-&gt;draw($mwh, 1);
</pre>
<p>The draw method renders the button set in its current state. This requires a valid handle to a curses window in which it will render itself. The optional second argument, if true, will cause the set's selected button to be rendered in standout mode (inverse video).</p> <h2>HISTORY</h2>
<dl> 
<dt>1999/12/29 -- Original button set widget in functional model</dt> 
 
<dt>2001/07/05 -- First incarnation in OO architecture</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
