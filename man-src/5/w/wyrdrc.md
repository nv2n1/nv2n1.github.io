---
title: "wyrdrc(5)"
name: "wyrdrc"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wyrdrc/"
description: "wyrdrc – the configuration textfile for the wyrd(1) console calendar application."
---

<p>wyrdrc - the configuration textfile for the wyrd(1) console calendar application.</p> <h2>Synopsis</h2>
<p>Wyrd Configuration File</p><p>Wyrd reads a run-configuration textfile (generally /etc/wyrdrc or /usr/local/etc/wyrdrc) to determine key bindings, color schemes, and many other settings. You can create a personalized configuration file in $HOME/.wyrdrc, and select settings that match your usage patterns. The recommended procedure is to "include" the wyrdrc file provided with Wyrd (see Including Other Rcfiles), and add or remove settings as desired.</p><h2>Documentation</h2>
<pre><b>1 wyrdrc Syntax</b>

</pre>
<p>You may notice that the wyrdrc syntax is similar to the syntax used in the configuration file for the Mutt email client (muttrc).</p>
<p>Within the wyrdrc file, strings should be enclosed in double quotes (&quot;). A double quote character inside a string may be represented by \&quot;. The backslash character must be represented by doubling it ( \\ ).</p>
<pre><b>2 Including Other Rcfiles</b>

</pre><p>Syntax: include filename_string</p><p>This syntax can be used to include one run-configuration file within another. This command could be used to load the default wyrdrc file (probably found in /etc/wyrdrc or /usr/local/etc/wyrdrc) within your personalized rcfile, ~/.wyrdrc. The filename string should be enclosed in quotes.</p>
<pre><b>3 Setting Configuration Variables</b>

</pre><p>Syntax: set variable=value_string</p><p>A number of configuration variables can be set using this syntax; check the <i>Configuration Variables</i> description to see a list. The variables are unquoted, but the values should be quoted strings.</p>
<pre><b>4 Creating Key Bindings</b>

</pre><p>Syntax: bind key_identifier operation</p><p>This command will bind a keypress to execute a calendar operation. The various operations, which should not be enclosed in quotes, may be found in the section on <i>Calendar Operations</i>.</p>
<p>Key identifiers may be specified by strings that represent a single keypress, for example &quot;m&quot; (quotes included). The key may be prefixed with &quot;\\C&quot; or &quot;\\M&quot; to represent Control or Meta (Alt) modifiers, respectively; note that the backslash must be doubled. A number of special keys lack single-character representations, so the following strings may be used to represent them:</p>
<p>• &quot;&lt;esc&gt;&quot; <br/> • &quot;&lt;tab&gt;&quot; <br/> • &quot;&lt;enter&gt;&quot; <br/> • &quot;&lt;return&gt;&quot; <br/> • &quot;&lt;insert&gt;&quot; <br/> • &quot;&lt;home&gt;&quot; <br/> • &quot;&lt;end&gt;&quot; <br/> • &quot;&lt;pageup&gt;&quot; <br/> • &quot;&lt;pagedown&gt;&quot; <br/> • &quot;&lt;space&gt;&quot; <br/> • &quot;&lt;left&gt;&quot; <br/> • &quot;&lt;right&gt;&quot; <br/> • &quot;&lt;up&gt;&quot; <br/> • &quot;&lt;down&gt;&quot; <br/> • &quot;&lt;f1&gt;&quot; to &quot;&lt;f12&gt;&quot;</p>
<p>Due to differences between various terminal emulators, this key identifier syntax may not be adequate to describe every keypress. As a workaround, Wyrd will also accept key identifiers in octal notation. As an example, you could use \024 (do not enclose it in quotes) to represent Ctrl-T.</p>
<p>Multiple keys may be bound to the same operation, if desired.</p>
<pre><b>5 Removing Key Bindings</b>

</pre><p>Syntax: unbind key_identifier</p><p>This command will remove all bindings associated with the key identifier. The key identifiers should be defined using the syntax described in the previous section.</p>
<pre><b>6 Setting the Color Scheme</b>

</pre><p>Syntax: color object foreground background</p><p>This command will apply the specified foreground and background colors to the appropriate object. A list of colorable objects is provided in the section on <i>Colorable Objects</i>.</p>
<p>Wyrd will recognize the following color keywords: black, red, green, yellow, blue, magenta, cyan, white, default. The default keyword allows you to choose the default foreground or background colors. If you use default for your background color, this will access the transparent background on terminal emulators which support it.</p>
<pre><b>7 Configuration Variables</b>

</pre><p>The following configuration variables may be set as described in the <i>Setting Configuration Variables</i> section:</p><p>• remind_command</p>
<p>Determines the command used to execute Remind. <br/> • reminders_file</p>
<p>Controls which Remind file (or Remind directory) Wyrd will operate on. The default is ~/.reminders . <br/> • edit_old_command</p>
<p>Controls the command used to edit a pre-existing reminder. The special strings '%file%' and '%line%' will be replaced with a filename to edit and a line number to navigate to within that file. <br/> • edit_new_command</p>
<p>Controls the command used to edit a new reminder. The special character '%file%' will be replaced with a filename to edit. Ideally, this command should move the cursor to the last line of the file, where the new reminder template is created. <br/> • edit_any_command</p>
<p>Controls the command used for editing a reminder file without selecting any particular reminder. The special character '%file%' will be replaced with a filename to edit. <br/> • pager_command</p>
<p>Controls the command used for viewing keybindings ('?'), calendar, and reminders {c, C, r, R}. Set this to &quot;less -c&quot; if you want <a href="/docs/linux/man/1-less/">less</a>(1) to repaint the screen by clearing it instead of scrolling. <br/> • default_zoom</p>
<p>Controls the default zoom level that Wyrd starts up with. This setting accepts an integer value of:</p>
<p>• 0 for Hourly time increments <br/> • 1 for Half-Hourly time increments <br/> • 2 for Quarter-Hourly time increments.</p>
<p>Any integer other than these 3 is invalid and will cause an error. <br/> • timed_template</p>
<p>Controls the format of the REM line created when editing a new timed reminder. The following string substitutions will be made:</p>
<p>• '%monname%' - month name <br/> • '%mon%' - month number (1-12) <br/> • '%0mon%' - month number (01-12) <br/> • '%mday%' - day of the month (1-31) <br/> • '%0mday%' - day of the month (01-31) <br/> • '%year%' - year <br/> • '%hour%' - hour <br/> • '%min%' - minute <br/> • '%wdayname%' - weekday name <br/> • '%wday%' - weekday number. <br/> • untimed_template</p>
<p>Controls the format of the REM line created when editing a new untimed reminder. The substitution syntax is the same as for timed_template. <br/> • templateN</p>
<p>Controls the format of a generic user-defined REM line template; N may range from 0 to 9. The substitution syntax is the same as for timed_template. <br/> • busy_algorithm</p>
<p>An integer value specifying which algorithm to use for measuring how busy the user is on a particular day. If busy_algorithm=&quot;1&quot;, then Wyrd will simply count the total number of reminders triggered on that day. If busy_algorithm=&quot;2&quot;, then Wyrd will count the number of hours of reminders that fall on that day. (Untimed reminders are assumed to occupy untimed_duration minutes.) <br/> • untimed_duration</p>
<p>An integer value that specifies the assumed duration of an untimed reminder, in minutes. This is used only when computing the busy level with busy_algorithm=&quot;2&quot;. <br/> • busy_level1</p>
<p>An integer value specifying the maximum number of reminders in a day (with busy_algorithm=&quot;1&quot;) or maximum hours of reminders in a day (with busy_algorithm=&quot;2&quot;) which will be colored using the color scheme for calendar_level1. <br/> • busy_level2</p>
<p>Same as above, using the calendar_level2 color scheme. <br/> • busy_level3</p>
<p>Same as above, using the calendar_level2 color scheme rendered in bold. <br/> • busy_level4</p>
<p>Same as above, using the calendar_level3 color scheme. Any day with more reminders than this will be rendered using the calendar_level3 color scheme rendered in bold. <br/> • week_starts_monday</p>
<p>A boolean value (&quot;true&quot; or &quot;false&quot;) that determines the first day of the week. <br/> • schedule_12_hour</p>
<p>A boolean value that determines whether the timed reminders window is drawn using 12- or 24-hour time. <br/> • selection_12_hour</p>
<p>A boolean value that determines whether the selection information is drawn with 12- or 24-hour time. <br/> • status_12_hour</p>
<p>A boolean value that determines whether the current time is drawn using a 12- or 24-hour clock. <br/> • description_12_hour</p>
<p>A boolean value that determines whether reminder start and end times are drawn using 12- or 24-hour time in the description window. This value also controls the format of timestamps in the formatted calendars produced by view_week and view_month. <br/> • center_cursor</p>
<p>A boolean value that determines how the screen and cursor move during scrolling operations. When set to &quot;true&quot;, the cursor is fixed in the center of the timed reminders window, and the schedule scrolls around it. When set to &quot;false&quot; (the default), the cursor will move up and down the schedule during scrolling operations. <br/> • goto_big_endian</p>
<p>A boolean value that determines how the goto operation will parse dates. When set to &quot;true&quot;, date specifiers should be in ISO 8601 (YYYYMMDD) format. When set to &quot;false&quot;, date specifiers should be in European style DDMMYYYY format. <br/> • quick_date_US</p>
<p>A boolean value that determines how the quick_add operation will parse numeric dates with slashes, e.g. 6/1 (or 6/1/2006). When set to &quot;true&quot;, the first number is a month and the second is the day of the month (June 1). When set to &quot;false&quot;, these meanings of these two fields are switched (January 6). <br/> • number_weeks</p>
<p>A boolean value that determines whether or not weeks should be numbered within the month calendar window. Weeks are numbered according to the ISO 8601 standard. The ISO standard week begins on Monday, so to avoid confusion it is recommended that week_starts_monday be set to &quot;true&quot; when week numbering is enabled. <br/> • home_sticky</p>
<p>A boolean value that determines whether or not the cursor should &quot;stick&quot; to the &quot;home&quot; position. When this option is set to &quot;true&quot;, then after pressing the &lt;home&gt; key the cursor will automatically follow the current date and time. The effect is cancelled by pressing any of the navigation keys. <br/> • advance_warning</p>
<p>A boolean value that determines whether or not Wyrd should display advance warning of reminders. When set to &quot;true&quot;, Wyrd will invoke Remind in a mode that generates advance warning of reminders as specified in the reminder file. <br/> • untimed_window_width</p>
<p>An integer value that determines the target width of the month-calendar window and the untimed reminders window. The allowable range is 34 to ($COLUMNS - 40) characters, and Wyrd will silently disregard any setting outside this range. <br/> • untimed_bold</p>
<p>A boolean value that determines whether or not Wyrd should render untimed reminders using a bold font. <br/> • reminder_colors</p>
<p>Render reminders in color (auto/true/false) needs ccc support in termcap: tput ccc &amp;&amp; echo supported auto will fallback to default colors.</p>
<p>For maximum usefulness, busy_level1 &lt; busy_level2 &lt; busy_level3 &lt; busy_level4.</p>
<pre><b>8 Calendar Operations</b>

</pre><p>Every Wyrd operation can be made available to the interface using the syntax described in the section on <i>Creating Key Bindings</i>.</p><p>The following is a list of every available operation.</p>
<p>• scroll_up</p>
<p>move the cursor up one element <br/> • scroll_down</p>
<p>move the cursor down one element <br/> • next_day</p>
<p>jump ahead one day <br/> • previous_day</p>
<p>jump backward one day <br/> • next_week</p>
<p>jump ahead one week <br/> • previous_week</p>
<p>jump backward one week <br/> • next_month</p>
<p>jump ahead one month <br/> • previous_month</p>
<p>jump backward one month <br/> • home</p>
<p>jump to the current date and time <br/> • goto</p>
<p>begin entering a date specifier to jump to <br/> • zoom</p>
<p>zoom in on the day schedule view (this operation is cyclic) <br/> • edit</p>
<p>edit the selected reminder <br/> • edit_any</p>
<p>edit a reminder file, without selecting any particular reminder <br/> • scroll_description_up</p>
<p>scroll the description window contents up (when possible) <br/> • scroll_description_down</p>
<p>scroll the description window contents down (when possible) <br/> • quick_add</p>
<p>add a &quot;quick reminder&quot; <br/> • new_timed</p>
<p>create a new timed reminder <br/> • new_timed_dialog</p>
<p>same as previous, with a reminder file selection dialog <br/> • new_untimed</p>
<p>create a new untimed reminder <br/> • new_untimed_dialog</p>
<p>same as previous, with a reminder file selection dialog <br/> • new_templateN</p>
<p>create a new user-defined reminder using templateN, where N may range from 0 to 9 <br/> • new_templateN_dialog</p>
<p>same as previous, with a reminder file selection dialog <br/> • copy</p>
<p>copy a reminder to Wyrd's clipboard <br/> • cut</p>
<p>delete a reminder and copy it to Wyrd's clipboard <br/> • paste</p>
<p>paste a reminder from Wyrd's clipboard into the schedule <br/> • paste_dialog</p>
<p>same as previous, with a reminder file selection dialog <br/> • switch_window</p>
<p>switch between the day schedule window on the left, and the untimed reminder window on the right <br/> • begin_search</p>
<p>begin entering a search string <br/> • search_next</p>
<p>search for the next occurrence of the search string <br/> • next_reminder</p>
<p>jump to the next reminder (The next_reminder operation locates reminders at the point they occur; if advance_warning is enabled, next_reminder will skip over any displayed warnings of an event.) <br/> • view_remind</p>
<p>view the output of remind for the selected date <br/> • view_remind_all</p>
<p>view the output of remind for the selected date, triggering all non-expired reminders <br/> • view_week</p>
<p>view Remind's formatted calendar for the week that contains the selected date (the in-calendar timestamp formats are determined by the value of description_12_hour) <br/> • view_month</p>
<p>view Remind's formatted calendar for the month that contains the selected date (the in-calendar timestamp formats are determined by the value of description_12_hour) <br/> • refresh</p>
<p>refresh the display <br/> • quit</p>
<p>exit Wyrd <br/> • entry_complete</p>
<p>signal completion of search string entry or date specifier <br/> • entry_backspace</p>
<p>delete the last character of the search string or date specifier <br/> • entry_cancel</p>
<p>cancel entry of a search string or date specifier</p>
<pre><b>9 Colorable Objects</b>

</pre><p>Each of Wyrd's on-screen elements may be colored by the color scheme of your choice, using the syntax defined in the section on <i>Setting the Color Scheme</i>.</p><p>The following is a list of all colorable objects.</p>
<p>• help</p>
<p>the help bar at the top of the screen <br/> • timed_default</p>
<p>an empty timeslot in the day-schedule window <br/> • timed_current</p>
<p>the current time in the day-schedule window (if it is visible) <br/> • timed_reminder1</p>
<p>a nonempty timeslot in the day-schedule window, indented to level 1 <br/> • timed_reminder2</p>
<p>a nonempty timeslot in the day-schedule window, indented to level 2 <br/> • timed_reminder3</p>
<p>a nonempty timeslot in the day-schedule window, indented to level 3 <br/> • timed_reminder4</p>
<p>a nonempty timeslot in the day-schedule window, indented to level 4 <br/> • untimed_reminder</p>
<p>an entry in the untimed reminders window <br/> • timed_date</p>
<p>the vertical date strip at the left side of the screen <br/> • selection_info</p>
<p>the line providing date/time for the current selection <br/> • description</p>
<p>the reminder description window <br/> • status</p>
<p>the bottom bar providing current date and time <br/> • calendar_labels</p>
<p>the month and weekday labels in the calendar window <br/> • calendar_level1</p>
<p>calendar days with low activity <br/> • calendar_level2</p>
<p>calendar days with medium activity <br/> • calendar_level3</p>
<p>calendar days with high activity <br/> • calendar_today</p>
<p>the current day in the calendar window (if it is visible) <br/> • left_divider</p>
<p>the vertical line to the left of the timed reminders window <br/> • right_divider</p>
<p>the vertical and horizontal lines to the right of the timed reminders window</p>
<pre>
<b>See Also</b>

</pre><p>wyrd(1), wyrd(7), remind(1)</p><pre><b>Author</b>

</pre><p>This manpage is written by Paul J. Pelzl &lt;pelzlpj@gmail.com&gt;.</p>
