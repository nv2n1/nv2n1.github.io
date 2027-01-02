---
title: "multilog(8)"
name: "multilog"
section: "8"
letter: "m"
url: "/docs/linux/man/8-multilog/"
description: "multilog – reads a sequence of lines from stdin and appends selected lines to any number of logs."
---

<p>multilog – reads a sequence of lines from stdin and appends selected lines to any number of logs.</p> <h2>SYNOPSIS</h2>
<pre><code>multilog script</code></pre><h2>DESCRIPTION</h2>
<p><i>script</i> consists of any number of arguments. Each argument specifies one action. The actions are carried out in order for each line of input. Note that actions may contain shell metacharacters that need to be quoted when <b>multilog</b> is run from a shell.</p>
<p><b>multilog</b> exits 0 when it sees the end of stdin. If stdin has a partial final line then <b>multilog</b> inserts a final newline.</p>
<p><b>multilog</b> writes a message to stderr and exits 111, without reading any input, if it runs out of memory or if another <b>multilog</b> process is writing to one of the same automatically rotated logs.</p>
<p>If <b>multilog</b> has trouble writing to disk after it starts reading input, it writes a message to stderr, pauses, and tries again, without losing any data. Note that this may block any program feeding input to <b>multilog</b>.</p>
<p>If <b>multilog</b> receives a TERM signal, it will read and process data until the next newline, and then exit, leaving stdin at the first byte of data it has not processed.</p> <h2>SELECTING LINES</h2>
<p>Each line is initially selected. The action</p>
<dl> 
<dt><b>-<i>pattern</i></b></dt> 
<dd>deselects the line if <i>pattern</i> matches the line. The action</dd> 
<dt><b>+<i>pattern</i></b></dt> 
<dd>selects the line if <i>pattern</i> matches the line.</dd>
</dl>
<p><i>pattern</i> is a string of stars and non-stars. It matches any concatenation of strings matched by all the stars and non-stars in the same order. A non-star matches itself. A star before the end of <i>pattern</i> matches any string that does not include the next character in <i>pattern</i>. A star at the end of <i>pattern</i> matches any string.</p>
<p>For example, the action</p>
<p> <br/> +hello</p>
<p>selects hello. It does not select hello world.</p>
<p>The action</p>
<p> <br/> -named[*]: Cleaned cache *</p>
<p>deselects named[135]: Cleaned cache of 3121 RRs. The first star matches any string that does not include a right bracket.</p>
<p>The action</p>
<p> <br/> -*</p>
<p>deselects every line.</p>
<p>To save memory, <b>multilog</b> actually checks pattern against only the first 1000 characters of each line.</p> <h2>ALERTS</h2>
<p>The action</p>
<dl> 
<dt><b>e</b></dt> 
<dd>prints (the first 200 bytes of) each selected line to stderr.</dd>
</dl> <h2>STATUS FILES</h2>
<p>The action</p>
<dl> 
<dt><b>=<i>file</i></b></dt> 
<dd>replaces the contents of <i>file</i> with (the first 1000 bytes of) each selected line, padded with newlines to 1001 bytes. There is no protection of <i>file</i> against power outages. <p>For example, the sequence of actions</p> <p> <br/> -* <br/> +STAT* <br/> =log/status</p> <p>maintains log/status as a copy of the most recent line starting with STAT.</p> </dd>
</dl> <h2>TIMESTAMPING</h2>
<p>The action</p>
<dl> 
<dt><b>t</b></dt> 
<dd>inserts an @, a precise timestamp, and a space in front of each line, using the same format as <b>tai64n</b>(8). This is required to be the first action.</dd>
</dl>
<p>Patterns apply to the line after the timestamp is inserted. For example, if</p>
<p> <br/> multilog t '-*' '+* fatal: *' ./main</p>
<p>reads the line</p>
<p> <br/> fatal: out of memory</p>
<p>then it will log a line such as</p>
<p> <br/> @400000003b4a39c23294b13c fatal: out of memory</p>
<p>with the first * matching the timestamp.</p>
<p>You can use <b>tai64nlocal</b>(8) to convert these timestamps to human-readable form.</p> <h2>AUTOMATICALLY ROTATED LOGS</h2>
<p>If <i>dir</i> starts with a dot or slash then the action</p>
<dl> 
<dt><i>dir</i></dt> 
<dd>appends each selected line to a log named <i>dir</i>. If <i>dir</i> does not exist, <b>multilog</b> creates it. <p>Do not attempt to write to one log from two simultaneous <b>multilog</b> processes, or two actions in one process.</p> <p>The log format is as follows. <i>dir</i> is a directory containing some number of old log files, a log file named <i>current</i>, and other files for <b>multilog</b> to keep track of its actions. Each old log file has a name beginning with @, continuing with a precise timestamp showing when the file was finished, and ending with one of the following codes:</p> </dd> 
<dt><b>.s</b></dt> 
<dd>This file is completely processed and safely written to disk.</dd> 
<dt><b>.u</b></dt> 
<dd>This file was being created at the moment of an outage. It may have been truncated and has not been processed. <p>Beware that NFS, async filesystems, and softupdates filesystems may discard files that were not safely written to disk before an outage.</p> <p>While <b>multilog</b> is running, <i>current</i> has mode 644. If <b>multilog</b> sees the end of stdin, it writes <i>current</i> safely to disk, and sets the mode of <i>current</i> to 744. When it restarts, it sets the mode of <i>current</i> back to 644 and continues writing new lines.</p> <p>When <b>multilog</b> decides that <i>current</i> is big enough, it writes <i>current</i> safely to disk, sets the mode of <i>current</i> to 744, and renames <i>current</i> as an old log file. The action</p> </dd> 
<dt><b>s<i>size</i></b></dt> 
<dd>sets the maximum file size for subsequent <i>dir</i> actions. <b>multilog</b> will decide that <i>current</i> is big enough if <i>current</i> has <i>size</i> bytes. (<b>multilog</b> will also decide that <i>current</i> is big enough if it sees a newline within 2000 bytes of the maximum file size; it tries to finish log files at line boundaries.) <i>size</i> must be between 4096 and 16777215. The default maximum file size is 99999. <p>In versions 0.75 and above: If <b>multilog</b> receives an ALRM signal, it immediately decides that <i>current</i> is big enough, if <i>current</i> is nonempty. The action</p> </dd> 
<dt><b>n<i>num</i></b></dt> 
<dd>sets the number of log files for subsequent <i>dir</i> actions. After renaming <i>current</i>, if <b>multilog</b> sees <i>num</i> or more old log files, it removes the old log file with the smallest timestamp. <i>num</i> must be at least 2. The default number of log files is 10. The action</dd> 
<dt><b>!<i>processor</i></b></dt> 
<dd>sets a <i>processor</i> for subsequent <i>dir</i> actions. <b>multilog</b> will feed <i>current</i> through <i>processor</i> and save the output as an old log file instead of <i>current</i>. <b>multilog</b> will also save any output that <i>processor</i> writes to descriptor 5, and make that output readable on descriptor 4 when it runs <i>processor</i> on the next log file. For reliability, <i>processor</i> must exit nonzero if it has any trouble creating its output; <b>multilog</b> will then run it again. Note that running <i>processor</i> may block any program feeding input to <b>multilog</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>supervise(8), svc(8), svok(8), svstat(8), svscanboot(8), svscan(8), readproctitle(8), fghack(8), pgrphack(8), tai64n(8), tai64nlocal(8), setuidgid(8), envuidgid(8), envdir(8), softlimit(8), setlock(8)</p>
<p>http://cr.yp.to/daemontools.html</p>
