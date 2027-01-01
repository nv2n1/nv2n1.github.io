---
title: "clamonacc(8)"
name: "clamonacc"
section: "8"
letter: "c"
url: "/docs/linux/man/8-clamonacc/"
description: "clamonacc – an anti-virus on-access scanning daemon and clamd client"
---

<p>clamonacc – an anti-virus on-access scanning daemon and clamd client</p> <h2>SYNOPSIS</h2>
<pre><code>clamonacc [options]</code></pre><h2>DESCRIPTION</h2>
<p>The clamonacc daemon registers for file access notifications from the Linux kernel and in response, submits scans to the clamd scanning daemon for a verdict. On-Access is only available on Linux systems. On Linux, On-Access requires a kernel version &gt;= 3.8. This is because it leverages a kernel api called fanotify to block processes from attempting to access malicious files. This prevention occurs in kernel-space, and thus offers stronger protection than a purely user-space solution.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Output help information and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Be verbose.</dd> 
<dt><b>-l FILE, --log=FILE</b></dt> 
<dd>Save the scan report to FILE.</dd> 
<dt><b>-F, --foreground</b></dt> 
<dd>Run in foreground; do not daemonize.</dd> 
<dt><b>-W FILE, --watch-list=FILE</b></dt> 
<dd>Watch directories from FILE.</dd> 
<dt><b>-e FILE, --exclude-list=FILE</b></dt> 
<dd>Exclude directories from FILE.</dd> 
<dt><b>-p A[:I], --ping A[:I]</b></dt> 
<dd>Ping clamd up to [A] times at optional interval [I] until it responds.</dd> 
<dt><b>-w, --wait</b></dt> 
<dd>Wait up to 30 seconds for clamd to start. Optionally use alongside ping to set attempts [A] and interval [I] to check clamd.</dd> 
<dt><b>--remove</b></dt> 
<dd>Remove infected files. <b>Be careful.</b></dd> 
<dt><b>--move=DIRECTORY</b></dt> 
<dd>Move infected files into DIRECTORY.</dd> 
<dt><b>--copy=DIRECTORY</b></dt> 
<dd>Copy infected files into DIRECTORY.</dd> 
<dt><b>-c FILE, --config-file=FILE</b></dt> 
<dd>Read configuration from FILE.</dd> 
<dt><b>--allmatch</b></dt> 
<dd>Continue scanning within file after finding a match.</dd> 
<dt><b>--fdpass</b></dt> 
<dd>Pass the file descriptor permissions to clamd. This is useful if clamd is running as a different user as it is faster than streaming the file to clamd. Only available if connected to clamd via local(unix) socket.</dd> 
<dt><b>--stream</b></dt> 
<dd>Forces file streaming to clamd. This is generally not needed as clamdscan detects automatically if streaming is required. This option only exists for debugging and testing purposes, in all other cases --fdpass is preferred.</dd>
</dl> <h2>SIGNALS</h2>
<p>ClamOnAcc recognizes the following signals:</p>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Reopen the logfile.</dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>Reload the signature databases.</dd> 
<dt><b>SIGTERM</b></dt> 
<dd>Perform a clean exit.</dd>
</dl> <h2>FILES</h2>
<p>/etc/clamav/clamd.conf</p> <h2>CREDITS</h2>
<p>Please check the full documentation for credits.</p> <h2>AUTHOR</h2>
<p>Tomasz Kojm &lt;tkojm@clamav.net&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-clamd-conf/">clamd.conf</a>(5), <a href="/docs/linux/man/8-clamd/">clamd</a>(8)</p>
