---
title: "setCDKCalendarBackgroundAttrib(3)"
name: "setcdkcalendarbackgroundattrib"
section: "3"
letter: "s"
url: "/docs/linux/man/3-setcdkcalendarbackgroundattrib/"
description: "cdk_calendar – Cdk calendar widget."
---

<p>cdk_calendar – <i>Cdk</i> calendar widget.</p> <h2>SYNOPSIS</h2>
<p>cc [ flag ... ] file ... -lcdk [ library ... ]</p><pre><code>#include &lt;cdk.h&gt;</code></pre><dl> 
<dt><b>time_t activateCDKCalendar (CDKCALENDAR * calendar ,</b></dt> 
<dd> <pre><b>chtype </b><i>*actions</i><b>);</b></pre> </dd> 
<dt><b>void destroyCDKCalendar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>);</b></pre> </dd> 
<dt><b>void drawCDKCalendar (CDKCALENDAR * calendar ,</b></dt> 
<dd> <pre><b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void eraseCDKCalendar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>);</b></pre> </dd> 
<dt><b>boolean getCDKCalendarBox (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>);</b></pre> </dd> 
<dt><b>void getCDKCalendarDate (CDKCALENDAR * calendar ,</b></dt> 
<dd> <pre><b>int *</b><i>day</i><b>,</b>
<b>int *</b><i>month</i><b>,</b>
<b>int *</b><i>year</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKCalendarDayAttribute (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKCalendarHighlight (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKCalendarMarker (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>int </b><i>day</i><b>,</b>
<b>int </b><i>month</i><b>,</b>
<b>int </b><i>year</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKCalendarMonthAttribute (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>);</b></pre> </dd> 
<dt><b>chtype getCDKCalendarYearAttribute (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>);</b></pre> </dd> 
<dt><b>time_t injectCDKCalendar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>input</i><b>);</b></pre> </dd> 
<dt><b>void moveCDKCalendar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>boolean </b><i>relative</i><b>,</b>
<b>boolean </b><i>refresh</i><b>);</b></pre> </dd> 
<dt><b>CDKCALENDAR *newCDKCalendar (CDKSCREEN * cdkscreen ,</b></dt> 
<dd> <pre><b>int </b><i>xpos</i><b>,</b>
<b>int </b><i>ypos</i><b>,</b>
<b>const char *</b><i>title</i><b>,</b>
<b>int </b><i>day</i><b>,</b>
<b>int </b><i>month</i><b>,</b>
<b>int </b><i>year</i><b>,</b>
<b>chtype </b><i>dayAttrib</i><b>,</b>
<b>chtype </b><i>monthAttrib</i><b>,</b>
<b>chtype </b><i>yearAttrib</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>,</b>
<b>boolean </b><i>shadow</i><b>);</b></pre> </dd> 
<dt><b>void positionCDKCalendar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>);</b></pre> </dd> 
<dt><b>void removeCDKCalendarMarker (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>int </b><i>day</i><b>,</b>
<b>int </b><i>month</i><b>,</b>
<b>int </b><i>year</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>int </b><i>day</i><b>,</b>
<b>int </b><i>month</i><b>,</b>
<b>int </b><i>year</i><b>,</b>
<b>chtype </b><i>dayAttrib</i><b>,</b>
<b>chtype </b><i>monthAttrib</i><b>,</b>
<b>chtype </b><i>yearAttrib</i><b>,</b>
<b>chtype </b><i>highlight</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarBackgroundAttrib (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarBackgroundColor (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>const char * </b><i>color</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarBox (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>boolean </b><i>box</i><b>);</b></pre> </dd> 
<dt><b>setCDKCalendarBoxAttribute (&quot;</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>ch</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarDate (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>int </b><i>day</i><b>,</b>
<b>int </b><i>month</i><b>,</b>
<b>int </b><i>year</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarDayAttribute (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarDaysNames (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>const char *</b><i>days</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarHighlight (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarHorizontalChar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>ch</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarLLChar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>ch</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarLRChar (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>ch</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarMarker (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>int </b><i>day</i><b>,</b>
<b>int </b><i>month</i><b>,</b>
<b>int </b><i>year</i><b>,</b>
<b>chtype </b><i>marker</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarMonthAttribute (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarMonthsNames (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>CDK_CONST char **</b><i>months</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarPostProcess (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarPreProcess (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>PROCESSFN </b><i>callback</i><b>,</b>
<b>void * </b><i>data</i><b>);</b></pre> </dd> 
<dt><b>setCDKCalendarULChar (&quot;</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>ch</i><b>);</b></pre> </dd> 
<dt><b>setCDKCalendarURChar (&quot;</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>ch</i><b>);</b></pre> </dd> 
<dt><b>setCDKCalendarVerticalChar (&quot;</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>ch</i><b>);</b></pre> </dd> 
<dt><b>void setCDKCalendarYearAttribute (</b></dt> 
<dd> <pre><b>CDKCALENDAR *</b><i>calendar</i><b>,</b>
<b>chtype </b><i>attribute</i><b>);</b></pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Cdk calendar widget creates a pop-up calendar. The calendar widget allows the user to traverse through months/years using the cursor keys.</p> <h2>AVAILABLE FUNCTIONS</h2>
<dl> 
<dt><b>activateCDKCalendar</b></dt> 
<dd>activates the calendar widget and lets the user interact with the widget.</dd>
</dl> <ul> <li>The <b>calendar</b> widget is a pointer to a non-NULL calendar widget.</li> <li>If the <b>actions</b> parameter is passed with a non-NULL value, the characters in the array will be injected into the widget.</li>
</ul>
<dl> 
 
<dd>To activate the widget interactively pass in a <i>NULL</i> pointer for <b>actions</b>.</dd> 
 
<dd>If the character entered into this widget is <i>RETURN</i> then this function will return a type of <i>time_t</i>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>The <i>time_t</i> type is used in the functions defined in the time.h header file. (see <i>localtime</i> or <i>ctime</i> for more information).</dd>
<dd>If the character entered into this widget was <i>ESCAPE</i> or <i>TAB</i> then this function will return a value of (time_t)-1 and the widget data <i>exitType</i> will be set to <i>vESCAPE_HIT</i>.</dd></dl>
<dl> 
<dt><b>destroyCDKCalendar</b></dt> 
<dd>removes the widget from the screen and frees memory the object used.</dd> 
<dt><b>drawCDKCalendar</b></dt> 
<dd>draws the label widget on the screen.</dd>
<dd>If the <b>box</b> parameter is true, the widget is drawn with a box.</dd></dl>
<dl> 
<dt><b>eraseCDKCalendar</b></dt> 
<dd>removes the widget from the screen. This does <i>NOT</i> destroy the widget.</dd> 
<dt><b>getCDKCalendarBox</b></dt> 
<dd>returns whether the widget will be drawn with a box around it.</dd> 
<dt><b>getCDKCalendarDate</b></dt> 
<dd>returns the current date the calendar is displaying.</dd> 
<dt><b>getCDKCalendarDayAttribute</b></dt> 
<dd>returns the attribute of the day attribute of the calendar.</dd> 
<dt><b>getCDKCalendarHighlight</b></dt> 
<dd>returns the attribute of the highlight bar of the scrolling list portion of the widget.</dd> 
<dt><b>getCDKCalendarMarker</b></dt> 
<dd>returns the marker set on the calendar by <b>setCDKCalendarMarker</b>.</dd> 
<dt><b>getCDKCalendarMonthAttribute</b></dt> 
<dd>returns the attribute of the month attribute of the calendar.</dd> 
<dt><b>getCDKCalendarYearAttribute</b></dt> 
<dd>returns the attribute of the year attribute of the calendar.</dd> 
<dt><b>injectCDKCalendar</b></dt> 
<dd>injects a single character into the widget.</dd>
</dl> <ul> <li>The parameter <b>calendar</b> is a pointer to a non-NULL calendar widget.</li> <li>The parameter <b>character</b> is the character to inject into the widget.</li>
</ul> <dl> 
 
<dd>The return value and side-effect (setting the widget data <i>exitType</i>) depend upon the injected character:</dd>
</dl> <dl> 
<dt><i>RETURN</i> or <i>TAB</i></dt> 
<dd>the function returns a value of type <i>time_t</i> (see <i>localtime</i> or <i>ctime</i> for more information). The widget data <i>exitType</i> is set to <i>vNORMAL</i>.</dd> 
<dt><i>ESCAPE</i></dt> 
<dd>the function returns (time_t)-1. The widget data <i>exitType</i> is set to <i>vESCAPE_HIT</i>.</dd> 
<dt>Otherwise</dt> 
<dd>unless modified by preprocessing, postprocessing or key bindings, the function returns (time_t)-1. The widget data <i>exitType</i> is set to <i>vEARLY_EXIT</i>.</dd>
</dl> <dl> 
<dt><b>moveCDKCalendar</b></dt> 
<dd>moves the given widget to the given position.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The parameters <b>xpos</b> and <b>ypos</b> are the new position of the widget.</dd>
<dd>The parameter <b>xpos</b> may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
 
<dd>The parameter <b>ypos</b> may be an integer, or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The parameter <b>relative</b> states whether the <b>xpos</b>/<b>ypos</b> pair is a relative move or an absolute move.</dd>
<dd>For example, if <b>xpos</b> = 1 and <b>ypos</b> = 2 and <b>relative</b> = <b>TRUE</b>, then the widget would move one row down and two columns right. If the value of <b>relative</b> was <b>FALSE</b>, then the widget would move to the position (1,2).</dd> 
 
<dd>Do not use the values <i>TOP</i>, <i>BOTTOM</i>, <i>LEFT</i>, <i>RIGHT</i>, or <i>CENTER</i> when <b>relative</b> = <i>TRUE</i>. (weird things may happen).</dd></dl>
<dl> 
<dt>•</dt> 
<dd>The final parameter <b>refresh</b> is a boolean value which states whether the widget will get refreshed after the move.</dd>
</dl> <dl> 
<dt><b>newCDKCalendar</b></dt> 
<dd>creates a calendar widget and returns a pointer to it. Parameters:</dd>
</dl> <dl> 
<dt><b>screen</b></dt> 
<dd>is the screen you wish this widget to be placed in.</dd> 
<dt><b>xpos</b></dt> 
<dd>controls the placement of the object along the horizontal axis. It may be an integer or one of the pre-defined values <i>LEFT</i>, <i>RIGHT</i>, and <i>CENTER</i>.</dd> 
<dt><b>ypos</b></dt> 
<dd>controls the placement of the object along the vertical axis. It may be an integer or one of the pre-defined values <i>TOP</i>, <i>BOTTOM</i>, and <i>CENTER</i>.</dd> 
<dt><b>title</b></dt> 
<dd>is the string which will be displayed at the top of the widget. The title can be more than one line; just provide a carriage return character at the line break.</dd> 
<dt><b>year</b>,</dt> 
 
<dt><b>month</b> and</dt> 
 
<dt><b>day</b></dt> 
<dd>set the initial date of the calendar.</dd> 
<dt><b>yearAttrib</b>,</dt> 
 
<dt><b>monthAttrib</b> and</dt> 
 
<dt><b>dayAttrib</b></dt> 
<dd>represent the attributes of the year, month, and day respectively.</dd> 
<dt><b>highlight</b></dt> 
<dd>sets the highlight of the currently selected day.</dd> 
<dt><b>box</b></dt> 
<dd>is true if the widget should be drawn with a box around it.</dd> 
<dt><b>shadow</b></dt> 
<dd>turns the shadow on or off around this widget.</dd>
<dd>If the widget could not be created then a <i>NULL</i> pointer is returned.</dd></dl>
<dl> 
<dt><b>positionCDKCalendar</b></dt> 
<dd>allows the user to move the widget around the screen via the cursor/keypad keys. See <b>cdk_position (3)</b> for key bindings.</dd> 
<dt><b>removeCDKCalendarMarker</b></dt> 
<dd>removes a marker from the calendar.</dd> 
<dt><b>setCDKCalendar</b></dt> 
<dd>lets the programmer modify certain elements of an existing calendar widget.</dd>
</dl> <ul> <li>The <b>calendar</b> parameter represents an existing calendar pointer.</li> <li>The other parameter names correspond to the same parameter names listed in the <b>newCDKCalendar</b> function.</li>
</ul> <dl> 
<dt><b>setCDKCalendarBackgroundAttrib</b></dt> 
<dd>sets the background attribute of the widget.</dd>
<dd>The parameter <b>attribute</b> is a curses attribute, e.g., A_BOLD.</dd></dl>
<dl> 
<dt><b>setCDKCalendarBackgroundColor</b></dt> 
<dd>sets the background color of the widget.</dd>
<dd>The parameter <b>color</b> is in the format of the Cdk format strings.</dd> 
 
<dd>See <b>cdk_display (3)</b>.</dd></dl>
<dl> 
<dt><b>setCDKCalendarBox</b></dt> 
<dd>sets whether the widget will be drawn with a box around it.</dd> 
<dt><b>setCDKCalendarBoxAttribute</b></dt> 
<dd>sets the attribute of the box.</dd> 
<dt><b>setCDKCalendarDate</b></dt> 
<dd>sets the calendar to the given date.</dd>
<dd>If the value of the <b>day</b>, <b>month</b>, or <b>year</b> parameters is -1 then the current day, month, or year is used to set the date.</dd></dl>
<dl> 
<dt><b>setCDKCalendarDayAttribute</b></dt> 
<dd>sets the attribute of the day in the calendar.</dd> 
<dt><b>setCDKCalendarDaysNames</b></dt> 
<dd>sets the names of the days of the week.</dd>
<dd>The parameter is a string listing the 2-character abbreviations for the days.</dd> 
 
<dd>The default value is</dd></dl>
<p>&quot;Su Mo Tu We Th Fr Sa&quot;</p>
<dl> 
 
<dd>&quot;Su&quot; (Sunday) is numbered zero internally, making it by default the first day of the week. Set the <b>weekBase</b> member of the widget to select a different day. For example, Monday would be 1, Tuesday 2, etc.</dd>
</dl>
<dl> 
<dt><b>setCDKCalendarHighlight</b></dt> 
<dd>sets the attribute of the highlight bar of the scrolling list portion of the widget.</dd> 
<dt><b>setCDKCalendarHorizontalChar</b></dt> 
<dd>sets the horizontal drawing character for the box to the given character.</dd> 
<dt><b>setCDKCalendarLLChar</b></dt> 
<dd>sets the lower left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKCalendarLRChar</b></dt> 
<dd>sets the lower right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKCalendarMarker</b></dt> 
<dd>allows the user to set a marker which will be displayed when the month is drawn.</dd>
<dd>The <b>marker</b> parameter is the attribute to use when drawing the marker. If more than one marker is set on a single day, then the day will blink with the original marker attribute.</dd></dl>
<dl> 
<dt><b>setCDKCalendarMonthAttribute</b></dt> 
<dd>sets the attribute of the month in the calendar.</dd> 
<dt><b>setCDKCalendarMonthsNames</b></dt> 
<dd>sets the names of the months of the year.</dd>
<dd>The parameter is a 13-element array (since indexing starts with 1).</dd> 
 
<dd>The default values are the English month names, e.g., &quot;January&quot;.</dd></dl>
<dl> 
<dt><b>setCDKCalendarPostProcess</b></dt> 
<dd>allows the user to have the widget call a function after the key has been applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about post-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKCalendarPreProcess</b></dt> 
<dd>allows the user to have the widget call a function after a key is hit and before the key is applied to the widget.</dd>
</dl> <ul> <li>The parameter <b>function</b> is the callback function.</li> <li>The parameter <b>data</b> points to data passed to the callback function.</li>
</ul> <dl> 
 
<dd>To learn more about pre-processing see <b><a href="/docs/linux/man/3-cdk_process/">cdk_process</a></b>(3).</dd>
</dl>
<dl> 
<dt><b>setCDKCalendarULChar</b></dt> 
<dd>sets the upper left hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKCalendarURChar</b></dt> 
<dd>sets the upper right hand corner of the widget's box to the given character.</dd> 
<dt><b>setCDKCalendarVerticalChar</b></dt> 
<dd>sets the vertical drawing character for the box to the given character.</dd> 
<dt><b>setCDKCalendarYearAttribute</b></dt> 
<dd>sets the attribute of the year in the calendar.</dd>
</dl> <h2>KEY BINDINGS</h2>
<p>When the widget is activated there are several default key bindings which will help the user enter or manipulate the information quickly. The following table outlines the keys and their actions for this widget.</p>

<table border="1" style="border-style: solid;"> <tr style="border-bottom-style: double;"> <td><b>Key</b></td> <td>Action</td> </tr> <tr> <td>Left Arrow</td> <td>Moves the cursor to the previous day.</td> </tr> <tr> <td>Right Arrow</td> <td>Moves the cursor to the next day.</td> </tr> <tr> <td>Up Arrow</td> <td>Moves the cursor to the next week.</td> </tr> <tr> <td>Down Arrow</td> <td>Moves the cursor to the previous week.</td> </tr> <tr> <td>t</td> <td>Sets the calendar to the current date.</td> </tr> <tr> <td>T</td> <td>Sets the calendar to the current date.</td> </tr> <tr> <td>n</td> <td>Advances the calendar one month ahead.</td> </tr> <tr> <td>N</td> <td>Advances the calendar six months ahead.</td> </tr> <tr> <td>p</td> <td>Advances the calendar one month back.</td> </tr> <tr> <td>P</td> <td>Advances the calendar six months back.</td> </tr> <tr> <td>-</td> <td>Advances the calendar one year ahead.</td> </tr> <tr> <td>+</td> <td>Advances the calendar one year back.</td> </tr> <tr> <td>Return</td> <td>Exits the widget and returns a value of <i>time_t</i> which represents the day selected at 1 second after midnight. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Tab</td> <td>Exits the widget and returns a value of <i>time_t</i> which represents the day selected at 1 second after midnight. This also sets the widget data <i>exitType</i> to <i>vNORMAL</i>.</td> </tr> <tr> <td>Escape</td> <td>Exits the widget and returns (time_)-1. This also sets the widget data <i>exitType</i> to <i>vESCAPE_HIT</i>.</td> </tr> <tr> <td>Ctrl-L</td> <td>Refreshes the screen.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cdk/">cdk</a></b>(3), <b><a href="/docs/linux/man/3-cdk_binding/">cdk_binding</a></b>(3), <b><a href="/docs/linux/man/3-cdk_display/">cdk_display</a></b>(3), <b><a href="/docs/linux/man/3-cdk_position/">cdk_position</a></b>(3), <b><a href="/docs/linux/man/3-cdk_screen/">cdk_screen</a></b>(3)</p>
