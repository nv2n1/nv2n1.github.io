---
title: "urclock(1)"
name: "urclock"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urclock/"
description: "urclock – (oUR CLOCK) clock and appointment reminder for X11"
---

<p>urclock -- (oUR CLOCK) clock and appointment reminder for X11</p> <h2>SYNOPSIS</h2>
<pre><code>   urclock [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>urclock</b> -- version <b>9.31</b> -- is an analog clock for X intended as an <i><a href="/docs/linux/man/1-xclock/">xclock</a></i>(1) replacement that conserves memory and has extra features: <b>urclock</b> enters reverse video if there is mail waiting; an appointment reminder is also builtin.</p> <h3>OPTIONS</h3>
<p>The options supported by <b>urclock</b>:</p>
<dl> 
<dt><b>-display</b> <i>displayname</i></dt> 
<dd>Attempt to open a window on the named X display. In the absence of this option, the display specified by the &quot;DISPLAY&quot; environment variable is used.</dd> 
<dt><b>-geometry</b> <i>geom</i></dt> 
<dd>Create the window with the specified X window geometry [default &quot;80x80&quot;].</dd> 
<dt><b>-bg</b> <i>color</i></dt> 
<dd>Window background color [default &quot;white&quot;].</dd> 
<dt><b>-fg</b> <i>color</i></dt> 
<dd>Window foreground color [default &quot;black&quot;].</dd> 
<dt><b>-fn</b> <i>fontname</i></dt> 
<dd>Select font used for reminders [default &quot;7x14&quot;].</dd> 
<dt><b>-nodate</b></dt> 
<dd>Do not display today's date on the face of the clock.</dd> 
<dt><b>-iconic</b></dt> 
<dd>Start iconified, if supported by the window manager.</dd> 
<dt><b>-adjust</b> <i>ddhhmm</i></dt> 
<dd>Adjust the clock by +/- <i>ddhhmm</i> (<i>dd</i> = days, <i>hh</i> = hours, <i>mm</i> = minutes) to fix an incorrect clock without being root or for working in another time-zone.</dd> 
<dt><b>-update</b> <i>n</i></dt> 
<dd>Update clock face every <i>n</i> seconds [default 30]. If <i>n</i>=1, a seconds hand is displayed.</dd> 
<dt><b>-mail</b> <i>n</i></dt> 
<dd>Check for new mail every <i>n</i> seconds [default 60]. The actual interval is a multiple of the clock update interval.</dd> 
<dt><b>-mailfile</b> <i>mailfile</i></dt> 
<dd>Override environmental variable &quot;MAIL&quot; with <i>mailfile</i> as location for mail.</dd> 
<dt><b>-mailspawn</b> <i>cmd</i></dt> 
<dd>Execute <i>cmd</i> when the face of the clock is clicked by the mouse button.</dd> 
<dt><b>#</b><i>geom</i></dt> 
<dd>Specify the preferred icon window size [default &quot;65x65&quot;].</dd>
</dl>
<p>Some of these options may not be available based on how urclock was compiled. Run <b>urclock -help</b> to determine which features are available.</p> <h2>X RESOURCES</h2>
<p>No X resources are used -- only command-line options.</p> <h2>TITLES AND ICONS</h2>
<p>The window and icon titles are set to the day of the week and the date. The date is also displayed on the lower half of the clock unless the <b>-nodate</b> option is specified. The icon window is &quot;active&quot; and will show the time, if supported by the window manager.</p> <h2>REMINDERS</h2>
<p>The <b>~/.rclock</b> file (note: <i>not</i> <b>~/.urclock</b>) lists the messages to display and/or the programs to run at specified times and dates. At the specified time, <b>urclock</b> will pop-up a window in the center of the screen to display the message or will simply run the scheduled program. <b>urclock</b> will read the <b>~/.rclock</b> file at startup, and every 10 minutes (to look for changes) and after a message window has been dismissed (to find the next appointment).</p>
<p>An entry in <b>~/.rclock</b> may be one of two formats (blank and comment lines will be ignored):</p>
<p><b>hh:mm [dd] MM/DD/YY message[; program]</b></p>
<p>or</p>
<p><b>[hh:mm [dd] MM/DD/YY [message]]; program</b></p>
<p><b>hh</b> - hour (0-23; * = current)</p>
<p><b>mm</b> - minute (0-59; * = 0)</p>
<p><b>dd</b> - days-of-week (some/all/none of umtwrfs; * = all)</p>
<p><b>MM</b> - month (1-12; * = current)</p>
<p><b>DD</b> - day of month (1-31; * = current)</p>
<p><b>YY</b> - year (0-99 or 1900-????; * = current)</p>
<p><b>message</b> - message to display</p>
<p><b>program</b> - program to execute</p>
<p>The days-of-the-week use the following abbreviations: <b>u</b>=Sunday, <b>m</b>=Monday, <b>t</b>=Tuesday, <b>w</b>=Wednesday, <b>r</b>=Thursday, <b>f</b>=Friday, <b>s</b>=Saturday, <b>*</b>=all.</p>
<p>If <b>message</b> is empty and <b>program</b> has been specified, it is executed without a dialog box. If time/date are also not specified, <b>program</b> is executed on start-up. Note <b>message</b> may contain escape values (\n: newline, \;: semicolon).</p>
<p>Here's a silly example file that shows some of the permissible constructs:</p>

<pre>   # ~/.rclock - My appointment file
   # startup functions
   ; xsetroot -solid Black &amp;
   # cron functions
   10:00; xsetroot -solid Grey25 &amp;
   14:00; xsetroot -solid Grey75 &amp;
   # daily/weekly reminders
   08:15 mtwrf *      Good Morning!\\nRead News?; urxvt -e News
   12:00 mtwrf *      Lunch Time!
   17:00 mtwrf *      Go Home
   23:00 mtwrf *      Still Here? Go to bed
   08:10 twrf  *      Did you do your time card yesterday?
   15:00 f     *      Friday, do your time card early!
   16:00 mtwr  *      Do your time card
   16:30 mtwrf *      Did you do your time card?
   *:00  us    *      It's the weekend, why are you here?
   8:15  f     */13/* Friday the 13th! Careful!
   8:15  *     4/1/*  fkrkrmfismsmkd...dkdfk
   8:16  *     4/1/*  April Fools!
   # birthdays/anniversaries
   16:00    05/21/*   Pam's Birthday (next week)
   16:00    05/24/*   Pam's Birthday (in a few days)
   # once-of appointments
   08:30    03/15/94    Dentist appointment
   08:30    03/15/1999  Dentist appointment
   08:30    03/15/2004  Dentist appointment
</pre> <h2>ENVIRONMENT</h2>
<p><b>urclock</b> uses the environment variable <b>MAIL</b> to determine the location of the user's mail spool file unless the <b>-mailfile</b> option is specified.</p> <h2>BUGS</h2>
<p><b>urclock</b> is not very smart about dealing with errors encountered while reading the <b>~/.rclock</b> file. Each reminder must be a single line not exceeding 255 characters. Reminder windows are sometimes not redrawn (left blank) when raised or uncovered.</p> <h2>HISTORY</h2>
<p>When &quot;unicodifying&quot; rxvt to urxvt-unicode, other programs than rxvt were dropped, as they would be identical to their rxvt counterparts, and therefore could still be installed independently by installing rxvt.</p>
<p>Since distributions have started dropping rxvt (and thus rclock), the rclock program has been added to the rxvt-unicode package under the name urclock. It should be functionally identical to rxvt's rclock program, including using the same configuration file name.</p> <h2>AUTHORS</h2>
<p>Rob Nation &lt;nation@rocket.sanders.lockheed.com&gt;</p>
<p>Modifications by mj olesen &lt;olesen@me.QueensU.CA&gt;</p>
<p>Modifications by Marc A. Lehmann &lt;urclock@schmorp.de&gt;</p>
<p>Modifications by Emanuele Giaquinta &lt;emanuele.giaquinta@gmail.com&gt;</p>
<p>Currently maintained as part of the rxvt-unicode package.</p>
