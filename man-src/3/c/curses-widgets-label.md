---
title: "Curses::Widgets::Label(3)"
name: "curses-widgets-label"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-label/"
description: "Curses::Widgets::Label – Label Widgets"
---

<p>Curses::Widgets::Label – Label Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: Label.pm,v 1.102 2002/11/03 23:36:21 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::Label;
  $lbl = Curses::Widgets::Label-&gt;new({
    COLUMNS      =&gt; 10,
    LINES       =&gt; 1,
    VALUE       =&gt; 'Name:',
    FOREGROUND  =&gt; undef,
    BACKGROUND  =&gt; 'black',
    X           =&gt; 1,
    Y           =&gt; 1,
    ALIGNMENT   =&gt; 'R',
    });
  $tf-&gt;draw($mwh);
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::Label provides simplified OO access to Curses-based single or multi-line labels.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $lbl = Curses::Widgets::Label-&gt;new({
    COLUMNS      =&gt; 10,
    LINES       =&gt; 1,
    VALUE       =&gt; 'Name:',
    FOREGROUND  =&gt; undef,
    BACKGROUND  =&gt; 'black',
    X           =&gt; 1,
    Y           =&gt; 1,
    ALIGNMENT   =&gt; 'R',
    });
</pre>
<p>The new method instantiates a new Label object. The only mandatory key/value pairs in the configuration hash are <b>X</b> and <b>Y</b>. All others have the following defaults:</p>

<pre>  Key         Default   Description
  ============================================================
  COLUMNS           10   Number of columns displayed
  LINES             1   Number of lines displayed
  VALUE            ''   Label text
  FOREGROUND    undef   Default foreground colour
  BACKGROUND    undef   Default background colour
  ALIGNMENT         L   'R'ight, 'L'eft, or 'C'entered
</pre>
<p>If the label is a multi-line label it will filter the current VALUE through the Curses::Widgets::textwrap function to break it along whitespace and newlines.</p> <h3>draw</h3>
<pre>  $tf-&gt;draw($mwh);
</pre>
<p>The draw method renders the text field in its current state. This requires a valid handle to a curses window in which it will render itself.</p> <h2>HISTORY</h2>
<dl> 
<dt>2002/10/18 -- First implementation</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
