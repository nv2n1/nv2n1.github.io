---
title: "crashmail(1)"
name: "crashmail"
section: "1"
letter: "c"
url: "/docs/linux/man/1-crashmail/"
description: "crashmail – A Fidonet *.JAM and MSG tosser"
---

<p>crashmail – A Fidonet *.JAM and MSG tosser</p> <h2>SYNOPSIS</h2>
<pre><code>crashmail [SETTINGS filename] [SCAN] [TOSS] [TOSSFILE filename] [TOSSDIR directory] [SCANAREA area] [SCANLIST filename] [SENDLIST address] [SENDQUERY address] [SENDUNLINKED address] [SENDHELP address] [SENDINFO address] [REMOVE address] [RESCAN area RESCANNODE node [RESCANMAX max]] [VERSION] [LOCK] [UNLOCK] [NOSECURITY]</code></pre><h2>DESCRIPTION</h2>
<p>Welcome to CrashMail II! CrashMail II is basically a more portable version of CrashMail, my tosser for Amiga computers. Users of the old Amiga version will probably find some things familiar while some features are gone such as the ARexx port (for obvious reasons!) and the GUI configuration editor. The only feature that CrashMail II has and the old CrashMail hasn't is support for JAM messagebases.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>SCAN</i></dt> 
<dd>Scan all areas for messages to export.</dd> 
<dt><i>TOSS</i></dt> 
<dd>Toss all .pkt files and bundles in inbound directory.</dd> 
<dt><i>TOSSFILE filename</i></dt> 
<dd>Toss the specified file.</dd> 
<dt><i>TOSSDIR directory</i></dt> 
<dd>Toss all files in the specified directory.</dd> 
<dt><i>SCANAREA area</i></dt> 
<dd>Scan the specified area.</dd> 
<dt><i>SCANLIST filename</i></dt> 
<dd>Scan all areas listed in the specified file.</dd> 
<dt><i>RESCAN area</i></dt> 
 
<dt><i>RESCANNODE node</i></dt> 
 
<dt><i>RESCANMAX max</i></dt> 
<dd>Rescans the specified area for the specified node. If RESCANMAX is specified, it sets the maximum number of messages to rescan.</dd> 
<dt><i>SENDQUERY address</i></dt> 
<dd>Send a list of linked areas to the REMOTESYSOP of the specified node.</dd> 
<dt><i>SENDLIST address</i></dt> 
<dd>Send a list of available areas to the REMOTESYSTEOP of specified node.</dd> 
<dt><i>SENDUNLINKED address</i></dt> 
<dd>Send a list of unlinked areas to the REMOTESYSOP of the specified node.</dd> 
<dt><i>SENDHELP address</i></dt> 
<dd>Send Areafix help file to the REMOTESYSOP on the specified node.</dd> 
<dt><i>SENDINFO address</i></dt> 
<dd>Send Areafix information (password, group access) to the REMOTESYSOP on the specified node.</dd> 
<dt><i>SETTINGS filename</i></dt> 
<dd>Use this configuration file instead of the default.You can use the environment variable CMCONFIGFILE to set the default configuration file.</dd> 
<dt><i>VERSION</i></dt> 
<dd>Show version information about CrashMail.</dd> 
<dt><i>LOCK</i></dt> 
<dd>Locks CrashMail's configuration file and then exits. CrashMail has a simple locking mechanism to ensure that two instances of CrashMail never use the same configuration file at the same time. You can use this if you want to temporarily want to stop CrashMail from running, e.g. when updating the nodelist.</dd> 
<dt><i>UNLOCK</i></dt> 
<dd>Removes the lock on CrashMail's configuration file. Only use this when the configuration file previously has been locked with LOCK, otherwise terrible things might happen.</dd> 
<dt><i>NOSECURITY</i></dt> 
<dd>Process all packets without security checks. This is intended to be used mainly with TOSSDIR/TOSSFILE and with packets created by CrashWrite.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>crashexport</b>(1), <b>crashgetnode</b>(1), <b>crashlist</b>(1), <b>crashlistout</b>(1), <b>crashmaint</b>(1), <b>crashstats</b>(1) <b>crashwrite</b>(1),</p> <h2>FILES</h2>
<p><i>crashmail.prefs</i></p> <h2>BUGS</h2> <h3>Win32</h3>
<p>If you want to use an old reader that only can handle 8+3 filenames, you have to use %8 in the path of your <i>DEFAULT</i> area if you are using the auto-add feature. This creates an 8 digit serial number to use as the path for the area. Note that if CrashMail is run twice in a short period of time (a few seconds), it might create duplicate paths. Avoid %8 if it is at all possible.</p> <h3>Linux</h3>
<p>Don't use the ~ character in paths. Such paths are expanded to point to your home directory by the shell and not by the i/o functions in the system. They will not work in CrashMail.</p>
<p>In *.msg areas, make sure that all files are named *.msg and not *.MSG! If they are not named in lowercase, CrashMail will not export them.</p>
<p>As an extra bonus, the Linux version of CrashMail can use the syslog instead of using its own log file. Just use &quot;syslog&quot; as the name of your log file.</p>
<p>If the precompiled binaries in the CrashMail archive don't work on your system, you will have to compile your own. See <i>src/ReadMe.txt</i> for more information about this.</p> <h2>AUTHOR</h2>
<p>CrashMail is written by Johan Billing &lt;billing@df.lth.se&gt;</p>
<p>This manual page was written by Peter Karlsson &lt;peter@softwolves.pp.se&gt;</p>
