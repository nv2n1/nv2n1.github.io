---
title: "wmclockmon(1)"
name: "wmclockmon"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmclockmon/"
description: "wmclockmon – A dockapp to monitor hour, date and alarms"
---

<p>wmclockmon – A dockapp to monitor hour, date and alarms</p>

 <h2>SYNOPSIS</h2>
<pre><code>wmclockmon [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>wmclockmon</b> command.</p>
<p><b>WMClockMon</b> is a program to display a digital clock. It is a dockapp that is supported by X window managers such as Window Maker, AfterStep, BlackBox, and Enlightenment.</p>
<p>It displays time and date, an AM/PM indicator if wanted and an alarm indicator. It has an LCD look-alike user interface. The back-light may be turned on/off by clicking the mouse button 1 (left) over the application. When alarm raises, an alarm-mode will alert you by turning on and off back-light for 1 minute and running the configured command. This can be stopped (and restarted) by clicking the mouse button 3 (right) over the application. Clicking on AM or PM will toggle 12h/24h clock mode, and clicking on ALRM will toggle alarm mode (you should have alarms for that). If an alarm time has been set to <b>off</b> (see config file section) it will not be set back on. Updating the config will allow this.</p>
<p>By clicking on the background with the button 1 while holding down the control key, you can switch to internet time display (in beats) and the same action bring back to the local time. You can start directly with internet time (see the -it option).</p>
<p>Clicking with the mouse button 2 (middle) while holding down the control key, launches the configuration tool. If you don't hold the control key down, it cycles through the different styles.</p>
<p>Clicking with the mouse button 3 (right) while holding down the control key, launches the calendar tool.</p>
<p>Command-line options override the default configuration file options. But if a file is given at command-line (with the -f option), its options will override those given before.</p>
<p>Alarms can be added automatically with the included calendar (see below and wmclockmon-cal(1) for more information). Moreover the today's calendar can be displayed at startup or at 00:00. In that order, the <i>MessageCmd</i> option is used.</p>
<p> <br/> +-------------------------+-------------------------+ <br/> | no modifier | control key | <br/> +----------+-------------------------+-------------------------+ <br/> | Button 1 | action/backlight on-off | internet time | <br/> +----------+-------------------------+-------------------------+ <br/> | Button 2 | cycle style | configuration tool | <br/> +----------+-------------------------+-------------------------+ <br/> | Button 3 | blinking on/off | calendar tool | <br/> +----------+-------------------------+-------------------------+</p>

 <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-d, --display &lt;string&gt;</b></dt> 
<dd>Attempt to open a window on the named X display. In the absence of this option, the display specified by the <b>DISPLAY</b> environment variable is used.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>show help text and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>show program version and exit.</dd> 
<dt><b>-bl, --backlight</b></dt> 
<dd>turn on back-light.</dd> 
<dt><b>-lc, --light-color &lt;color&gt;</b></dt> 
<dd>back-light or LEDs color (rgb:6E/C6/3B is default for LCD looks, rgb:00/B0/EA is default for LED looks).</dd> 
<dt><b>-it, --internet-time</b></dt> 
<dd>start with internet time (in beats).</dd> 
<dt><b>-i, --interval &lt;number&gt;</b></dt> 
<dd>number of secs between updates (1 is default).</dd> 
<dt><b>-w, --windowed</b></dt> 
<dd>run the application in windowed mode.</dd> 
<dt><b>-bw, --broken-wm</b></dt> 
<dd>activate broken window manager fix.</dd> 
<dt><b>-a, --alarm &lt;HH:MM&gt;</b></dt> 
<dd>set alarm time to HH:MM (24h clock mode).</dd> 
<dt><b>-c, --alarm-cmd &lt;string&gt;</b></dt> 
<dd>command to launch when an alarm raises.</dd> 
<dt><b>-mc, --message-cmd &lt;string&gt;</b></dt> 
<dd>command to display messages when an alarm raises.</dd> 
<dt><b>-12, --h12</b></dt> 
<dd>12 hours clock mode (default is 24).</dd> 
<dt><b>-s, --style &lt;name&gt;</b></dt> 
<dd>style to use for display. If -sd is given, there is no need to give an extension since it is automatically given (<i>.mwcs</i>). Using this option to a <i>.mwcs</i> file automatically sets the styles directory if not already given. A subsequent use of -sd will overwrite it. Using another extension may give erroneous results.</dd> 
<dt><b>-sd, --style-dir &lt;directory&gt;</b></dt> 
<dd>set the directory where styles are stored.</dd> 
<dt><b>-nb, --no-blink</b></dt> 
<dd>disable blinking when alarm raises.</dd> 
<dt><b>-f, --cfgfile</b></dt> 
<dd>load configuration file.</dd> 
<dt><b>-nl, --no-locale</b></dt> 
<dd>don't use the current locale (use the C locale instead).</dd> 
<dt><b>-l, --label</b></dt> 
<dd>use a label instead of the current date (useful if you have multiple instances running different timezones).</dd> 
<dt><b>-sc, --show-cal</b></dt> 
<dd>show today's calendar/TODO list at startup/00:00.</dd> 
<dt><b>-ca, --cal-alrms</b></dt> 
<dd>load calendar alarms for today.   </dd>
</dl> <h2>FILES</h2>
<p><b>wmclockmon</b> uses one default file : ~/.wmclockmonrc. Empty lines or lines beginning with a # are ignored. Entries are summarized below (default value in parenthesis). Booleans can be either 1/0, true/false, yes/no or on/off, case insensitive. A sample file is given in the source package.</p>
<dl> 
<dt><b>Backlight =</b></dt> 
<dd>Boolean (off).</dd> 
<dt><b>Color =</b></dt> 
<dd>String (#6EC63B for LCD looks, #00B0EA for LED looks).</dd> 
<dt><b>Alarm =</b></dt> 
<dd>String (noting). You can have several <b>Alarm</b> entries. An entry is in the form of [bool@]HH:MM[-D][.M], with bool representing the alarm status (on or off), HH:MM the hours and minutes of alarm, D the number of the day it should happen and M is the message that should be displayed when this alarm raises. The bool, the D and the M values are optionals (the boolean defaults to on, no day value means 'every day' and the message is optional). @, - and . are the separators between the each of them and the time (or the day, for the message). The alarm time HAVE to be in 24h mode and with 2 digits for hours and 2 for minutes (no spaces). The day value, if given, should be between 1 and 7. Time and day values are used with strftime (%H:%M and %u). For more examples, see samples files in package...</dd> 
<dt><b>Command =</b></dt> 
<dd>String (nothing). Command that is executed once an alarm raises (eg: ogg123 -d esd -q /home/thomas/documents/sons/alarme.ogg).</dd> 
<dt><b>MessageCmd =</b></dt> 
<dd>String (nothing). Command that is executed with the MESSAGE part of the alarm that is raised as argument.</dd> 
<dt><b>Blink =</b></dt> 
<dd>Boolean (yes).</dd> 
<dt><b>H12 =</b></dt> 
<dd>Boolean (false). Set 12h/24h clock mode.</dd> 
<dt><b>Locale =</b></dt> 
<dd>Boolean (yes). Use your current locale or not (use C locale instead).</dd> 
<dt><b>Style =</b></dt> 
<dd>String (nothing).</dd> 
<dt><b>StyleDir =</b></dt> 
<dd>String (nothing). Directory where styles are stored.</dd> 
<dt><b>TimeMode =</b></dt> 
<dd>Integer (0: normal clock, 1: internet time, 2: binary clock).</dd> 
<dt><b>ShowCal =</b></dt> 
<dd>Boolean (No). Show today's calendar at startup/00:00.</dd> 
<dt><b>CalAlrms =</b></dt> 
<dd>Boolean (Off). Load calendar's alarms for today. <p>Calendar files can be unique (for a particular day), yearly or monthly. For a day, all calendar files are used (if they exist).</p>   </dd>
</dl> <h2>STYLES</h2>
<p>Building a new style is quite easy. A style is composed of 4 description files and several pixmaps files : a main style file, a parts style file, a letters style file and a internet time style file. Each of them contains several variables and their associated values. If only the main style file have its extension fixed to <i>.mwcs</i>, the others can have whatever name you want but using those given is useful for understanding :)</p>
 <h3>MAIN STYLE FILE (.mwcs)</h3>
<dl> 
<dt><b>PartsStyle =</b></dt> 
<dd>file where parts style is described.</dd> 
<dt><b>LettersStyle =</b></dt> 
<dd>file where letters style is described.</dd> 
<dt><b>ITimeStyle =</b></dt> 
<dd>file where internet time style is described.</dd> 
<dt><b>BacklightOn =</b></dt> 
<dd>background pixmap for backlight on display (58x58).</dd> 
<dt><b>BacklightOff =</b></dt> 
<dd>background pixmap for backlight off display (58x58).</dd> 
<dt><b>NbColors =</b></dt> 
<dd>number of shadow colors.</dd>
</dl>
<p><b>Hours_PosX =</b> <br/> <b>Hours_PosY =</b> <br/>
</p>
<p>hours position in pixels in the background pixmaps.</p>
<dl> 
<dt><b>Hours_Big =</b></dt> 
<dd>hours displayed in big (boolean).</dd>
</dl>
<p><b>Minutes_PosX =</b> <br/> <b>Minutes_PosY =</b> <br/> <b>Minutes_Big =</b> <br/>
</p>
<p>same as for hours.</p>
<p><b>Seconds_PosX =</b> <br/> <b>Seconds_PosY =</b> <br/> <b>Seconds_Big =</b> <br/>
</p>
<p>same as for hours.</p>
<dl> 
<dt><b>Seconds_Colon =</b></dt> 
<dd>seconds are a blinking colon.</dd>
</dl>
<p><b>AM_PosX =</b> <br/> <b>AM_PosY =</b> <br/>
</p>
<p>same as for hours.</p>
<p><b>PM_PosX =</b> <br/> <b>PM_PosY =</b> <br/>
</p>
<p>same as for hours.</p>
<p><b>ALRM_PosX =</b> <br/> <b>ALRM_PosY =</b> <br/>
</p>
<p>same as for hours.</p>
<p><b>Weekday_PosX =</b> <br/> <b>Weekday_PosY =</b> <br/>
</p>
<p>same as for hours.</p>
<p><b>Day_PosX =</b> <br/> <b>Day_PosY =</b> <br/>
</p>
<p>same as for hours.</p>
<p><b>Month_PosX =</b> <br/> <b>Month_PosY =</b> <br/>
</p>
<p>same as for hours.</p>
 <h3>PARTS STYLE FILE (.pwcs)</h3>
<dl> 
<dt><b>Parts =</b></dt> 
<dd>pixmaps for parts of graphics (big and small digits, graphs, AM/PM/ALRM).</dd> 
<dt><b>BDigitHeight =</b></dt> 
<dd>big digits height in pixels.</dd> 
<dt><b>BDigitWidth =</b></dt> 
<dd>big digits width in pixels.</dd>
</dl>
<p><b>SDigitHeight =</b> <br/> <b>SDigitWidth =</b> <br/>
</p>
<p>same as for big digits but for small digits.</p>
 <h3>LETTERS STYLE FILE (.lwcs)</h3>
<dl> 
<dt><b>Letters =</b></dt> 
<dd>pixmap for letters.</dd>
</dl>
<p><b>LetterHeight =</b> <br/> <b>LetterWidth =</b> <br/>
</p>
<p>same as for big and small digits.</p>
 <h3>INTERNET TIME STYLE FILE (.iwcs)</h3>
<dl> 
<dt><b>IBacklightOn =</b></dt> 
<dd>background pixmap for backlight on internet time display.</dd> 
<dt><b>IBacklightOff =</b></dt> 
<dd>same as above for backlight off.</dd>
</dl>
<p><b>Beats_PosX =</b> <br/> <b>Beats_PosY =</b> <br/> <b>Beats_Big =</b> <br/>
</p>
<p>as usual, same as for hours.</p>
<p><b>10thOB_PosX =</b> <br/> <b>10thOB_PosY =</b> <br/> <b>10thOB_Big =</b></p>
<p>same as above for tenths of beat.</p>
<dl> 
<dt><b>10thOB_Display =</b></dt> 
<dd>display or not tenths of beat (boolean).</dd>
</dl>
<p><b>Graph_PosX =</b> <br/> <b>Graph_PosY =</b> <br/> <b>Graph_Display =</b> <br/>
</p>
<p>same as for tenths of beat.</p>
 <h3>BINARY CLOCK STYLE FILE (.bwcs)</h3>
<dl> 
<dt><b>BBacklightOn =</b></dt> 
<dd>background pixmap for backlight on binary clock display.</dd> 
<dt><b>BBacklightOff =</b></dt> 
<dd>same as above for backlight off.</dd>
</dl>
<p><b>Bin_HX =</b> <br/> <b>Bin_HY =</b></p>
<p>hours bits start position (most significant bits first).</p>
<p><b>Bin_MX =</b> <br/> <b>Bin_MY =</b></p>
<p>minutes bits start position (most significant bits first).</p>
<p><b>Bin_SX =</b> <br/> <b>Bin_SY =</b></p>
<p>seconds bits start position (most significant bits first).</p>
<p><b>Bin_ZX =</b> <br/> <b>Bin_ZY =</b></p>
<p>size of time bits squares.</p>
<p><b>Bin_WX =</b> <br/> <b>Bin_WY =</b></p>
<p>week day bits start position (most significant bits first).</p>
<p><b>Bin_DX =</b> <br/> <b>Bin_DY =</b></p>
<p>month day bits start position (most significant bits first).</p>
<p><b>Bin_OX =</b> <br/> <b>Bin_OY =</b></p>
<p>month bits start position (most significant bits first).</p>
<p><b>Bin_IX =</b> <br/> <b>Bin_IY =</b></p>
<p>size of date bits squares. <b>Specifying -1 for Bin_IX disable date displaying and other date specs are not needed.</b></p>
<p><b>Bin_D1X =</b> <br/> <b>Bin_D1Y =</b></p>
<p>space between 2 bits of the same number for the time.</p>
<p><b>Bin_D2X =</b> <br/> <b>Bin_D2Y =</b></p>
<p>space between 2 binary numbers of the same time part.</p>
<p><b>Bin_D3X =</b> <br/> <b>Bin_D3Y =</b></p>
<p>space between 2 bits of the same number for the date.</p>
<p><b>Bin_D4X =</b> <br/> <b>Bin_D4Y =</b></p>
<p>space between 2 binary numbers of the same date part.</p>

 <h2>SEE ALSO</h2>
<p>wmclockmon-config(1), wmclockmon-cal(1)</p>

 <h2>AUTHOR</h2>
<p>WMClockMon was assembled by Thomas Nemeth &lt;tnemeth@free.fr&gt;. It is largely based on WMMemMon and WMCPULoad by Seiichi SATO &lt;ssato@sh.rim.or.jp&gt; and WMMemLoad by Mark Staggs &lt;me@markstaggs.net&gt;.</p>
