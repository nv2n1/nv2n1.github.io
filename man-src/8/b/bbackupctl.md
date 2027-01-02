---
title: "bbackupctl(8)"
name: "bbackupctl"
section: "8"
letter: "b"
url: "/docs/linux/man/8-bbackupctl/"
description: "bbackupctl – Control the Box Backup client daemon"
---

<p>bbackupctl – Control the Box Backup client daemon</p> <h2>SYNOPSIS</h2>
<pre><code>bbackupctl [-q] [-c config-file] command</code></pre><h2>DESCRIPTION</h2>
<p><b>bbackupctl</b> sends commands to a running <b>bbackupd</b> daemon on a client machine. It can be used to force an immediate backup, tell the daemon to reload its configuration files or stop the daemon. If <b>bbackupd</b> is configured in snapshot mode, it will not back up automatically, and the <b>bbackupctl</b> must be used to tell it when to start a backup.</p>
<p>Communication with the bbackupd daemon takes place over a local socket (not over the network). Some platforms (notably Windows) can't determine if the user connecting on this socket has the correct credentials to execute the commands. On these platforms, ANY local user can interfere with bbackupd. To avoid this, remove the CommandSocket option from bbackupd.conf, which will also disable bbackupctl. See the Client Configuration page for more information.</p>
<p><b>bbackupctl</b> needs to read the <b>bbackupd</b> configuration file to find out the name of the CommandSocket. If you have to tell <b>bbackupd</b> where to find the configuration file, you will have to tell <b>bbackupctl</b> as well. The default on Unix systems is usually <i>/etc/box/bbackupd.conf</i>. On Windows systems, it is <i>bbackupd.conf</i> in the same directory where <b>bbackupd.exe</b> is located. If <b>bbackupctl</b> cannot find or read the configuration file, it will log an error message and exit.</p>
<p><b>bbackupctl</b> usually writes error messages to the console and the system logs. If it is not doing what you expect, please check these outputs first of all.</p>
<p><b>-q</b></p>
<p>Run in quiet mode.</p>
<p><b>-c</b> config-file</p>
<p>Specify configuration file.</p> <h3>Commands</h3>
<p>The following commands are available in bbackupctl:</p>
<p><b>terminate</b></p>
<p>This command cleanly shuts down <b>bbackupd</b>. This is better than killing or terminating it any other way.</p>
<p><b>reload</b></p>
<p>Causes the <b>bbackupd</b> daemon to re-read all its configuration files. Equivalent to <b>kill -HUP</b>.</p>
<p><b>sync</b></p>
<p>Initiates a backup. If no files need to be backed up, no connection will be made to the server.</p>
<p><b>force-sync</b></p>
<p>Initiates a backup, even if the <i>SyncAllowScript</i> says that no backup should run now.</p>
<p><b>wait-for-sync</b></p>
<p>Passively waits until the next backup starts of its own accord, and then terminates.</p>
<p><b>wait-for-end</b></p>
<p>Passively waits until the next backup starts of its own accord and finishes, and then terminates.</p>
<p><b>sync-and-wait</b></p>
<p>Initiates a backup, waits for it to finish, and then terminates.</p> <h2>FILES</h2>
<p><i>/etc/box/bbackupd.conf</i></p> <h2>SEE ALSO</h2>
<p><b>bbackupd.conf</b>(5), <b>bbackupd-config</b>(8), <b>bbackupctl</b>(8)</p> <h2>AUTHORS</h2>
<p>Ben Summers</p>
<p>Per Thomsen</p>
<p>James O'Gorman</p>
