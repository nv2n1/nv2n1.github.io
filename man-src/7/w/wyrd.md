---
title: "wyrd(7)"
name: "wyrd"
section: "7"
letter: "w"
url: "/docs/linux/man/7-wyrd/"
description: "wyrd – the user manual for wyrd(1), an ncurses interface to remind(1)."
---

<p>wyrd - the user manual for wyrd(1), an ncurses interface to remind(1).</p> <h2>Synopsis</h2>
<p>Wyrd User Manual</p><p>Paul J. Pelzl</p><p>"Because you're tired of waiting for your bloated calendar program to start up."</p><h2>Documentation</h2>
<pre><b>1 Introduction</b>

</pre>
<p>Wyrd is a text-based front-end to <a href="https://dianne.skoll.ca/projects/remind">Remind</a> , a sophisticated calendar and alarm program. Wyrd serves two purposes:</p>
<p>1) It displays reminders in a scrollable timetable view suitable for visualizing your calendar at a glance. <br/> 2) It makes creating and editing reminders fast and easy. However, Wyrd does not hide Remind's textfile programmability, for this is what makes Remind a truly powerful calendaring system.</p>
<p>Wyrd also requires only a fraction of the resources of most calendar programs available today.</p>
<pre><b>2 Installation</b>

</pre><p>This section describes how to install Wyrd by compiling from source. Wyrd has been packaged for a number of popular Linux/Unix variants, so you may be able to save yourself some time by installing from a package provided by your OS distribution.</p><p>Wyrd is designed to be portable to most Unix-like operating systems, including GNU/Linux, *BSD, and Mac OS X. Before installing Wyrd, your system must have the following software installed:</p>
<p>• <a href="https://ocaml.org/">OCaml</a> <br/> &gt;= 4.08 <br/> • the <a href="https://invisible-island.net/ncurses/">ncurses library</a> <br/> (and development headers) <br/> • <a href="https://github.com/mbacarella/curses">OCaml Curses</a></p>
<p>• <a href="https://dianne.skoll.ca/projects/remind/">Remind</a> <br/> &gt;= 4.0.0 <br/> • <a href="https://www.gnu.org/software/make/">GNU make</a></p>
<p>• the Unix pager application, less</p>
<p>After installing the OCaml compiler, Wyrd may be compiled and installed through any of the following 3 methods:</p>
<pre><b>2.1 Method 1: GNU make and OCaml findlib</b>

</pre><p>1) Install the OCaml findlib package for your operating system: https://repology.org/project/findlib/related
<br/>
2) Install the OCaml curses package for your operating system: https://repology.org/project/ocaml:curses/versions
<br/>
3) Execute the following commands at the root of the source tree:</p>
<pre>   export PREFIX=/usr
   make
   make install
</pre>
<p>On the BSDs, GNU make is usually available under the name gmake instead of make.</p>
<pre><b>2.2 Method 2: Dune</b>

</pre><p>1) Install the Dune package for your operating system: https://repology.org/project/dune/versions
<br/>
2) Install the OCaml curses package for your operating system: https://repology.org/project/ocaml:curses/versions
<br/>
3) Execute the following commands at the root of the source tree:</p>
<pre>   export WYRD_SYSCONFDIR=/etc
   dune build --release
   dune install --prefix=/usr --sections=bin
</pre>

<pre><b>2.3 Method 3: OPAM</b>

</pre><p>1) Install the OPAM package for your operating system: https://opam.ocaml.org/doc/Install.html
<br/>
2) Execute the following commands at the root of the source tree:</p>
<pre>   opam init -c ocaml-system -n
   opam install -y ./wyrd.opam
</pre>
<p>3) Wyrd may then be started with this command:</p>

<pre>   opam exec wyrd
</pre>

<pre><b>3 Quick Start</b>

</pre><p>This section describes how to use Wyrd in its default configuration. After familiarizing yourself with the basic operations as outlined in this section, you may wish to consult the <i>Configuration File</i> documentation to see how Wyrd can be configured to better fit your needs.</p><pre><b>4 Overview</b>

</pre><p>Before attempting to use Wyrd, learn how to use Remind. Wyrd makes no attempt to hide the details of Remind programming from the user. Aside from reading the Remind manpage, you may get some useful pointers by reading <a href="https://www.43folders.com/2005/02/24/guest-mike-harris-looks-at-remind">Mike Harris's article on 43 Folders</a> , <a href="https://www.linuxjournal.com/article/3529">Dianne Skoll's writeup on Linux Journal</a> , or <a href="https://dianne.skoll.ca/wiki/Remind">the Remind Wiki</a></p><p>You can launch Wyrd using the default reminder file by executing wyrd. If desired, a different reminder file (or reminder directory) may be selected by executing wyrd &lt;filename&gt;.</p>
<p>At the top of the window is a short (incomplete) list of keybindings.</p>
<p>The left window displays a scrollable timetable view, with reminders highlighted in various colors. If the DURATION specifier is used for a reminder, the highlighted area is rendered with an appropriate size. Overlapping reminders are rendered using one of four different indentation levels so that all reminders are at least partially visible. If the current time is visible in this window, it is highlighted in red.</p>
<p>The upper right window displays a month calendar, with the color of each day representing the number of reminders it contains. The colors range across shades of white to blue to magenta as the number of reminders increases. The selected date is highlighted in cyan; if the current date is visible, it is highlighted in red.</p>
<p>The lower right window displays a list of the untimed reminders falling on the selected date.</p>
<p>The bottom window displays the full text of the MSG for the reminder or reminders that are currently selected.</p>
<pre><b>5 Navigation</b>

</pre>

<table> <tr style="border-bottom-style: solid;"> <td></td> </tr> <tr style="border-bottom-style: solid;"> <td>Action</td> <td>Keypress</td> </tr> <tr> <td>scroll up and down the schedule</td> <td>&lt;up&gt;, &lt;down&gt; or k, j</td> </tr> <tr> <td>jump back or forward by a day</td> <td>&lt;pageup&gt;, &lt;pagedown&gt; or 4, 6 or &lt;, &gt; or H, L</td> </tr> <tr> <td>jump back or forward by a week</td> <td>8, 2 or [, ] or K, J</td> </tr> <tr> <td>jump back or forward by a month</td> <td>{, }</td> </tr> <tr> <td>jump to current date and time</td> <td>&lt;home&gt;</td> </tr> <tr> <td>jump to the next reminder</td> <td>&lt;tab&gt;</td> </tr> <tr> <td>switch between schedule and untimed reminders window</td> <td>&lt;left&gt;, &lt;right&gt; or h, l</td> </tr> <tr> <td>zoom in on the schedule</td> <td>z</td> </tr> <tr style="border-bottom-style: solid;"> <td>scroll the description window up and down</td> <td>d, D</td> </tr>
</table>

<p>Notice that if you have a numeric keypad, the {4, 6, 8, 2} keys will let you move directionally in the month calendar view at the upper-right of the screen. Similarly, {H, J, K, L} will cause directional calendar movement using the standard mapping from <a href="/docs/linux/man/1-vi/">vi</a>(1).</p>
<p>In addition to the hotkeys provided above, Wyrd lets you jump immediately to a desired date by pressing 'g', entering in a date specifier, and then pressing &lt;return&gt;. Any of the following date specifiers may be used:</p>
<p>• 8 digits representing year, month, and day: YYYYMMDD <br/> • 4 digits representing month and day (of current year): MMDD <br/> • 2 digits representing day (of current month and year): DD</p>
<p>(The date specifier format may be changed to DDMMYYYY; consult the section on <i>Configuration Variables</i>.)</p>
<pre><b>6 Editing Reminders</b>

</pre><p>Note: By default, Wyrd is configured to modify your reminder files using the text editor specified by the $EDITOR environment variable. (This configuration has been tested successfully with a number of common settings for $EDITOR, including 'vim', 'emacs', and 'nano'.) If you wish to use a different editor, see <i>Configuration File</i>.</p><p>If you select a timeslot in the schedule view, then hit 't', you will begin creating a new timed reminder. Wyrd will open up your reminder file in your favorite editor and move the cursor to the end of the file, where a new reminder template has been created. The template has the selected date and time filled in, so in many cases you will only need to fill in a MSG value.</p>
<p>Similarly, hitting 'u' will begin creating an untimed reminder. 'w' will create a weekly timed reminder, and 'W' will create a weekly untimed reminder; 'm' will create a monthly timed reminder, and 'M' will create a monthly untimed reminder.</p>
<p>The keys 'T' and 'U' also create timed and untimed reminders (respectively), but first will provide a selection dialog for you to choose which reminder file you want to add this reminder to. The set of reminder files is determined by scanning the INCLUDE lines in your default reminder file. (If you use a reminder directory, then all *.rem files in that directory will be available along with all INCLUDEd files.)</p>
<p>If you select a reminder (either timed or untimed) and hit &lt;return&gt;, you will begin editing that reminder. Wyrd will open up the appropriate reminders file in your editor and move the cursor to the corresponding REM line.</p>
<p>If you select a timeslot that contains multiple overlapping reminders, Wyrd will provide a dialog that allows you to select the desired reminder.</p>
<p>If you hit &lt;enter&gt; on a blank timeslot, Wyrd will begin creating a new timed or untimed reminder (depending on whether the timed or the untimed window is selected).</p>
<p>Finally, pressing 'e' will open the reminder file in your editor without attempting to select any particular reminder.</p>
<pre><b>7 Quick Reminders</b>

</pre><p>Wyrd offers an additional mode for entering simple reminders quickly. Press 'q', and you will be prompted for an event description. Simply enter a description for the event using natural language, then press &lt;return&gt;. Examples:</p><p>• meeting with Bob tomorrow at 11 <br/> • drop off package at 3pm <br/> • Wednesday 10am-11:30 go grocery shopping <br/> • Board game night 20:15 next Fri <br/> • 7/4 independence day <br/> • 7/4/2007 independence day (next year) <br/> • independence day (next year) on 2007-07-04</p>
<p>If your event description can be understood, Wyrd will immediately create the reminder and scroll the display to its location.</p>
<p>Currently the quick reminder mode tends to favor USA English conventions, as generalizing the natural language parser would require some work.</p>
<p>Wyrd also allows you to use the &quot;quick reminder&quot; syntax to create new reminders from the command line, using the -a or --add options. For example,</p>

<pre>   wyrd --add &quot;dinner with neighbors tomorrow at 7pm&quot;
</pre>
<p>would create a new reminder for tomorrow evening. When used in this mode, Wyrd exits silently with error code 0 if the reminder was successfully created. If the reminder could not be created (e.g. if the reminder syntax could not be parsed), Wyrd prints an error message and exits with a nonzero error code.</p>
<pre><b>8 Cutting and Pasting Reminders</b>

</pre><p>Reminders can be easily duplicated or rescheduled through the use of Wyrd's cutting and pasting features.</p><p>Selecting a reminder and pressing 'X' will cut that reminder: the corresponding REM line is deleted from your reminders file, and the reminder is copied to Wyrd's clipboard. To copy a reminder without deleting it, use 'y' instead.</p>
<p>To paste a reminder from the clipboard back into your schedule, just move the cursor to the desired date/time and press 'p'. Wyrd will append a new REM line to the end of your reminders file, and open the file with your editor. The REM line will be configured to trigger on the selected date. If the copied reminder was timed, then the pasted reminder will be set to trigger at the selected time using the original DURATION setting. (Additional Remind settings such as delta and tdelta are not preserved by copy-and-paste.)</p>
<p>If you wish to paste a reminder into a non-default reminders file, use 'P'. This will spawn a selection dialog where you can choose the file that will hold the new reminder.</p>
<p><b>WARNING</b>: Cutting a reminder will delete only the single REM command responsible for triggering it. If you are using more complicated Remind scripting techniques to generate a particular reminder, then the cut operation may not do what you want.</p>
<pre><b>9 Viewing Reminders</b>

</pre><p>Aside from viewing reminders as they fall in the schedule, you can press 'r' to view all reminders triggered on the selected date in a <a href="/docs/linux/man/1-less/">less</a>(1) window. Similarly, 'R' will view all reminders triggered on or after the selected date (all non-expired reminders are triggered).</p><p>If you want to get a more global view of your schedule, Wyrd will also let you view Remind's formatted calendar output in a <a href="/docs/linux/man/1-less/">less</a>(1) window. Pressing 'c' will view a one-week calendar that contains the selected date, while pressing 'C' will view a one-month calendar containing the selected date.</p>
<pre><b>10 Searching for Reminders</b>

</pre><p>Wyrd allows you to search for reminders with MSG values that match a search string. Press '/' to start entering a (case insensitive) regular expression. After the expression has been entered, press &lt;return&gt; and Wyrd will locate the next reminder that matches the regexp. Press 'n' to repeat the same search. Entry of a search string may be cancelled with &lt;esc&gt; or Ctrl-g.</p><p>The regular expression syntax is Emacs-compatible.</p>
<p>Note: Sorry, there is no &quot;search backward&quot; function. The search function requires the use of &quot;remind -n&quot;, which operates only forward in time. For the same reason, there is a command to jump forward to the next reminder, but no command to jump backward to the previous reminder.</p>
<pre><b>11 Other Commands</b>

</pre><p>A list of all keybindings may be viewed by pressing '?'. You can exit Wyrd by pressing 'Q'. If the screen is corrupted for some reason, hit 'Ctrl-L' to refresh the display.</p><pre><b>12 Alarm Strategies</b>

</pre><p>You may wish to generate some sort of alarm when a reminder is triggered. Wyrd does not offer any special alarm functionality, because Remind can handle the job already. Check the Remind manpage and consider how the -k option could be used to generate alarms with the aid of external programs. For example, the following command will generate a popup window using <a href="/docs/linux/man/1-gxmessage/">gxmessage</a>(1) whenever a timed reminder is triggered:</p>
<pre>   remind -z -k'gxmessage -title &quot;reminder&quot; %s &amp;' ~/.reminders &amp;
</pre>
<p>(A sensible way to start this alarm command is to place it in ~/.xinitrc so that it launches when the X server is started.)</p>
<p>If you want some advance warning (say, 15 minutes), you can cause Remind to trigger early by setting a tdelta in the AT clause:</p>

<pre>   REM Nov 27 2005 AT 14:30 +15 MSG Do something
</pre>
<p>Alternatively, if you want to generate alarms only for specific reminders, consider using Remind's RUN command. This process could be easily automated by using the templateN configuration variables described in <i>Configuration File</i>.</p>
<pre><b>13 Miscellaneous</b>

</pre><p>Remind's TAG specifier may be used to cause Wyrd to give special treatment to certain reminders. If a reminder line includes the clause &quot;TAG noweight&quot;, then Wyrd will not give that reminder any weight when determining the &quot;busy level&quot; colorations applied to the month calendar. If a reminder line includes the clause &quot;TAG nodisplay&quot;, then Wyrd will neither display that reminder nor give it any weight when determining the month calendar colorations. The tag parameters are case insensitive.</p><p><b>WARNING</b>: These tag parameters are not guaranteed to interact well with other Remind front-ends such as tkremind.</p>
<pre><b>14 Usage Tips</b>

</pre><p>Wyrd fills in sensible defaults for the fields of a REM statement, but you will inevitably need to make some small edits to achieve the behavior you want. If you use Vim, you can make your life easier by installing the Vim-Latex Suite and then modifying your ~/.wyrdrc to use REM templates like this (without the line break indicated by backslash):</p>
<pre>   set timed_template=&quot;REM %monname% %mday% %year% &lt;++&gt;AT %hour%:%min%&lt;++&gt; \
      DURATION 1:00&lt;++&gt; MSG %\&quot;&lt;++&gt;%\&quot; %b&quot;
   set untimed_template=&quot;REM %monname% %mday% %year% &lt;++&gt;MSG %\&quot;&lt;++&gt;%\&quot; %b&quot;
</pre>
<p>With this change, hitting Ctrl-J inside Vim (in insert mode) will cause your cursor to jump directly to the &lt;++&gt; markers, enabling you to quickly add any desired Remind delta and message parameters.</p>
<p>There is a <a href="https://dianne.skoll.ca/wiki/Wyrd">page on Wyrd</a> <br/> in the Remind Wiki. This is a good place to look for other usage tips.</p>
<pre><b>15 Licensing</b>

</pre><p>SPDX-License-Identifier: GPL-2.0-only</p><p>Wyrd is Free Software; you can redistribute it and/or modify it under the terms of the GNU General Public License (GPL), Version 2, as published by the Free Software Foundation. You should have received a copy of the GPL along with this program, in the file 'COPYING'.</p>
<pre><b>16 Acknowledgments</b>

</pre><p>Thanks, of course, to Dianne Skoll for writing such a powerful reminder system.</p><p>Thanks also to Nicolas George, who wrote the OCaml curses bindings used within Wyrd.</p>
<pre><b>17 Contact info</b>

</pre>
<p>Wyrd website: https://gitlab.com/wyrd-calendar/wyrd</p>
<pre><b>18 Miscellaneous</b>

</pre><p>&quot;Wyrd is a concept in ancient Anglo-saxon and Nordic cultures roughly corresponding to fate or personal destiny.&quot; -- Wikipedia</p><pre>
<b>See Also</b>

</pre><p>wyrd(1), wyrdrc(5), remind(1)</p><pre><b>Author</b>

</pre><p>This manpage is written by Paul J. Pelzl &lt;pelzlpj@gmail.com&gt;.</p>
