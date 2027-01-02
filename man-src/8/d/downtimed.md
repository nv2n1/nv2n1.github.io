---
title: "downtimed(8)"
name: "downtimed"
section: "8"
letter: "d"
url: "/docs/linux/man/8-downtimed/"
description: "downtimed – system downtime monitoring and reporting daemon"
---

<p>downtimed – system downtime monitoring and reporting daemon</p> <h2>SYNOPSIS</h2>
<pre><code>downtimed [-D] [-d datadir] [-F] [-f timefmt] [-l log] [-p pidfile] [-S] [-s sleep]
downtimed -v</code></pre><h2>DESCRIPTION</h2>
<p>The <b>downtimed</b> daemon waits in the background, frequently updating a time stamp file on the disk. If the daemon is killed with a signal associated with a normal system shutdown procedure, it records the shutdown time on the disk.</p>
<p>When the daemon is restarted during the next boot process, it reports how long the system was down and whether it was properly shut down or crashed. The downtime report is output to the system log or to a specified log file. Also a record is appended to the downtime database.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Do not create nor update the downtime database.</dd> 
<dt><b>-d <i>datadir</i></b></dt> 
<dd>The directory where the time stamp files as well as the downtime database are located. The default directory is determined at compile time.</dd> 
<dt><b>-F</b></dt> 
<dd>Do not call <b><a href="/docs/linux/man/3-daemon/">daemon</a></b>(3) to <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) to background. Useful with modern system service managers such as <b>systemd</b>(8)<b>,</b> <b>launchd</b>(8) and others.</dd> 
<dt><b>-f <i>timefmt</i></b></dt> 
<dd>Specify the time and date format to use when reporting using <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) syntax. The default is &quot;%F %T&quot;.</dd> 
<dt><b>-l <i>log</i></b></dt> 
<dd>Logging destination. If the argument contains a slash (/) it is interpreted to be a path name to a log file, which will be created if it does not exist already. Otherwise it is interpreted as a syslog facility name. The default logging destination is &quot;daemon&quot; which means that the messages are written to syslog with the daemon facility code.</dd> 
<dt><b>-p <i>pidfile</i></b></dt> 
<dd>The location of the file which keeps track of the process ID of the running daemon process. The system default location is determined at compile time. May be disabled by specifying &quot;none&quot;.</dd> 
<dt><b>-S</b></dt> 
<dd>Normally <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2) is performed after each update of the time stamp. This option disables the <b><a href="/docs/linux/man/2-fsync/">fsync</a></b>(2). It reduces the load on the disk system but makes the downtime measurement less reliable.</dd> 
<dt><b>-s <i>sleep</i></b></dt> 
<dd>Defines how long to sleep between each update of the on-disk time stamp file. More frequent updates result in more accurate downtime reporting in the case of a system crash. Less frequent updates decrease the amount of disk writes performed. The default is to sleep 15 seconds between each update. If you are using a flash memory based SSD or other disk which has limited amount of write cycles per block, it might be a good idea to set the sleep time to a higher value to prolong the lifetime of the storage device.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the program version number, copyright message and the default settings.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>Close and re-open the output log. Use in case you want to rotate the log file.</dd> 
<dt><b>SIGTERM and SIGINT</b></dt> 
<dd>Terminate gracefully. These signals signify that a graceful system shutdown is in process.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The daemon exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b>downtimes</b>(1), <b>syslog.conf</b>(5), https://dist.epipe.com/downtimed/</p> <h2>BUGS</h2>
<p>The reporting accuracy in case of a system crash depends on how often the time stamp is updated.</p>
<p>Finding out the system startup time is very operating system specific. If the program does not have specific code to support your operating system, it assumes that the system started when the daemon started.</p>
<p>Reporting is inaccurate if the system clock changes during system downtime or startup process. Daylight saving time changes have no effect as all calculations are done using UTC.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2016 Janne Snabb. All rights reserved.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<p>1. Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</p>
<p>2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</p>
<p>THIS SOFTWARE IS PROVIDED BY THE AUTHOR AND CONTRIBUTORS ``AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE AUTHOR OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
