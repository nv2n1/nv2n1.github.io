---

title: "multitail(1)"
name: "multitail"
section: "1"
letter: "m"
url: "/docs/linux/man/1-multitail/"
description: "MultiTail – browse through several files at once"
---

<p>MultiTail – browse through several files at once</p> <h2>SYNOPSIS</h2>
<p>multitail [options]</p><p>options: [-cs|-Cs|-c-] [-s] [-i] inputfile [-i anotherinputfile] [...]</p><h2>DESCRIPTION</h2>
<p>The program <b>MultiTail</b> lets you view one or multiple files like the original tail program. The difference is that it creates multiple windows on your console (with ncurses). It can also monitor wildcards: if another file matching the wildcard has a more recent modification date, it will automatically switch to that file. That way you can, for example, monitor a complete directory of files. Merging of 2 or even more logfiles is possible. It can also use colors while displaying the logfiles (through regular expressions), for faster recognition of what is important and what not. It can also filter lines (again with regular expressions). It has interactive menus for editing given regular expressions and deleting and adding windows. One can also have windows with the output of shell scripts and other software. When viewing the output of external software, MultiTail can mimic the functionality of tools like 'watch' and such. When new mail arrives for the current user, the statuslines will become green. To reset this &quot;mail has arrived&quot;-state, press ' ' (a space). For help at any time, press F1.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i file</b></dt> 
<dd>Select a file to monitor. You can have multiple <b>-i </b><i>file</i> parameters. You only need to add <b>-i </b><i>file</i> in front of a filename if the filename starts with a dash ('-').</dd> 
<dt><b>-I file</b></dt> 
<dd>Same as <b>-i </b><i>file</i> but add the output to the previous window (so the output is merged).</dd> 
<dt><b>-iw file interval</b></dt> 
<dd><b>-Iw file interval</b> Like '-i'/'-I' but expects the parameter to be a wildcard and the second(!) an interval. Initially MultiTail will start monitoring the first file with the most recent modification time. Every interval it will check if any new files were created (or modified) and start tailing that one. *Don't forget* to put quotation marks around the filename as otherwhise the shell will try to substitute them!</dd> 
<dt><b>-l command</b></dt> 
<dd>Command to execute in a window. Parameter is the command. Do not forget to use &quot;'s if the external command needs parameter! (e.g. -l &quot;ping host&quot;).</dd> 
<dt><b>-L command</b></dt> 
<dd>Same as <b>-l</b> but add the output to the previous window (so the output is merged).</dd> 
<dt><b>-j</b></dt> 
<dd>Read from stdin (can be used only once as there is only 1 stdin).</dd> 
<dt><b>-J</b></dt> 
<dd>Same as <b>-j</b> but add the output to the previous window (so the output is merged).</dd> 
<dt><b>--mergeall</b></dt> 
<dd>Merge all of the following files into the same window (see '--no-mergeall').</dd> 
<dt><b>--no-mergeall</b></dt> 
<dd>Stop merging all files into one window (see '--mergeall');</dd> 
<dt><b>--no-repeat</b></dt> 
<dd>When the same line is repeated, it will be suppressed while printing a &quot;Last message repeated x times&quot; message.</dd> 
<dt><b>--mark-interval x</b></dt> 
<dd>Print every 'x' seconds a mark-line when nothing else was printed.</dd> 
<dt><b>-q i path</b></dt> 
<dd>Check path for new files with interval 'i', all in new windows. One can enter paths here understood by the shell. E.g. &quot;/tmp/*&quot;. Note: do not forget to add quotes around the pathname to prevent the shell from parsing it!</dd> 
<dt><b>-Q i path</b></dt> 
<dd>Like -q: but merge them all in one window.</dd> 
<dt><b>--new-only</b></dt> 
<dd>For -q/-Q: only create windows for files created after MultiTail was started.</dd> 
<dt><b>--closeidle x</b></dt> 
<dd>Close windows when more then 'x' seconds no new data was processed.</dd> 
<dt><b>-a x</b></dt> 
<dd>Write the output also to file 'x' (like 'tee') AFTER it was filtered by MultiTail. Note: you need to put &quot;-a file&quot; BEFORE to the file you're monitoring!</dd> 
<dt><b>-A x</b></dt> 
<dd>Write the output also to file 'x' (like 'tee') BEFORE it was filtered by MultiTail. Also see the note for &quot;-a&quot;.</dd> 
<dt><b>-g x</b></dt> 
<dd>Send the output also to command 'x' AFTER it was filtered by MultiTail.</dd> 
<dt><b>-G x</b></dt> 
<dd>Send the output also to command 'x' BEFORE it was filtered by MultiTail.</dd> 
<dt><b>-S</b></dt> 
<dd>Prepend merged output with subwindow-number.</dd> 
<dt><b>-t title</b></dt> 
<dd>With this switch, &quot;title&quot; is displayed in the statusline instead of the filename or commandline.</dd> 
<dt><b>-n number_of_lines</b></dt> 
<dd>Number of lines to tail initially. The default depends on the size of the terminal-window.</dd> 
<dt><b>-N number_of_lines</b></dt> 
<dd>Like -n but this parameter will be used for all files/commands you tail after this parameter.</dd> 
<dt><b>-r interval</b></dt> 
<dd>Restart the command (started with -l/-L) after it has exited. With interval you can set how long to sleep before restarting.</dd> 
<dt><b>-R interval</b></dt> 
<dd>Restarts a command like -r only this one shows the difference in output compared to the previous run.</dd> 
<dt><b>-rc / -Rc interval</b></dt> 
<dd>Like -r / -R but clears the window before each iteration.</dd> 
<dt><b>-h</b></dt> 
<dd>The help.</dd> 
<dt><b>-f</b></dt> 
<dd>Follow the following filename, not the descriptor.</dd> 
<dt><b>--follow-all</b></dt> 
<dd>For all files after this switch: follow the following filename, not the descriptor.</dd> 
<dt><b>-fr filter</b></dt> 
<dd>Use the predefined filter(s) from the configfile.</dd> 
<dt><b>-e</b></dt> 
<dd>Use the next regular expression on the following file.</dd> 
<dt><b>-ex</b></dt> 
<dd>Use regular expression on the following file and execute the command when it matches. The command gets as commandline parameter the whole matching line.</dd> 
<dt><b>-eX</b></dt> 
<dd>Like '-ex' but only give the matching substring as parameter. This requires a regular expression with '(' and ')'.</dd> 
<dt><b>-ec</b></dt> 
<dd>Use regular expression on the following file and display the matches.</dd> 
<dt><b>-eC</b></dt> 
<dd>Use regular expression on the following file but display everything and display the matches inverted.</dd> 
<dt><b>-E</b></dt> 
<dd>Use the next regular expression on the following files.</dd> 
<dt><b>-v</b></dt> 
<dd>Negate the next regular expression.</dd> 
<dt><b>-s x</b></dt> 
<dd>Splits the screen vertically in 'x' columns.</dd> 
<dt><b>-sw x</b></dt> 
<dd>At what position to split the screen. e.g. '-sw 20,40,,10' (=4 columns)</dd> 
<dt><b>-sn x</b></dt> 
<dd>How many windows per column for vertical split (use with -s or -sw). e.g. '-sn 3,,2'.</dd> 
<dt><b>-wh x</b></dt> 
<dd>Sets the height of a window (advisory: if it won't fit, the height is adjusted).</dd> 
<dt><b>-cS scheme</b></dt> 
<dd>Show the next given file using the colorscheme selected with 'scheme' (as defined in multitail.conf).</dd> 
<dt><b>-CS scheme</b></dt> 
<dd>Show all following files using the colorscheme selected with 'scheme' (as defined in multitail.conf).</dd> 
<dt><b>-csn</b></dt> 
<dd>Extra switch for the following switches; do not use reverse (inverted) colors.</dd> 
<dt><b>-cs</b></dt> 
<dd>Show the next given file in colors (syslog).</dd> 
<dt><b>-c</b></dt> 
<dd>Show the next given file in colors.</dd> 
<dt><b>-Cs</b></dt> 
<dd>Show all following files in color (through syslog-scheme).</dd> 
<dt><b>-C</b></dt> 
<dd>Show all following files in color.</dd> 
<dt><b>-Cf field_index delimiter</b></dt> 
<dd>Show all following files in color depending on field selected with field_index. Fields are delimited by the defined delimiter.</dd> 
<dt><b>-cf field_index delimiter</b></dt> 
<dd>Show the next file in color depending on field selected with field_index. Fields are delimited by the defined delimiter.</dd> 
<dt><b>-ci color</b></dt> 
<dd>Use a specific color. Useful when merging multiple outputs.</dd> 
<dt><b>-cT terminalmode</b></dt> 
<dd>Interpret terminal codes. Only ANSI supported at this time.</dd> 
<dt><b>-c-</b></dt> 
<dd>Do NOT colorize the following file.</dd> 
<dt><b>-C-</b></dt> 
<dd>Do NOT colorize the following files.</dd> 
<dt><b>-ts</b></dt> 
<dd>Add a timestamp to each line (format is configurable in multitail.conf).</dd> 
<dt><b>-Z color</b></dt> 
<dd>Specify the color-attributes for the markerline.</dd> 
<dt><b>-T</b></dt> 
<dd>A timestamp will be placed in the markerline.</dd> 
<dt><b>-d</b></dt> 
<dd>Do NOT update statusline.</dd> 
<dt><b>-D</b></dt> 
<dd>Do not display a statusline at all.</dd> 
<dt><b>-du</b></dt> 
<dd>Put the statusline above the data window.</dd> 
<dt><b>-z</b></dt> 
<dd>Do not display &quot;window closed&quot; windows.</dd> 
<dt><b>-u</b></dt> 
<dd>Set screen updateinterval (for slow links).</dd> 
<dt><b>-m nlines</b></dt> 
<dd>Set buffersize Set <b>nlines</b> to 0 (zero) if you want no limits on the buffering.</dd> 
<dt><b>-mb x</b></dt> 
<dd>Set scrollback buffer size (in bytes, use xKB/MB/GB).</dd> 
<dt><b>-M nlines</b></dt> 
<dd>Set the buffersize on ALL following files.</dd> 
<dt><b>-p x [y]</b></dt> 
<dd>Set linewrap: a = print everything including linewrap. l = just show everything starting at the left until the rightside of the window is reached. r = show everything starting from the right of the line. s = show everything starting with the processname. S = show everything starting after the processname. o = show everything starting at offset 'y'.</dd> 
<dt><b>-P x [y]</b></dt> 
<dd>Like -p but for all following windows.</dd> 
<dt><b>-ke x</b></dt> 
<dd>Strip parts of the input using regular expression 'x'.</dd> 
<dt><b>-kr x y</b></dt> 
<dd>Strip parts of the input starting at offset x and ending (not including!) offset y.</dd> 
<dt><b>-kc x y</b></dt> 
<dd>Strip parts of the input: strip column 'y' with delimiter 'x'.</dd> 
<dt><b>-ks x</b></dt> 
<dd>Use editscheme 'x' from configfile.</dd> 
<dt><b>-w</b></dt> 
<dd>Do not use colors.</dd> 
<dt><b>-b n</b></dt> 
<dd>Sets the TAB-width.</dd> 
<dt><b>--config filename</b></dt> 
<dd>Load the configuration from given filename.</dd> 
<dt><b>-x</b></dt> 
<dd>Set xterm-title: %f will be replaced with the last changed file, %h with the hostname, %l with the load of the system, %m with &quot;New mail!&quot; when the current user has new mail, %u with the current effective user, %t timestamp of last changed file, %% with a %</dd> 
<dt><b>-o configfile-item</b></dt> 
<dd>Proces a configurationfile item via the commandline in case you cannot edit the default configfile.</dd> 
<dt><b>--cont</b></dt> 
<dd>Reconnect lines with a '´ at the end.</dd> 
<dt><b>--mark-interval interval</b></dt> 
<dd>When nothing comes in, print a '---mark---' line every 'interval' seconds.</dd> 
<dt><b>--mark-change</b></dt> 
<dd>When multiple files are merged an multitail switches between two windows, print a markerline with the filename.</dd> 
<dt><b>--no-mark-change</b></dt> 
<dd>Do NOT print the markerline when the file changes (overrides the configfile).</dd> 
<dt><b>--label text</b></dt> 
<dd>Put &quot;text&quot; in front of each line. Useful when merging multiple files and/or commands.</dd> 
<dt><b>--retry</b></dt> 
<dd>Keep trying to open the following file if it is inaccessible.</dd> 
<dt><b>--retry-all</b></dt> 
<dd>Like --retry but for all following files.</dd> 
<dt><b>-cv x</b></dt> 
<dd>Use conversion scheme 'x' (see multitail.conf).</dd> 
<dt><b>--basename</b></dt> 
<dd>Only display the filename (and not the path) in the statusline.</dd> 
<dt><b>-F file</b></dt> 
<dd>Use 'file' as configfile (instead of default configfile).</dd> 
<dt><b>--no-load-global-config</b></dt> 
<dd>Do NOT load the global configfile.</dd> 
<dt><b>--beep-interval x</b></dt> 
<dd>Let the terminal beep for every x-th line processed. Press 'i' in the main menu to see how many times it beeped.</dd> 
<dt><b>--bi x</b></dt> 
<dd>Like '--beep-interval' but only for current (sub-)window. Statistics on the number of beeps can be found in the statistics for this (sub-)window. Press 't' in the main menu.</dd> 
<dt><b>-H</b></dt> 
<dd>Show heartbeat (to keep your sessions alive).</dd> 
<dt><b>-V</b></dt> 
<dd>Show the version and exit.  </dd>
</dl> <h2>KEYS</h2>
<p>You can press a couple of keys while the program runs. To see a list of them, press F1 (or ^h). You can press F1 (or ^h) at any time: it gives you context related information. Press 'q' to exit the program.</p>
 <h2>EXAMPLES</h2>
<p>See http://www.vanheusden.com/multitail/examples.html for more and other examples.</p>
<dl> 
<dt><b>multitail /var/log/apache/access_log logfile -i -filestartingwithdatsh</b></dt> 
<dd>This creates three windows. One with the contents of /var/log/apache/access_log, one with the contents of logfile and so on.</dd> 
<dt><b>multitail -R 2 -l &quot;netstat -t&quot;</b></dt> 
<dd>This runs netstat every 2 seconds and then shows what has changed since the previous run. That way one can see new connections being made and closed connections fading away.</dd> 
<dt><b>multitail logfile -l &quot;ping 192.168.1.3&quot;</b></dt> 
<dd>This creates two windows. One with the contents of logfile, one with with the output of 'ping 192.168.1.3'.</dd> 
<dt><b>multitail /var/log/apache/access_log -I /var/log/apache/error_log</b></dt> 
<dd>This creates <b>one</b> window with the contents of /var/log/apache/access_log <b>merged</b> with the contents of /var/log/apache/error_log.</dd> 
<dt><b>multitail -M 0 /var/log/apache/access_log -I /var/log/apache/error_log</b></dt> 
<dd>Same as previous example. This example will store all logged entries in a buffer so that you can later on browse through them (by pressing ' <b>b</b> <br/> ').  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>${XDG_CONFIG_HOME}/multitail/config</b></dt> 
<dd>If <b>${XDG_CONFIG_HOME}</b> is defined.</dd> 
<dt><b>${HOME}/.multitailrc</b></dt> 
<dd>If <b>${HOME}</b> is defined.</dd> 
<dt><b>~/.multitailrc</b></dt> 
<dd>When either <b>${XDG_CONFIG_HOME}</b> nor <b>${HOME}</b> is defined, which will use <b>(struct passwd*)pp-&gt;pw_dir</b> from the <b>pwd.h</b> standard header.  </dd>
</dl> <h2>BUGS</h2>
<p>As this program grew larger and larger over the time with new functionality sometimes added ad-hoc, some bugs may have been introduced. Please notify folkert@vanheusden.com if you find any.</p>
<p>Well, except for the resizing of your terminal window. The program might crash when doing such things. Upgrading the ncurses library to at least version 5.3 might help in that case.</p>
 <h2>SEE ALSO</h2>
<p><b>http://www.vanheusden.com/multitail/</b></p>
 <h2>NOTES</h2>
<p>This page describes <b>MultiTail</b> as found in the installed multitail package; other versions may differ slightly. Mail corrections and additions to folkert@vanheusden.com. Report bugs in the program to folkert@vanheusden.com.</p>
