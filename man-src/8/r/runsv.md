---
title: "runsv(8)"
name: "runsv"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runsv/"
description: "runsv – starts and monitors a service and optionally an appendant log service"
---

<p>runsv – starts and monitors a service and optionally an appendant log service</p> <h2>SYNOPSIS</h2>
<pre><code>runsv service</code></pre><h2>DESCRIPTION</h2>
<p><i>service</i> must be a directory.</p>
<p><b>runsv</b> switches to the directory <i>service</i> and starts ./run. If ./run exits and ./finish exists, <b>runsv</b> starts ./finish. If ./finish doesn't exist or ./finish exits, <b>runsv</b> restarts ./run.</p>
<p>If ./run or ./finish exit immediately, <b>runsv</b> waits a second before starting ./finish or restarting ./run.</p>
<p>Two arguments are given to ./finish. The first one is ./run's exit code, or -1 if ./run didn't exit normally. The second one is the least significant byte of the exit status as determined by <b><a href="/docs/linux/man/2-waitpid/">waitpid</a></b>(2); for instance it is 0 if ./run exited normally, and the signal number if ./run was terminated by a signal. If <b>runsv</b> cannot start ./run for some reason, the exit code is 111 and the status is 0.</p>
<p>If the file <i>service</i>/down exists, <b>runsv</b> does not start ./run immediately. The control interface (see below) can be used to start the service and to give other commands to <b>runsv</b>.</p>
<p>If the directory <i>service</i>/log exists, <b>runsv</b> creates a pipe, redirects <i>service</i>/run's and <i>service</i>/finish's standard output to the pipe, switches to the directory <i>service</i>/log and starts ./run. The standard input of <i>service</i>/log/run is redirected to read from the pipe.</p>
<p><b>runsv</b> maintains status information in a binary format (compatible to the daemontools' <b>supervise</b> program) in <i>service</i>/supervise/status and <i>service</i>/log/supervise/status, and in a human-readable format in <i>service</i>/supervise/stat, <i>service</i>/log/supervise/stat, <i>service</i>/supervise/pid, <i>service</i>/log/supervise/pid.</p> <h2>CONTROL</h2>
<p>The named pipes <i>service</i>/supervise/control, and (optionally) <i>service</i>/log/supervise/control are provided to give commands to <b>runsv</b>. You can use <b>sv</b>(8) to control the service or just write one of the following characters to the named pipe:</p>
<dl> 
<dt><b>u</b></dt> 
<dd>Up. If the service is not running, start it. If the service stops, restart it.</dd> 
<dt><b>d</b></dt> 
<dd>Down. If the service is running, send it a TERM signal, and then a CONT signal. If ./run exits, start ./finish if it exists. After it stops, do not restart service.</dd> 
<dt><b>o</b></dt> 
<dd>Once. If the service is not running, start it. Do not restart it if it stops.</dd> 
<dt><b>p</b></dt> 
<dd>Pause. If the service is running, send it a STOP signal.</dd> 
<dt><b>c</b></dt> 
<dd>Continue. If the service is running, send it a CONT signal.</dd> 
<dt><b>h</b></dt> 
<dd>Hangup. If the service is running, send it a HUP signal.</dd> 
<dt><b>a</b></dt> 
<dd>Alarm. If the service is running, send it a ALRM signal.</dd> 
<dt><b>i</b></dt> 
<dd>Interrupt. If the service is running, send it a INT signal.</dd> 
<dt><b>q</b></dt> 
<dd>Quit. If the service is running, send it a QUIT signal.</dd> 
<dt><b>1</b></dt> 
<dd>User-defined 1. If the service is running, send it a USR1 signal.</dd> 
<dt><b>2</b></dt> 
<dd>User-defined 2. If the service is running, send it a USR2 signal.</dd> 
<dt><b>t</b></dt> 
<dd>Terminate. If the service is running, send it a TERM signal.</dd> 
<dt><b>k</b></dt> 
<dd>Kill. If the service is running, send it a KILL signal.</dd> 
<dt><b>x</b></dt> 
<dd>Exit. If the service is running, send it a TERM signal, and then a CONT signal. Do not restart the service. If the service is down, and no log service exists, <b>runsv</b> exits. If the service is down and a log service exists, <b>runsv</b> closes the standard input of the log service, and waits for it to terminate. If the log service is down, <b>runsv</b> exits. This command is ignored if it is given to <i>service</i>/log/supervise/control.</dd>
</dl>
<p>Example: to send a TERM signal to the socklog-unix service, either do <br/> # sv term /etc/service/socklog-unix <br/> or <br/> # printf t &gt;/etc/service/socklog-unix/supervise/control</p>
<p><b><a href="/docs/linux/man/1-printf/">printf</a></b>(1) usually blocks if no <b>runsv</b> process is running in the service directory.</p> <h2>CUSTOMIZE CONTROL</h2>
<p>For each control character <i>c</i> other than <b>o</b>, <b>d</b>, and <b>x</b> sent to the control pipe, <b>runsv</b> first checks if <i>service/control/<i>c</i></i> <i>exists and is executable.</i> <i>If so, it starts</i> <i>service/control/<i>c</i></i> <i>and waits for it to terminate, before interpreting the command.</i> <i>If the program exits with return code 0,</i> <b>runsv</b> refrains from sending the service the corresponding signal. The command <b>o</b> is always considered as command <b>u</b>. On command <b>d</b> first <i>service/control/t</i> is checked, and then <i>service/control/d.</i> On command <b>x</b> first <i>service/control/t</i> is checked, and then <i>service/control/x.</i> Specifically:</p>
<p>If the service is running or paused, control characters <b>d</b> and <b>x</b> are handled as follows:</p>
<dl> 
<dt><b>1.</b></dt> 
<dd><b>runsv</b> checks whether <i>service/control/t</i> exists and is executable and runs it if yes.</dd> 
<dt><b>2.</b></dt> 
<dd>If <i>service/control/t</i> exits nonzero, or is not executable or doesn't exist, <b>runsv</b> sends the service a TERM signal.</dd> 
<dt><b>3.</b></dt> 
<dd><b>runsv</b> sends the service a CONT signal, disregarding <i>service/control/c</i> even if it exists and is executable.</dd> 
<dt><b>4.</b></dt> 
<dd><b>runsv</b> checks whether <i>service/control/d (or control/x)</i> exists and is executable and runs it if yes. Its exit status is ignored.</dd>
</dl>
<p>The control program runs with the process id of <i>service</i> as its first argument, or the empty string if there's no pid.</p>
<p>The control of the optional log service cannot be customized.</p> <h2>SIGNALS</h2>
<p>If <b>runsv</b> receives a TERM signal, it acts as if the character x was written to the control pipe.</p> <h2>EXIT CODES</h2>
<p><b>runsv</b> exits 111 on an error on startup or if another <b>runsv</b> is running in <i>service</i>.</p>
<p><b>runsv</b> exits 0 if it was told to exit.</p> <h2>SEE ALSO</h2>
<p>sv(8), chpst(8), svlogd(8), runit(8), runit-init(8), runsvdir(8), runsvchdir(8), utmpset(8)</p>
<p>https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
