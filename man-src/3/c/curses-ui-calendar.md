---
title: "Curses::UI::Calendar(3)"
name: "curses-ui-calendar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-calendar/"
description: "Curses::UI::Calendar – Create and manipulate calendar widgets"
---

<p>Curses::UI::Calendar – Create and manipulate calendar widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Calendar
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $calendar = $win-&gt;add(
        'mycalendar', 'Calendar',
    -date    =&gt; '2002-1-14'
    );
    $calendar-&gt;focus();
    my $date = $calendar-&gt;get();</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Calendar is a widget that can be used to create a calendar in which the user can select a date. The calendar widget looks like this:</p>

<pre>  +----------------------+
  | mmm dd          yyyy | 
  +----------------------+
  | su mo tu we th fr sa |
  |                      |
  |       01 02 03 04 05 |
  | 06 07 08 09 10 11 12 |
  | 13 14 15 16 17 18 19 |
  | 20 21 22 23 24 25 26 |
  | 27 28 29 30 31       |
  +----------------------+
</pre>
<p>See exampes/demo-Curses::UI::Calendar in the distribution for a short demo.</p> <h2>STANDARD OPTIONS</h2>
<p><b>-parent</b>, <b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-title</b>, <b>-titlefullwidth</b>, <b>-titlereverse</b>, <b>-onfocus</b>, <b>-onblur</b></p>
<p>For an explanation of these standard options, see Curses::UI::Widget.</p>
<p><b>Remark</b>: <b>-width</b> and <b>-height</b> can be set, but this widget really want to have its content space at a minimum size. If your <b>-width</b> or <b>-height</b> is not large enough, the widget will automatically fix its value.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<ul> <li><b>-date</b> &lt; DATE &gt; <p>This option sets the date to start with. If you do not specify a date, today's date will be used automatically. The format that you can use for this date is one of:</p> <p>* <b>YYYY-M-D</b> (e.g. 2002-1-10 or 2002-01-10)</p> <p>* <b>YYYY/M/D</b> (e.g. 2002/1/10 or 2002/01/10))</p> <p>* <b>YYYYMMDD</b> (e.g. 20020110)</p> <p>* <b>D-M-YYYY</b> (e.g. 10-1-2002 or 10/01/2002)</p> <p>* <b>D/M/YYYY</b> (e.g. 10/1/2002 or 10/01/2002)</p> </li> <li><b>-onchange</b> &lt; CODEREF &gt; <p>This sets the onChange event handler for the calendar widget. If a new date is selected, the code in CODEREF will be executed. It will get the widget reference as its argument.</p> </li> <li><b>-drawline</b> &lt; CODEREF &gt; <p>This option specifies whether or not a line should be drawn under the calendar.</p> </li>
</ul> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>focus</b> ( )</li> <li><b>onFocus</b> ( CODEREF )</li> <li><b>onBlur</b> ( CODEREF )</li> <li><b>intellidraw</b> ( ) <p>These are standard methods. See Curses::UI::Widget for an explanation of these.</p> </li> <li><b>get</b> ( ) <p>This method will return the currently selected date in the format 'YYYY-MM-DD'.</p> </li> <li><b>setdate</b> ( DATE, [BOOLEAN] ) <p>Set the selected date of the widget to DATE. See <b>-date</b> above for the possible formats. The widget will redraw itself, unless BOOLEAN has a true value.</p> </li> <li><b>onChange</b> ( CODEREF ) <p>This method can be used to set the <b>-onchange</b> event handler (see above) after initialization of the calendar.</p> </li>
</ul> <h2>DEFAULT BINDINGS</h2>
<ul> <li>&lt;<b>tab</b>&gt; <p>Call the 'loose-focus' routine. This will have the menubar loose its focus and return the value 'LOOSE_FOCUS' to the calling routine.</p> </li> <li>&lt;<b>enter</b>&gt;, &lt;<b>space</b>&gt; <p>Call the 'date-select' routine. This will select the date on which the cursor is.</p> </li> <li>&lt;<b>cursor-left</b>&gt;, &lt;<b>h</b>&gt; <p>Call the 'date-prevday' routine. This will have the date cursor go back one day.</p> </li> <li>&lt;<b>cursor-right</b>, &lt;<b>l</b>&gt; <p>Call the 'date-nextday' routine. This will have the date cursor go forward one day.</p> </li> <li>&lt;<b>cursor-down</b>&gt;, &lt;<b>j</b>&gt; <p>Call the 'date-nextweek' routine. This will have the date cursor go forward one week.</p> </li> <li>&lt;<b>cursor-up</b>&gt;, &lt;<b>k</b>&gt; <p>Call the 'date-prevweek' routine. This will have the date cursor go back one week.</p> </li> <li>&lt;<b>page-up</b>&gt;, &lt;<b>SHIFT+K</b>&gt; <p>Call the 'date-prevmonth' routine. This will have the date cursor go back one month.</p> </li> <li>&lt;<b>page-down</b>&gt;, &lt;<b>SHIFT+J</b>&gt; <p>Call the 'date-nextmonth' routine. This will have the date cursor go forward one month.</p> </li> <li>&lt;<b>p</b>&gt;, &lt;<b>SHIFT+H</b>&gt; <p>Call the 'date-prevyear' routine. This will have the date cursor go back one year.</p> </li> <li>&lt;<b>n</b>&gt;, &lt;<b>SHIFT+L</b>&gt; <p>Call the 'date-nextyear' routine. This will have the date cursor go forward one year.</p> </li> <li>&lt;<b>home</b>&gt;, &lt;<b>CTRL+A</b>&gt;, &lt;<b>c</b>&gt; <p>Call the 'date-selected' routine. This will have the date cursor go to the current selected date.</p> </li> <li>&lt;<b>t</b>&gt; <p>Call the 'date-today' routine. This will have the date cursor go to today's date.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::Widget, Curses::UI::Common</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
