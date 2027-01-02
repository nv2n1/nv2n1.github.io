---
title: "resource_monitor(1)"
name: "resource_monitor"
section: "1"
letter: "r"
url: "/docs/linux/man/1-resource_monitor/"
description: "resource_monitor – monitors the cpu, memory, io, and disk usage of a tree of processes."
---

<p><b>resource_monitor</b> - monitors the cpu, memory, io, and disk usage of a tree of processes.</p>
 <h2>SYNOPSIS</h2>
<pre><code>resource_monitor [options] -- command [command-options]</code></pre><h2>DESCRIPTION</h2>
<p><b>resource_monitor</b> is a tool to monitor the computational resources used by the process created by the command given as an argument, and all its descendants. The monitor works while a process was running, therefore all the information reported should be considered just as an estimate (this is in contrast with direct methods, such as ptrace). It works on Linux, and can be used automatically by makeflow and work queue applications.</p>
<p>Additionally, the user can specify maximum resource limits in the form of a file, or a string given at the command line. If one of the resources goes over the limit specified, then the monitor terminates the task, and reports which resource went over the respective limits.</p>
<p>In systems that support it, <b>resource_monitor</b> wraps some libc functions to obtain a better estimate of the resources used.</p>
<p>Currently, the monitor does not support interactive applications. That is, if a process issues a read call from standard input, and standard input has not been redirected, then the tree process is terminated. This is likely to change in future versions of the tool.</p>
<p><b>resource_monitor</b> generates up to three log files: a summary file encoded as json with the maximum values of resource used, a time-series that shows the resources used at given time intervals, and a list of files that were opened during execution.</p>
<p>The summary file is a JSON document with the following fields. Unless indicated, all fields are an array with two values, a number that describes the measurement, and a string describing the units (e.g., [ measurement).</p>

<dl> 
 
<dd> <pre>command:                  the command line given as an argument
start:                    time at start of execution, since the epoch
end:                      time at end of execution, since the epoch
exit_type:                one of &quot;normal&quot;, &quot;signal&quot; or &quot;limit&quot; (a string)
signal:                   number of the signal that terminated the process
                          Only present if exit_type is signal
cores:                    maximum number of cores used
cores_avg:                number of cores as cpu_time/wall_time
exit_status:              final status of the parent process
max_concurrent_processes: the maximum number of processes running concurrently
total_processes:          count of all of the processes created
wall_time:                duration of execution, end - start
cpu_time:                 user+system time of the execution
virtual_memory:           maximum virtual memory across all processes
memory:                   maximum resident size across all processes
swap_memory:              maximum swap usage across all processes
bytes_read:               amount of data read from disk
bytes_written:            amount of data written to disk
bytes_received:           amount of data read from network interfaces
bytes_sent:               amount of data written to network interfaces
bandwidth:                maximum bandwidth used
total_files:              total maximum number of files and directories of
                          all the working directories in the tree
disk:                     size of all working directories in the tree
limits_exceeded:          resources over the limit with -l, -L options (JSON object)
peak_times:               seconds from start when a maximum occured (JSON object)
snapshots:                List of intermediate measurements, identified by
                          snapshot_name (JSON object)</pre> </dd>
</dl>
<p>The time-series log has a row per time sample. For each row, the columns have the following meaning (all columns are integers):</p>

<dl> 
 
<dd> <pre>wall_clock                the sample time, since the epoch, in microseconds
cpu_time                  accumulated user + kernel time, in microseconds
cores                     current number of cores used
max_concurrent_processes  concurrent processes at the time of the sample
virtual_memory            current virtual memory size, in MB
memory                    current resident memory size, in MB
swap_memory               current swap usage, in MB
bytes_read                accumulated number of bytes read, in bytes
bytes_written             accumulated number of bytes written, in bytes
bytes_received            accumulated number of bytes received, in bytes
bytes_sent                accumulated number of bytes sent, in bytes
bandwidth                 current bandwidth, in bps
total_files               current number of files and directories, across all
                          working directories in the tree
disk                      current size of working directories in the tree, in MB</pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b> -d,--debug=<i>&lt;subsystem&gt;</i></b></dt> 
<dd>Enable debugging for this subsystem.</dd> 
<dt><b> -o,--debug-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Write debugging output to this file. By default, debugging is sent to stderr (&quot;:stderr&quot;). You may specify logs to be sent to stdout (&quot;:stdout&quot;) instead.</dd> 
<dt><b> -v,--version</b></dt> 
<dd>Show version string.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show help text.</dd> 
<dt><b> -i,--interval=<i>&lt;n&gt;</i></b></dt> 
<dd>Maximum interval between observations, in seconds (default=1).</dd> 
<dt><b> --pid=<i>&lt;pid&gt;</i></b></dt> 
<dd>Track pid instead of executing a command line (warning: less precise measurements).</dd> 
<dt><b> --accurate-short-processes</b></dt> 
<dd>Accurately measure short running processes (adds overhead).</dd> 
<dt><b> -c,--sh=<i>&lt;str&gt;</i></b></dt> 
<dd>Read command line from str, and execute as '/bin/sh -c str'.</dd> 
<dt><b> -l,--limits-file=<i>&lt;file&gt;</i></b></dt> 
<dd>Use maxfile with list of var: value pairs for resource limits.</dd> 
<dt><b> -L,--limits=<i>&lt;string&gt;</i></b></dt> 
<dd>String of the form &quot;var: value, var: value&quot; to specify resource limits. (Could be specified multiple times.)</dd> 
<dt><b> -f,--child-in-foreground</b></dt> 
<dd>Keep the monitored process in foreground (for interactive use).</dd> 
<dt><b> --O,--with-output-files=<i>&lt;template&gt;</i></b></dt> 
<dd>Specify template for log files (default=resource-pid).</dd> 
<dt><b> --with-time-series</b></dt> 
<dd>Write resource time series to template.series.</dd> 
<dt><b> --with-inotify</b></dt> 
<dd>Write inotify statistics of opened files to default=template.files.</dd> 
<dt><b> -V,--verbatim-to-summary=<i>&lt;str&gt;</i></b></dt> 
<dd>Include this string verbatim in a line in the summary. (Could be specified multiple times.)</dd> 
<dt><b> --measure-dir=<i>&lt;dir&gt;</i></b></dt> 
<dd>Follow the size of dir. By default the directory at the start of execution is followed. Can be specified multiple times. See --without-disk-footprint below.</dd> 
<dt><b> --follow-chdir</b></dt> 
<dd>Follow the current working directories of the processes tree.</dd> 
<dt><b> --without-disk-footprint</b></dt> 
<dd>Do not measure working directory footprint. Overrides --measure-dir.</dd> 
<dt><b> --no-pprint</b></dt> 
<dd>Do not pretty-print summaries.</dd> 
<dt><b> --snapshot-events=<i>&lt;file&gt;</i></b></dt> 
<dd>Configuration file for snapshots on file patterns. See below.</dd> 
<dt><b> --catalog-task-name=<i>&lt;task-name&gt;</i></b></dt> 
<dd>Report measurements to catalog server with &quot;task&quot;=<i>&lt;task-name&gt;</i>.</dd> 
<dt><b> --catalog-project=<i>&lt;project&gt;</i></b></dt> 
<dd>Set project name of catalog update to <i>&lt;project&gt;</i> (default=<i>&lt;task-name&gt;&gt;</i>).</dd> 
<dt><b> --catalog=<i>&lt;catalog&gt;</i></b></dt> 
<dd>Use catalog server <i>&lt;catalog&gt;</i>. (default=catalog.cse.nd.edu:9097).</dd> 
<dt><b> --catalog-interval=<i>&lt;interval&gt;</i></b></dt> 
<dd>Send update to catalog every <i>&lt;interval&gt;</i> seconds. (default=30).</dd> 
<dt><b> --catalog-interval=<i>&lt;interval&gt;</i></b></dt> 
<dd>Send update to catalog every <i>&lt;interval&gt;</i> seconds. (default=30).</dd> 
<dt><b> --update-summary</b></dt> 
<dd>Update resource summary file every measurement interval.  <p>The limits file should contain lines of the form:</p>  </dd>
<dd> <pre>resource: max_value</pre> </dd></dl>
<p>It may contain any of the following fields, in the same units as defined for the summary file:</p>
<p>max_concurrent_processes, wall_time, cpu_time, virtual_memory, resident_memory, swap_memory, bytes_read, bytes_written, workdir_number_files_dirs, workdir_footprint</p>
 <h2>ENVIRONMENT VARIABLES</h2>

<dl> 
<dt>•</dt> 
<dd>CCTOOLS_RESOURCE_MONITOR_HELPER Location of the desired helper library to wrap libc calls. If not provided, a version of the helper library is packed with the resource_monitor executable.)   </dd>
</dl> <h2>EXIT STATUS</h2>

<ul> <li> <br/> 0 The command exit status was 0, and the monitor process ran without errors.</li> <li> <br/> 1 The command exit status was non-zero, and the monitor process ran without errors.</li> <li> <br/> 2 The command was terminated because it ran out of resources (see options -l, -L).</li> <li> <br/> 3 The command did not run succesfully because the monitor process had an error.  <p>To obtain the exit status of the original command, see the generated file with extension .summary.</p>   </li>
</ul> <h2>SNAPSHOTS</h2>
<p>The resource_monitor can be directed to take snapshots of the resources used according to the files created by the processes monitored. The typical use of monitoring snapshots is to set a watch on a log file, and generate a snapshot when a line in the log matches a pattern. To activate the snapshot facility, use the command line argument --snapshot-events=file, in which file is a JSON-encoded document with the following format:</p>

<dl> 
 
<dd> <pre>    {
        &quot;FILENAME&quot;: {
            &quot;from-start&quot;:boolean,
            &quot;from-start-if-truncated&quot;:boolean,
            &quot;delete-if-found&quot;:boolean,
            &quot;events&quot;: [
                {
                    &quot;label&quot;:&quot;EVENT_NAME&quot;,
                    &quot;on-create&quot;:boolean,
                    &quot;on-truncate&quot;:boolean,
                    &quot;on-pattern&quot;:&quot;REGEXP&quot;,
                    &quot;count&quot;:integer
                },
                {
                    &quot;label&quot;:&quot;EVENT_NAME&quot;,
                    ...
                }
            ]
        },
        &quot;FILENAME&quot;: {
            ...
    }</pre> </dd>
</dl>
<p>All fields but <b>label</b> are optional.</p>

<p> <br/> .IP • 4 <br/> FILENAME: Name of a file to watch. <br/> .IP • 4 <br/> from-start:boolean If FILENAME exits when the monitor starts running, process from line 1. Default: false, as monitored processes may be appending to already existing files. <br/> .IP • 4 <br/> from-start-if-truncated If FILENAME is truncated, process from line 1. Default: true, to account for log rotations. <br/> .IP • 4 <br/> delete-if-found Delete FILENAME when found. Default: false</p>
<p> <br/> .IP • 4 <br/> events:</p>
<p> <br/> .IP • 4 <br/> label Name that identifies the snapshot. Only alphanumeric, -, <br/> and _ characters are allowed. <br/> .IP • 4 <br/> on-create Take a snapshot every time the file is created. Default: false <br/> .IP • 4 <br/> on-delete Take a snapshot every time the file is deleted. Default: false <br/> .IP • 4 <br/> on-truncate Take a snapshot when the file is truncated. Default: false <br/> .IP • 4 <br/> on-pattern Take a snapshot when a line matches the regexp pattern. Default: none <br/> .IP • 4 <br/> count Maximum number of snapshots for this label. Default: -1 (no limit)</p>

<p>The snapshots are recorded both in the main resource summary file under the key <b>snapshots</b>, and as a JSON-encoded document, with the extension are identified with the key &quot;snapshot_name&quot;, which is a comma separated string of <b>label</b>(count) elements. A label corresponds to a name that identifies the snapshot, and the count is the number of times an event was triggered since last check (several events may be triggered, for example, when several matching lines are written to the log). Several events may have the same label, and exactly one of on-create, on-truncate, and on-pattern should be specified per event.</p>

 <h2>EXAMPLES</h2>
<p>To monitor 'sleep 10', at 2 second intervals, with output to sleep-log.summary, and with a monitor alarm at 5 seconds:</p>

<dl> 
 
<dd> <pre>% resource_monitor --interval=2 -L&quot;wall_time: 5&quot; -o sleep-log -- sleep 10</pre> </dd>
</dl>
<p>Execute 'date' and redirect its output to a file:</p>

<dl> 
 
<dd> <pre>% resource_monitor --sh 'date &gt; date.output'</pre> </dd>
</dl>
<p>It can also be run automatically from makeflow, by specifying the '-M' flag:</p>

<dl> 
 
<dd> <pre>% makeflow --monitor=some-log-dir Makeflow</pre> </dd>
</dl>
<p>In this case, makeflow wraps every command line rule with the monitor, and writes the resulting logs per rule in the some-log-dir directory</p>
<p>Additionally, it can be run automatically from Work Queue:</p>

<dl> 
 
<dd> <pre>q = work_queue_create_monitoring(port);
work_queue_enable_monitoring(q, some-log-dir, /*kill tasks on exhaustion*/ 1);</pre> </dd>
</dl>
<p>wraps every task with the monitor and writes the resulting summaries in some-log-file.</p>
 <h2>SNAPSHOTS EXAMPLES</h2>
<p>Generate a snapshot when &quot;my.log&quot; is created:</p>

<dl> 
 
<dd> <pre>{
    &quot;my.log&quot;:
        {
            &quot;events&quot;:[
                {
                    &quot;label&quot;:&quot;MY_LOG_STARTED&quot;,
                    &quot;on-create:true
                }
            ]
        }
}</pre> </dd>
</dl>
<p>Generate snapshots every time a line is added to &quot;my.log&quot;:</p>

<dl> 
 
<dd> <pre>{
    &quot;my.log&quot;:
        {
            &quot;events&quot;:[
                {
                    &quot;label&quot;:&quot;MY_LOG_LINE&quot;,
                    &quot;on-pattern&quot;:&quot;^.*$&quot;
                }
            ]
        }
}</pre> </dd>
</dl>
<p>Generate snapshots on particular lines of &quot;my.log&quot;:</p>

<dl> 
 
<dd> <pre>{
    &quot;my.log&quot;:
        {
            &quot;events&quot;:[
                {
                    &quot;label&quot;:&quot;started&quot;,
                    &quot;on-pattern&quot;:&quot;^# START&quot;
                },
                {
                    &quot;label&quot;:&quot;end-of-start&quot;,
                    &quot;on-pattern&quot;:&quot;^# PROCESSING&quot;
                }
                {
                    &quot;label&quot;:&quot;end-of-processing&quot;,
                    &quot;on-pattern&quot;:&quot;^# ANALYSIS&quot;
                }
            ]
        }
}</pre> </dd>
</dl>
<p>The monitor can also generate a snapshot when a particular file is created. The monitor can detected this file, generate a snapshot, and delete the file to get ready for the next snapshot. In the following example the monitor takes a snapshot everytime the file please-take-a-snapshot is created:</p>

<dl> 
 
<dd> <pre>{
    &quot;please-take-a-snapshot&quot;:
        {
            &quot;delete-if-found&quot;:true,
            &quot;events&quot;:[
                {
                    &quot;label&quot;:&quot;manual-snapshot&quot;,
                    &quot;on-create&quot;:true
                }
            ]
        }
}</pre> </dd>
</dl>

 <h2>BUGS AND KNOWN ISSUES</h2>

<ul> <li>The monitor cannot track the children of statically linked executables.</li> <li>The option --snapshot-events assumes that the watched files are written by appending to them. File truncation may not be detected if between checks the size of the file is larger or equal to the size after truncation. File checks are fixed at intervals of 1 second.   </li>
</ul> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
