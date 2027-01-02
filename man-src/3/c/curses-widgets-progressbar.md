---
title: "Curses::Widgets::ProgressBar(3)"
name: "curses-widgets-progressbar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-progressbar/"
description: "Curses::Widgets::ProgressBar – Progress Bar Widgets"
---

<p>Curses::Widgets::ProgressBar – Progress Bar Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: ProgressBar.pm,v 1.103 2002/11/03 23:40:04 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::ProgressBar;
  $progress = Curses::Widgets::ProgessBar-&gt;({
    CAPTION     =&gt; 'Progress',
    CAPTIONCOL  =&gt; 'yellow',
    LENGTH      =&gt; 10,
    VALUE       =&gt; 0,
    FOREGROUND  =&gt; undef,
    BACKGROUND  =&gt; 'black',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; undef,
    HORIZONTAL  =&gt; 1,
    X           =&gt; 1,
    Y           =&gt; 1,
    MIN         =&gt; 0,
    MAX         =&gt; 100,
    });
  $progress-&gt;draw($mwh);
  $progress-&gt;input(5);
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::ProgressBar provides simplified OO access to Curses-based progress bar. Each object maintains it's own state information.</p>
<p>Note that this widget is designed for rendering, not interactive input. The application should update the the value of the bar by either calling the <b>input</b> method, which will add the passed value to the widget's current value, or by setting the value directly via the <b>setField</b> method.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $progress = Curses::Widgets::ProgressBar-&gt;({
    CAPTION     =&gt; 'Progress',
    CAPTIONCOL  =&gt; 'yellow',
    LENGTH      =&gt; 10,
    VALUE       =&gt; 0,
    FOREGROUND  =&gt; undef,
    BACKGROUND  =&gt; 'black',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; undef,
    HORIZONTAL  =&gt; 1,
    X           =&gt; 1,
    Y           =&gt; 1,
    MIN         =&gt; 0,
    MAX         =&gt; 100,
    });
</pre>
<p>The new method instantiates a new Progress Bar object. The only mandatory key/value pairs in the configuration hash are <b>X</b> and <b>Y</b>. All others have the following defaults:</p>

<pre>  Key         Default   Description
  ============================================================
  CAPTION       undef   Caption superimposed on border
  CAPTIONCOL    undef   Foreground colour for caption text
  LENGTH           10   Number of columns for the bar
  VALUE             0   Current value
  FOREGROUND    undef   Default foreground colour
  BACKGROUND    undef   Default blackground colour
  BORDER            1   Display border around the set
  BORDERCOL     undef   Foreground colour for border
  HORIZONTAL        1   Horizontal orientation for bar
  MIN               0   Low value for bar (0%)
  MAX             100   High vlaue for bar (100%)
</pre>
<p>Setting the value will change the length of the bar, based on the bounds set with <b>MIN</b> and <b>MAX</b>. The <b>CAPTION</b> is only rendered on the border of a horizontal progress bar.</p> <h3>draw</h3>
<pre>  $progress-&gt;draw($mwh);
</pre>
<p>The draw method renders the progress bar in its current state. This requires a valid handle to a curses window in which it will render itself.</p> <h3>input</h3>
<pre>  $progress-&gt;input(5);
</pre>
<p>The argument is added to the progress bar's current value.</p> <h2>HISTORY</h2>
<dl> 
<dt>2001/07/05 -- First implementation</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
