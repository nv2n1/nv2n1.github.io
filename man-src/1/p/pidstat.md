---

title: "pidstat(1)"
name: "pidstat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pidstat/"
description: "pidstat – Report statistics for Linux tasks."
---

<p>pidstat – Report statistics for Linux tasks.</p>
 <h2>SYNOPSIS</h2>
<pre><code>pidstat [ -d ] [ -H ] [ -h ] [ -I ] [ -l ] [ -R ] [ -r ] [ -s ]
    [ -t ] [ -U [ username ] ] [ -u ] [ -V ] [ -v ] [ -w ] [ -C
    comm ] [ -G process_name ] [ --dec={ 0 | 1 | 2 }
    ] [ --human ] [ -o JSON ] [ -p { pid[,...] | SELF | ALL
    } ] [ -T { TASK | CHILD | ALL } ] [ interval [ count
    ] ] [ -e program args ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pidstat</b> command is used for monitoring individual tasks currently being managed by the Linux kernel. It writes to standard output activities for every task selected with option <b>-p</b> or for every task managed by the Linux kernel if option <b>-p ALL</b> has been used. Not selecting any tasks is equivalent to specifying <b>-p ALL</b> but only active tasks (tasks with non-zero statistics values) will appear in the report.</p>
<p>The <b>pidstat</b> command can also be used for monitoring the child processes of selected tasks. Read about option <b>-T </b>below.</p>
<p>The <i>interval</i> parameter specifies the amount of time in seconds between each report. A value of 0 (or no parameters at all) indicates that tasks statistics are to be reported for the time since system startup (boot). The <i>count </i>parameter can be specified in conjunction with the <i>interval </i>parameter if this one is not set to zero. The value of <i>count </i>determines the number of reports generated at <i>interval </i>seconds apart. If the <i>interval </i>parameter is specified without the <i>count</i> parameter, the <b>pidstat</b> command generates reports continuously.</p>
<p>You can select information about specific task activities using flags. Not specifying any flags selects only CPU activity.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-C </b><i>comm</i></dt> 
<dd>Display only tasks whose command name includes the string <i>comm</i>. This string can be a regular expression.</dd> 
<dt><b>-d</b></dt> 
<dd>Report I/O statistics (kernels 2.6.20 and later only). The following values may be displayed:</dd>
</dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task being monitored.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task being monitored.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task being monitored.</dd> 
<dt>kB_rd/s</dt> 
<dd>Number of kibibytes the task has caused to be read from disk per second.</dd> 
<dt>kB_wr/s</dt> 
<dd>Number of kibibytes the task has caused, or shall cause to be written to disk per second.</dd> 
<dt>kB_ccwr/s</dt> 
<dd>Number of kibibytes whose writing to disk has been cancelled by the task. This may occur when the task truncates some dirty pagecache. In this case, some IO which another task has been accounted for will not be happening.</dd> 
<dt>iodelay</dt> 
<dd>Block I/O delay of the task being monitored, measured in clock ticks. This metric includes the delays spent waiting for sync block I/O completion and for swapin block I/O completion.</dd> 
<dt>Command</dt> 
<dd>The command name of the task.</dd>
</dl> <dl> 
<dt><b>--dec={ 0 | 1 | 2 }</b></dt> 
<dd>Specify the number of decimal places to use (0 to 2, default value is 2).</dd> 
<dt><b>-e </b><i>program args</i></dt> 
<dd>Execute <i>program</i> with given arguments <i>args</i> and monitor it with <b>pidstat</b>. <b>pidstat </b>stops when <i>program </i>terminates. A non-zero value must be specified for the <i>interval </i>parameter.</dd> 
<dt><b>-G </b><i>process_name</i></dt> 
<dd>Display only processes whose command name includes the string <i>process_name</i>. This string can be a regular expression. If option <b>-t </b>is used together with option <b>-G</b> then the threads belonging to that process are also displayed (even if their command name doesn't include the string <i>process_name</i>).</dd> 
<dt><b>-H</b></dt> 
<dd>Display timestamp in seconds since the epoch.</dd> 
<dt><b>-h</b></dt> 
<dd>Display all activities horizontally on a single line, with no average statistics at the end of the report. This is intended to make it easier to be parsed by other programs.</dd> 
<dt><b>--human</b></dt> 
<dd>Print sizes in human readable format (e.g. 1.0k, 1.2M, etc.) The units displayed with this option supersede any other default units (e.g. kibibytes, sectors...) associated with the metrics.</dd> 
<dt><b>-I</b></dt> 
<dd>In an SMP environment, indicate that tasks CPU usage (as displayed by option <b>-u</b>) should be divided by the total number of processors.</dd> 
<dt><b>-l</b></dt> 
<dd>Display the process command name and all its arguments.</dd> 
<dt><b>-o JSON</b></dt> 
<dd>Display the statistics in JSON (JavaScript Object Notation) format. JSON output field order is undefined, and new fields may be added in the future.</dd> 
<dt><b>-p { </b><i>pid</i><b>[,...] | SELF | ALL }</b></dt> 
<dd>Select tasks (processes) for which statistics are to be reported. <i>pid</i> is the process identification number. The <b>SELF</b> keyword indicates that statistics are to be reported for the <b>pidstat </b>process itself, whereas the <b>ALL</b> keyword indicates that statistics are to be reported for all the tasks managed by the system.</dd> 
<dt><b>-R</b></dt> 
<dd>Report realtime priority and scheduling policy information. The following values may be displayed:</dd>
</dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task being monitored.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task being monitored.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task being monitored.</dd> 
<dt>prio</dt> 
<dd>The realtime priority of the task being monitored.</dd> 
<dt>policy</dt> 
<dd>The scheduling policy of the task being monitored.</dd> 
<dt>Command</dt> 
<dd>The command name of the task.</dd>
</dl> <dl> 
<dt><b>-r</b></dt> 
<dd>Report page faults and memory utilization. <p>When reporting statistics for individual tasks, the following values may be displayed:</p> </dd>
</dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task being monitored.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task being monitored.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task being monitored.</dd> 
<dt>minflt/s</dt> 
<dd>Total number of minor faults the task has made per second, those which have not required loading a memory page from disk.</dd> 
<dt>majflt/s</dt> 
<dd>Total number of major faults the task has made per second, those which have required loading a memory page from disk.</dd> 
<dt>VSZ</dt> 
<dd>Virtual Size: The virtual memory usage of entire task in kibibytes.</dd> 
<dt>RSS</dt> 
<dd>Resident Set Size: The non-swapped physical memory used by the task in kibibytes.</dd> 
<dt>%MEM</dt> 
<dd>The tasks's currently used share of available physical memory.</dd> 
<dt>Command</dt> 
<dd>The command name of the task.</dd>
<dd>When reporting global statistics for tasks and all their children, the following values may be displayed:</dd></dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task which is being monitored together with its children.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task which is being monitored together with its children.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task which is being monitored together with its children.</dd> 
<dt>minflt-nr</dt> 
<dd>Total number of minor faults made by the task and all its children, and collected during the interval of time.</dd> 
<dt>majflt-nr</dt> 
<dd>Total number of major faults made by the task and all its children, and collected during the interval of time.</dd> 
<dt>Command</dt> 
<dd>The command name of the task which is being monitored together with its children.</dd>
</dl> <dl> 
<dt><b>-s</b></dt> 
<dd>Report stack utilization. The following values may be displayed:</dd>
</dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task being monitored.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task being monitored.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task being monitored.</dd> 
<dt>StkSize</dt> 
<dd>The amount of memory in kibibytes reserved for the task as stack, but not necessarily used.</dd> 
<dt>StkRef</dt> 
<dd>The amount of memory in kibibytes used as stack, referenced by the task.</dd> 
<dt>Command</dt> 
<dd>The command name of the task.</dd>
</dl> <dl> 
<dt><b>-T { TASK | CHILD | ALL }</b></dt> 
<dd>This option specifies what has to be monitored by the <b>pidstat </b>command. The <b>TASK</b> keyword indicates that statistics are to be reported for individual tasks (this is the default option) whereas the <b>CHILD</b> keyword indicates that statistics are to be globally reported for the selected tasks and all their children. The <b>ALL</b> keyword indicates that statistics are to be reported for individual tasks and globally for the selected tasks and their children. <p>Note: Global statistics for tasks and all their children are not available for all options of <b>pidstat.</b> Also these statistics are not necessarily relevant to current time interval: The statistics of a child process are collected only when it finishes or it is killed.</p> </dd> 
<dt><b>-t</b></dt> 
<dd>Also display statistics for threads associated with selected tasks. <p>This option adds the following values to the reports:</p> </dd>
</dl> <dl> 
<dt>TGID</dt> 
<dd>The identification number of the thread group leader.</dd> 
<dt>TID</dt> 
<dd>The identification number of the thread being monitored.</dd>
</dl> <dl> 
<dt><b>-U [ </b><i>username </i><b>]</b></dt> 
<dd>Display the real user name of the tasks being monitored instead of the UID. If <i>username</i> is specified, then only tasks belonging to the specified user are displayed.</dd> 
<dt><b>-u</b></dt> 
<dd>Report CPU utilization. <p>When reporting statistics for individual tasks, the following values may be displayed:</p> </dd>
</dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task being monitored.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task being monitored.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task being monitored.</dd> 
<dt>%usr</dt> 
<dd>Percentage of CPU used by the task while executing at the user level (application), with or without nice priority. Note that this field does NOT include time spent running a virtual processor.</dd> 
<dt>%system</dt> 
<dd>Percentage of CPU used by the task while executing at the system level (kernel).</dd> 
<dt>%guest</dt> 
<dd>Percentage of CPU spent by the task in virtual machine (running a virtual processor).</dd> 
<dt>%wait</dt> 
<dd>Percentage of CPU spent by the task while waiting to run.</dd> 
<dt>%CPU</dt> 
<dd>Total percentage of CPU time used by the task. In an SMP environment, the task's CPU usage will be divided by the total number of CPU's if option <b>-I</b> has been entered on the command line.</dd> 
<dt>CPU</dt> 
<dd>Processor number to which the task is attached.</dd> 
<dt>Command</dt> 
<dd>The command name of the task.</dd>
<dd>When reporting global statistics for tasks and all their children, the following values may be displayed:</dd></dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task which is being monitored together with its children.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task which is being monitored together with its children.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task which is being monitored together with its children.</dd> 
<dt>usr-ms</dt> 
<dd>Total number of milliseconds spent by the task and all its children while executing at the user level (application), with or without nice priority, and collected during the interval of time. Note that this field does NOT include time spent running a virtual processor.</dd> 
<dt>system-ms</dt> 
<dd>Total number of milliseconds spent by the task and all its children while executing at the system level (kernel), and collected during the interval of time.</dd> 
<dt>guest-ms</dt> 
<dd>Total number of milliseconds spent by the task and all its children in virtual machine (running a virtual processor).</dd> 
<dt>Command</dt> 
<dd>The command name of the task which is being monitored together with its children.</dd>
</dl> <dl> 
<dt><b>-V</b></dt> 
<dd>Print version number then exit.</dd> 
<dt><b>-v</b></dt> 
<dd>Report values of some kernel tables. The following values may be displayed:</dd>
</dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task being monitored.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task being monitored.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task being monitored.</dd> 
<dt>threads</dt> 
<dd>Number of threads associated with current task.</dd> 
<dt>fd-nr</dt> 
<dd>Number of file descriptors associated with current task.</dd> 
<dt>Command</dt> 
<dd>The command name of the task.</dd>
</dl> <dl> 
<dt><b>-w</b></dt> 
<dd>Report task switching activity (kernels 2.6.23 and later only). The following values may be displayed:</dd>
</dl> <dl> 
<dt>UID</dt> 
<dd>The real user identification number of the task being monitored.</dd> 
<dt>USER</dt> 
<dd>The name of the real user owning the task being monitored.</dd> 
<dt>PID</dt> 
<dd>The identification number of the task being monitored.</dd> 
<dt>cswch/s</dt> 
<dd>Total number of voluntary context switches the task made per second. A voluntary context switch occurs when a task blocks because it requires a resource that is unavailable.</dd> 
<dt>nvcswch/s</dt> 
<dd>Total number of non voluntary context switches the task made per second. An involuntary context switch takes place when a task executes for the duration of its time slice and then is forced to relinquish the processor.</dd> 
<dt>Command</dt> 
<dd>The command name of the task.</dd>
</dl>  <h2>ENVIRONMENT</h2>
<p>The <b>pidstat</b> command takes into account the following environment variables:</p>
<dl> 
<dt><b>S_COLORS</b></dt> 
<dd>By default statistics are displayed in color when the output is connected to a terminal. Use this variable to change the settings. Possible values for this variable are <i>never</i>, <i>always </i>or <i>auto</i> (the latter is equivalent to the default settings). <br/> Please note that the color (being red, yellow, or some other color) used to display a value is not indicative of any kind of issue simply because of the color. It only indicates different ranges of values.</dd> 
<dt><b>S_COLORS_SGR</b></dt> 
<dd>Specify the colors and other attributes used to display statistics on the terminal. Its value is a colon-separated list of capabilities that defaults to <b>I=32;22:N=34;1:W=35;1:X=31;1:Z=34;22</b>. Supported capabilities are:</dd>
</dl> <dl> 
<dt><b>I=</b></dt> 
<dd>SGR (Select Graphic Rendition) substring for item values like PID, UID or CPU number.</dd> 
<dt><b>N=</b></dt> 
<dd>SGR substring for non-zero statistics values and for tasks names.</dd> 
<dt><b>W=</b> (or <b>M=</b>)</dt> 
<dd>SGR substring for percentage values in the range from 75% to 90% (or in the range 10% to 25% depending on the metric's meaning).</dd> 
<dt><b>X=</b> (or <b>H=</b>)</dt> 
<dd>SGR substring for percentage values greater than or equal to 90% (or lower than or equal to 10% depending on the metric's meaning).</dd> 
<dt><b>Z=</b></dt> 
<dd>SGR substring for zero values and for threads names.</dd>
</dl> <dl> 
<dt><b>S_TIME_FORMAT</b></dt> 
<dd>If this variable exists and its value is <b>ISO</b> then the current locale will be ignored when printing the date in the report header. The <b>pidstat</b> command will use the ISO 8601 format (YYYY-MM-DD) instead. The timestamp will also be compliant with ISO 8601 format.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>pidstat 2 5</b></dt> 
<dd>Display five reports of CPU statistics for every active task in the system at two second intervals.</dd> 
<dt><b>pidstat -r -p 1643 2 5</b></dt> 
<dd>Display five reports of page faults and memory statistics for PID 1643 at two second intervals.</dd> 
<dt><b>pidstat -C &quot;fox|bird&quot; -r -p ALL</b></dt> 
<dd>Display global page faults and memory statistics for all the processes whose command name includes the string &quot;fox&quot; or &quot;bird&quot;.</dd> 
<dt><b>pidstat -T CHILD -r 2 5</b></dt> 
<dd>Display five reports of page faults statistics at two second intervals for the child processes of all tasks in the system. Only child processes with non-zero statistics values are displayed.  </dd>
</dl> <h2>BUGS</h2>
<p><i>/proc </i>filesystem must be mounted for the <b>pidstat </b>command to work.</p>
<p>Although <b>pidstat</b> displays units corresponding to kilobytes (kB), megabytes (MB)..., it actually uses kibibytes (kiB), mebibytes (MiB)... A kibibyte is equal to 1024 bytes, and a mebibyte is equal to 1024 kibibytes.</p>
 <h2>FILES</h2>
<p><i>/proc </i>contains various files with system statistics.</p>
 <h2>AUTHOR</h2>
<p>Sebastien Godard (sysstat &lt;at&gt; orange.fr)</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sar/">sar</a></b>(1), <b><a href="/docs/linux/man/1-top/">top</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-mpstat/">mpstat</a></b>(1), <b><a href="/docs/linux/man/1-iostat/">iostat</a></b>(1), <b><a href="/docs/linux/man/8-vmstat/">vmstat</a></b>(8)</p>
<p><i>https://github.com/sysstat/sysstat</i> <br/> <i>https://sysstat.github.io/</i></p>
