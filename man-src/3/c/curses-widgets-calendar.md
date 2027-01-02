---
title: "Curses::Widgets::Calendar(3)"
name: "curses-widgets-calendar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-calendar/"
description: "Curses::Widgets::Calendar – Calendar Widgets"
---

<p>Curses::Widgets::Calendar – Calendar Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: Calendar.pm,v 1.103 2002/11/03 23:33:05 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::Calendar;
  $cal = Curses::Widgets::Calendar-&gt;({
    CAPTION     =&gt; 'Appointments',
    CAPTIONCOL  =&gt; 'yellow',
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; undef,
    BACKGROUND  =&gt; 'black',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; 'red',
    FOCUSSWITCH =&gt; "\t",
    X           =&gt; 1,
    Y           =&gt; 1,
    HIGHLIGHT   =&gt; [12, 17, 25],
    HIGHLIGHTCOL=&gt; 'green',
    MONTH       =&gt; '11/2001',
    ONYEAR      =&gt; \&amp;yearly,
    ONMONTH     =&gt; \&amp;monthly,
    ONDAY       =&gt; \&amp;daily,
    });
  $cal-&gt;draw($mwh, 1);
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::Calendar provides simplified OO access to Curses-based calendars. Each object maintains it's own state information.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $cal = Curses::Widgets::Calendar-&gt;({
    CAPTION     =&gt; 'Appointments',
    CAPTIONCOL  =&gt; 'yellow',
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; undef,
    BACKGROUND  =&gt; 'black',
    BORDER      =&gt; 1,
    BORDERCOL   =&gt; 'red',
    FOCUSSWITCH =&gt; &quot;\t&quot;,
    X           =&gt; 1,
    Y           =&gt; 1,
    HIGHLIGHT   =&gt; [12, 17, 25],
    HIGHLIGHTCOL=&gt; 'green',
    MONTH       =&gt; '11/2001',
    ONYEAR      =&gt; \&amp;yearly,
    ONMONTH     =&gt; \&amp;monthly,
    ONDAY       =&gt; \&amp;daily,
    });
</pre>
<p>The new method instantiates a new Calendar object. The only mandatory key/value pairs in the configuration hash are <b>X</b> and <b>Y</b>. All others have the following defaults:</p>

<pre>  Key         Default   Description
  ============================================================
  CAPTION       undef   Caption superimposed on border
  CAPTIONCOL    undef   Foreground colour for caption text
  INPUTFUNC \&amp;scankey   Function to use to scan for keystrokes
  FOREGROUND    undef   Default foreground colour
  BACKGROUND    undef   Default background colour
  BORDER            1   Display a border around the field
  BORDERCOL     undef   Foreground colour for border
  FOCUSSWITCH    &quot;\t&quot;   Characters which signify end of input
  HIGHLIGHT        []   Days to highlight
  HIGHLIGHTCOL  undef   Default highlighted data colour
  HEADERCOL     undef   Default calendar header colour
  MONTH     (current)   Month to display
  VALUE             1   Day of the month where the cursor is
  ONYEAR        undef   Callback function triggered by year
  ONMONTH       undef   Callback function triggered by month
  ONDAY         undef   Callback function triggered by day
</pre>
<p>Each of the ON* callback functions expect a subroutine reference that excepts one argument: a handle to the calendar object itself. If more than one trigger is called, it will be called in the order of day, month, and then year.</p> <h3>draw</h3>
<pre>  $cal-&gt;draw($mwh, 1);
</pre>
<p>The draw method renders the calendar in its current state. This requires a valid handle to a curses window in which it will render itself. The optional second argument, if true, will cause the calendar's selected day to be rendered in standout mode (inverse video).</p> <h2>HISTORY</h2>
<dl> 
<dt>1999/12/29 -- Original calendar widget in functional model</dt> 
 
<dt>2001/07/05 -- First incarnation in OO architecture</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
