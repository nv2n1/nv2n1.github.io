---
title: "bbackupd(8)"
name: "bbackupd"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bbackupd/"
description: "bbackupd – Box Backup client daemon"
---

<p>bbackupd – Box Backup client daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bbackupd [-DFkqvVT] [-c config-file] [-t tag]</code></pre><h2>DESCRIPTION</h2>
<p><b>bbackupd</b> runs on client computers in the background, finding new files to back up. When it is time for a backup, <b>bbackupd</b> will connect to the server (<b>bbstored</b>) to upload the files.</p>
<p>A running <b>bbackupd</b> daemon can be controlled with the <b>bbackupctl</b> command, to make it shut down, reload its configuration, or start an immediate backup.</p>
<p><b>bbackupd</b> needs to be configured to tell it which files to back up, how often, and to which server (running <b>bbstored</b>). See the Client Configuration page for more information. For this, you must write a configuration file. You must either place it in the default location, or tell <b>bbackupd</b> where to find it.</p>
<p>You can check the default location with the <b>-h</b> option. The default on Unix systems is usually <i>/etc/box/bbackupd.conf</i>. On Windows systems, it is <i>bbackupd.conf</i> in the same directory where <b>bbackupd.exe</b> is located. If bbackupd cannot find or read the configuration file, it will log an error message and exit.</p>
<p><b>bbackupd</b> usually writes log messages to the system logs, using the facility <b>local5</b>, which you can use to filter them to send them to a separate file. It can also write them to the console, see options below. If <b>bbackupd</b> is not doing what you expect, please check the logs first of all.</p> <h3>Options</h3>
<p><b>-c</b> config-file</p>
<p>Use the specified configuration file. If <b>-c</b> is omitted, the last argument is the configuration file. If none is specified, the default is used (see above).</p>
<p><b>-D</b></p>
<p>Debugging mode. Do not fork into the background (do not run as a daemon). Not available on Windows.</p>
<p><b>-F</b></p>
<p>No-fork mode. Same as <b>-D</b> for bbackupd. Not available on Windows.</p>
<p><b>-k</b></p>
<p>Keep console open after fork, keep writing log messages to it. Not available on Windows.</p>
<p><b>-q</b></p>
<p>Run more quietly. Reduce verbosity level by one. Available levels are <i>NOTHING</i>, <i>FATAL</i>, <i>ERROR</i>, <i>WARNING</i>, <i>NOTICE</i>, <i>INFO</i>, <i>TRACE</i>, <i>EVERYTHING</i>. Default level is <i>NOTICE</i> in non-debugging builds. Use once to drop to <i>WARNING</i> level, twice for <i>ERROR</i> level, four times for no logging at all.</p>
<p>-v</p>
<p>Run more verbosely. Increase verbosity level by one. Use once to raise to <i>INFO</i> level, twice for <i>TRACE</i> level, three times for <i>EVERYTHING</i> (currently the same as <i>TRACE</i>).</p>
<p><b>-V</b></p>
<p>Run at maximum verbosity (<i>EVERYTHING</i> level).</p>
<p><b>-t</b> tag</p>
<p>Tag each console message with specified marker. Mainly useful in testing when running multiple daemons on the same console.</p>
<p><b>-T</b></p>
<p>Timestamp each line of console output.</p> <h2>FILES</h2>
<p><i>/etc/box/bbackupd.conf</i></p> <h2>SEE ALSO</h2>
<p><b>bbackupd.conf</b>(5), <b>bbackupd-config</b>(8), <b>bbackupctl</b>(8)</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p>
