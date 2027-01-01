---

title: "pg_top(1)"
name: "pg_top"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pg_top/"
description: "pg_top – display and update information about the top cpu PostgreSQL processes"
---

<p>pg_top - display and update information about the top cpu PostgreSQL processes</p> <h2>SYNOPSIS</h2>
<pre><code>pg_top [option...] [number]</code></pre><h2>DESCRIPTION</h2>
<p><i>pg_top</i> displays the top processes on the system and periodically updates this information. Raw cpu percentage is used to rank the processes. If <i>number</i> is given, then the top <i>number</i> processes will be displayed instead of the default.</p>
<p><i>pg_top</i> makes a distinction between terminals that support advanced capabilities and those that do not. This distinction affects the choice of defaults for certain options. In the remainder of this document, an &quot;intelligent&quot; terminal is one that supports cursor addressing, clear screen, and clear to end of line. Conversely, a *(lqdumb*(rq terminal is one that does not support such features. If the output of <i>pg_top</i> is redirected to a file, it acts as if it were being run on a dumb terminal.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-b<i>,</i><b> --batch</b></b></dt> 
<dd>Use &quot;batch&quot; mode. In this mode, all input from the terminal is ignored. Interrupt characters (such as ^C and ^e) still have an effect. This is the default on a dumb terminal, or when the output is not a terminal.</dd> 
<dt><b>-C<b>,</b><b> --color-mode</b></b></dt> 
<dd>Turn off the use of color in the display.</dd> 
<dt><b>-c<b>,</b><b> --show-command</b></b></dt> 
<dd>Show the command name for each process. Default is to show the full command line. This option is not supported on all platforms.</dd> 
<dt><b>-h</b><i> HOST,<b></b></i><b><b> --host</b><b>=</b></b><i><b>HOST</b></i></dt> 
<dd>Specifies the host name of the machine on which the server is running. If the value begins with a slash, it is used as the directory for the Unix domain socket. The default is taken from the PGHOST environment variable, if set.</dd> 
<dt><b>-I<b>,</b><b> --hide-idle</b></b></dt> 
<dd>Do not display idle processes. By default, pg_top displays both active and idle processes.</dd> 
<dt><b>-i<b>,</b><b> --interactive</b></b></dt> 
<dd>Use &quot;lqinteractive&quot; mode. In this mode, any input is immediately read for processing. See the section on &quot;Interactive Mode&quot; for an explanation of which keys perform what functions. After the command is processed, the screen will immediately be updated, even if the command was not understood. This mode is the default when standard output is an intelligent terminal.</dd> 
<dt><b>-n<b>,</b><b> --non-interactive</b></b></dt> 
<dd>Use &quot;non-interactive&quot; mode. This is identical to &quot;batch&quot; mode.</dd> 
<dt><b>-o</b><i> FIELD,<b></b></i><b><b> --order-field</b><b>=</b></b><i><b>FIELD</b></i></dt> 
<dd>Sort the process display area on the specified field. The field name is the name of the column as seen in the output, but in lower case. Likely values are &quot;cpu&quot;, &quot;size&quot;, &quot;res&quot;, &quot;xtime&quot; and &quot;qtime&quot;, but may vary on different operating systems. Note that not all operating systems support this option.</dd> 
<dt><b>-p</b><i> PORT,<b></b></i><b><b> --port</b><b>=</b></b><i><b>PORT</b></i></dt> 
<dd>Specifies the TCP port or local Unix domain socket file extension on which the server is listening for connections. Defaults to the PGPORT environment variable, if set.</dd> 
<dt><b>-R</b></dt> 
<dd>Display WAL sender processes' replication activity to connected standby servers. Only directly connected standbys are listed; no information is available about downstream standby servers.</dd> 
<dt><b>-r<b>,</b><b> --remote-mode</b></b></dt> 
<dd>Monitor a remote database where the database is on a system other than where pg_top is running from. <i>pg_top</i> will monitor a remote database if it has the pg_proctab extension installed.</dd> 
<dt><b>-s</b><i> TIME,<b></b></i><b><b> --set-delay</b><b>=</b></b><i><b>TIME</b></i></dt> 
<dd>Set the delay between screen updates to <i>TIME</i> seconds. The default delay between updates is 5 seconds.</dd> 
<dt><b>-T<i>,</i><b> --show-tags</b></b></dt> 
<dd>List all available color tags and the current set of tests used for color highlighting, then exit.</dd> 
<dt><b>-U</b><i> USERNAME,<b></b></i><b><b> --username</b><b>=</b></b><i><b>USERNAME</b></i></dt> 
<dd>PostgreSQL database user name to connect as.</dd> 
<dt><b>-V<b>,</b><b> --version</b></b></dt> 
<dd>Write version number information to stderr then exit immediately. No other processing takes place when this option is used. To see current revision information while <i>pg_top</i> is running, use the help command &quot;?&quot;.</dd> 
<dt><b>-W<i>,</i><b> --password</b></b></dt> 
<dd>Forces <i>pg_top</i> to prompt for a password before connecting to a database. <i>pg_top</i> will also keep the database connection open while running, and will clear the database connection from memory for security.</dd> 
<dt><b>-X</b></dt> 
<dd>Display I/O activity per process. This depends on whether the platform <i>pg_top</i> is run on supports getting I/O statistics per process, or whether the database system that pg_proctab is installed on supports getting I/O statistics when <i>pg_top</i> attempts to get operating system statistics remotely.</dd> 
<dt><b>-x</b><i> COUNT,<b></b></i><b><b> --set-display</b><b>=</b></b><i><b>COUNT</b></i></dt> 
<dd>Show only <i>COUNT</i> displays, then exit. A display is considered to be one update of the screen. This option allows the user to select the number of displays he wants to see before <i>pg_top</i> automatically exits. For intelligent terminals, no upper limit is set. The default is 1 for dumb terminals.</dd> 
<dt><b>-z</b><i> USERNAME,<b></b></i><b><b> --show-username</b><b>=</b></b><i><b>USERNAME</b></i></dt> 
<dd>Show only those processes owned by <i>USERNAME</i>. This option currently only accepts PostgreSQL database user names.</dd>
</dl><p>Both <i>COUNT</i> and <i>NUMBER</i> fields can be specified as &quot;infinite&quot;, indicating that they can stretch as far as possible. This is accomplished by using any proper prefix of the keywords &quot;infinity&quot;, &quot;maximum, or &quot;all&quot;. The default for <i>COUNT</i> on an intelligent terminal is, in fact, <i>infinity</i>.</p>
<p>The environment variable <b>PG_TOP</b> is examined for options before the command line is scanned. This enables a user to set his or her own defaults. The number of processes to display can also be specified in the environment variable <b>PG_TOP</b>. The options <b>-C</b>, <b>-I</b>, and <b>-u</b> are actually toggles. A second specification of any of these options will negate the first. Thus a user who has the environment variable <b>PG_TOP</b> set to &quot;-I&quot; may use the command &quot;top -I&quot; to see idle processes.</p> <h2>INTERACTIVE MODE</h2>
<p>When <i>pg_top</i> is running in &quot;interactive mode&quot;, it reads commands from the terminal and acts upon them accordingly. In this mode, the terminal is put in &quot;BREAK&quot;, so that a character will be processed as soon as it is typed. Almost always, a key will be pressed when <i>pg_top</i> is between displays; that is, while it is waiting for <i>TIME</i> seconds to elapse. If this is the case, the command will be processed and the display will be updated immediately thereafter (reflecting any changes that the command may have specified). This happens even if the command was incorrect. If a key is pressed while <i>pg_top</i> is in the middle of updating the display, it will finish the update and then process the command. Some commands require additional information, and the user will be prompted accordingly. While typing this information in, the user's erase and kill keys (as set up by the command <i>stty</i>) are recognized, and a newline terminates the input.</p>
<p>These commands are currently recognized (^L refers to control-L):</p> <dl> 
<dt><b>^L</b></dt> 
<dd>Redraw the screen.</dd> 
<dt><b>A</b></dt> 
<dd>Display the actual query plan (EXPLAIN ANALYZE) of the currently running SQL statement by re-running the SQL statement (prompt for process id.)</dd> 
<dt><b>a</b></dt> 
<dd>Display the top PostgreSQL processor activity. (default)</dd> 
<dt><b>C</b></dt> 
<dd>Toggle the use of color in the display.</dd> 
<dt><b>c</b></dt> 
<dd>Toggle the display of the full command line.</dd> 
<dt><b>d</b></dt> 
<dd>Change the number of displays to show (prompt for new number). Remember that the next display counts as one, so typing <b>d1</b> will make <i>pg_top</i> show one final display and then immediately exit.</dd> 
<dt><b>h or ?</b></dt> 
<dd>Display a summary of the commands (help screen). Version information is included in this display.</dd> 
<dt><b>E</b></dt> 
<dd>Display re-determined execution plan (EXPLAIN) of the SQL statement by a backend process (prompt for process id.)</dd> 
<dt><b>i</b></dt> 
<dd>Toggle the display of idle processes.</dd> 
<dt><b>L</b></dt> 
<dd>Display the currently held locks by a backend process (prompt for process id.)</dd> 
<dt><b>n or #</b></dt> 
<dd>Change the number of processes to display (prompt for new number).</dd> 
<dt><b>o</b></dt> 
<dd>Change the order in which the display is sorted. This command is not available on all systems. The sort key names when viewing processes vary from system to system but usually include: &quot;cpu&quot;, &quot;res&quot;, &quot;size&quot;, &quot;xtime&quot; and &quot;qtime&quot;. The default is unsorted. See the interactive help for available sort key names.</dd> 
<dt><b>Q</b></dt> 
<dd>Display the currently running query of a backend process (prompt for process id.)</dd> 
<dt><b>q</b></dt> 
<dd>Quit <i>pg_top</i>.</dd> 
<dt><b>s</b></dt> 
<dd>Change the number of seconds to delay between displays (prompt for new number).</dd> 
<dt><b>u</b></dt> 
<dd>Display only processes owned by a specific username (prompt for username). If the username specified is simply *(lq+*(rq, then processes belonging to all users will be displayed.</dd>
</dl><h2>THE DISPLAY</h2>
<p>The actual display varies depending on the specific variant of Unix that the machine is running. This description may not exactly match what is seen by pg_top running on this particular machine. Differences are listed at the end of this manual entry.</p>
<p>The top few lines of the display show general information about the state of the system, including the last process id assigned to a process (on most systems), the three load averages, the current time, the number of existing processes, the number of processes in each state (sleeping, running, starting, zombies, and stopped), and a percentage of time spent in each of the processor states (user, nice, system, and idle). It also includes information about physical and virtual memory allocation.</p>
<p>The remainder of the screen displays information about individual processes. This display is similar in spirit to <i><a href="/docs/linux/man/1-ps/">ps</a>(1)</i> but it is not exactly the same. The columns displayed by <i>pg_top</i> will differ slightly between operating systems. Generally, the following display are available:</p> <h2>ACTIVITY DISPLAY</h2> <dl> 
<dt><b>PID</b></dt> 
<dd>The process id.</dd> 
<dt><b>USERNAME</b></dt> 
<dd>Username of the process's owner (if <b>-u</b> is specified, a UID column will be substituted for USERNAME).</dd> 
<dt><b>SIZE</b></dt> 
<dd>Total size of the process (text, data, and stack) given in kilobytes.</dd> 
<dt><b>RES</b></dt> 
<dd>Resident memory: current amount of process memory that resides in physical memory, given in kilobytes.</dd> 
<dt><b>STATE</b></dt> 
<dd>Current backend state (typically one of &quot;idle&quot;, &quot;active&quot;, &quot;idltxn&quot;, &quot;fast&quot;, &quot;disable&quot;, or &quot;stop&quot;.</dd> 
<dt><b>XTIME</b></dt> 
<dd>Elapsed time since the current transactions started.</dd> 
<dt><b>QTIME</b></dt> 
<dd>Elapsed time since the current query started.</dd> 
<dt><b>%CPU</b></dt> 
<dd>Percentage of available cpu time used by this process.</dd> 
<dt><b>LOCKS</b></dt> 
<dd>Number of locks granted to this process.</dd> 
<dt><b>COMMAND</b></dt> 
<dd>Name of the command that the process is currently running.</dd>
</dl><h2>I/O DISPLAY (Linux only)</h2> <dl> 
<dt><b>PID</b></dt> 
<dd>The process id.</dd> 
<dt><b>IOPS</b></dt> 
<dd>Count the number of read and write I/O operations per second.</dd> 
<dt><b>IORPS</b></dt> 
<dd>Count the number of read I/O operations per second.</dd> 
<dt><b>IOWPS</b></dt> 
<dd>Count the number of write I/O operations per second.</dd> 
<dt><b>READS</b></dt> 
<dd>Number of bytes read from storage.</dd> 
<dt><b>WRITES</b></dt> 
<dd>Number of bytes written to storage.</dd> 
<dt><b>COMMAND</b></dt> 
<dd>Name of the command that the process is currently running.</dd>
</dl><h2>REPLICATION DISPLAY</h2> <dl> 
<dt><b>PID</b></dt> 
<dd>The process id.</dd> 
<dt><b>USERNAME</b></dt> 
<dd>Name of the user logged into this WAL sender process</dd> 
<dt><b>APPLICATION</b></dt> 
<dd>Name of the application that is connected to this WAL sender</dd> 
<dt><b>CLIENT</b></dt> 
<dd>IP address of the client connected to this WAL sender</dd> 
<dt><b>STATE</b></dt> 
<dd>Current WAL sender state</dd> 
<dt><b>PRIMARY</b></dt> 
<dd>Current transaction log insert location on primary node</dd> 
<dt><b>SENT</b></dt> 
<dd>Last write-ahead log location sent on this connection</dd> 
<dt><b>WRITE</b></dt> 
<dd>Last write-ahead log location written to disk</dd> 
<dt><b>FLUSH</b></dt> 
<dd>Last write-ahead log location flushed to disk</dd> 
<dt><b>REPLAY</b></dt> 
<dd>Last write-ahead log location replayed into the database</dd> 
<dt><b>SLAG</b></dt> 
<dd>Size of write-ahead log location remaining to be sent</dd> 
<dt><b>WLAG</b></dt> 
<dd>Size of write-ahead log location remaining to be written to disk</dd> 
<dt><b>FLAG</b></dt> 
<dd>Size of write-ahead log location remaining to be flushed to disk</dd> 
<dt><b>RLAG</b></dt> 
<dd>Size of write-ahead log location remaining to be replayed into the database</dd>
</dl><h2>COLOR</h2>
<p><i>pg_top</i> supports the use of ANSI color in its output. By default, color is available but not used. The environment variable <b>PG_TOPCOLORS</b> specifies colors to use and conditions for which they should be used. At the present time, only numbers in the summary display area can be colored. In a future version it will be possible to highlight numbers in the process display area as well. The environment variable is the only way to specify color: there is no equivalent command line option. Note that the environment variable <b>PG_TOPCOLOURS</b> is also understood. The British spelling takes precedence. The use of color only works on terminals that understand and process ANSI color escape sequences.</p>
<p>The environment variable is a sequence of color specifications, separated by colons. Each specification takes the form tag=min,max#code where <i>tag</i> is the name of the value to check, <i>min</i> and <i>max</i> specify a range for the value, and <i>code</i> is an ANSI color code. Multiple color codes can be listed and separated with semi-colons. A missing <i>min</i> implies the lowest possible value (usually 0) and a missing <i>max</i> implies infinity. The comma must always be present. When specifying numbers for load averages, they should be multiplied by 100. For example, the specification <b>1min=500,1000#31</b> indicates that a 1 minute load average between 5 and 10 should be displayed in red. Color attributes can be combined. For example, the specification <b>5min=1000,#37;41</b> indicates that a 5 minute load average higher than 10 should be displayed with white characters on a red background. A special tag named <i>header</i> is used to control the color of the header for process display. It should be specified with no lower and upper limits, specifically <b>header=,#</b> followed by the ANSI color code.</p>
<p>You can see a list of color codes recognized by this installation of pg_top with the <b>-T</b> option. This will also show the current set of tests used for color highligting, as specified in the environment.</p> <h2>ENVIRONMENT</h2>
<p><b>PG_TOP</b> user-configurable defaults for options. <b>PG_TOPCOLORS</b> color specification</p> <h2>BUGS</h2>
<p>As with <i><a href="/docs/linux/man/1-ps/">ps</a>(1)</i>, things can change while <i>pg_top</i> is collecting information for an update. The picture it gives is only a close approximation to reality.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-ps/">ps</a>(1),</i> <i><a href="/docs/linux/man/1-stty/">stty</a>(1),</i> <i><a href="/docs/linux/man/4-mem/">mem</a>(4)</i></p> <h2>LINUX NOTES</h2>
<p>The Linux port was written by Richard Henderson &lt;&lt;rth@tamu.edu&gt;&gt;. The CPU% calculation was brazenly stolen from the Solaris 2 port and should be attributed to one of the many names listed in its man page.</p>
<p>The order support was stolen from SUNOS 5 port by Alexey Klimkin &lt;&lt;kad@klon.tme.mcst.ru&gt;&gt;</p>
<p>Made to work under 2.4 by William LeFebvre.</p> <h2>Author</h2>
<p>William LeFebvre, Mark Wong</p>
