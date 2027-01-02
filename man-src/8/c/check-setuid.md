---
title: "check-setuid(8)"
name: "check-setuid"
section: "8"
letter: "c"
url: "/docs/linux/man/8-check-setuid/"
description: "check-setuid – check for changes to setuid programs"
---

<p>check-setuid – check for changes to setuid programs</p> <h2>SYNOPSIS</h2>
<pre><code>check-setuid</code></pre><h2>DESCRIPTION</h2>
<p>The <b>check-setuid</b> is a plugin run by the <b>checksecurity</b> command. It scans the mounted files systems (subject to the filter defined in /etc/checksecurity.conf) and compares the list of setuid programs to the list created on the previous run. Any changes are printed to standard output. Also, it generates a list of <i>nfs</i> and <i>afs</i> filesystems that are mounted insecurely (i.e. they are missing the <i>nodev</i> and either the <i>noexec</i> or <i>nosuid</i> flags).</p>
<p><b>checksecurity</b> is run by <b>cron</b> on a daily basis, and the output stored in /var/log/setuid/setuid.changes.</p> <h2>CONFIGURATION</h2>
<p>The <b>checksecurity.conf</b> file defines several configuration variables: <b>CHECKSECURITY_FILTER</b>, <b>CHECKSECURITY_NOFINDERRORS</b>, <b>CHECKSECURITY_NONFSAFS</b>, <b>CHECKSECURITY_EMAIL</b>, <b>CHECKSECURITY_DEVICEFILTER</b>, <b>CHECKSECURITY_PATHFILTER</b>, and <b>LOGDIR</b>. Each is described below.</p>
<p>The <b>CHECKSECURITY_FILTER</b> environment variable which is the argument of 'grep -vE' applied to the output of the <b>mount</b> command. In other words, the value of <b>CHECKSECURITY_FILTER</b> is a regular expression that removes matching lines from those file systems that will be scanned. The default value removes all file systems of type <i>proc, bind, msdos, iso9660, ncpfs, nfs, afs,</i> <i>smbfs, auto, ntfs, coda</i> file systems, anything mounted on /dev/fd*, anything mounted on /mnt or /amd, and anything mounted with option nosuid or noexec.</p>
<p>The <b>checksecurity.conf</b> file is sourced from <b>checksecurity,</b> so you could do some fairly tricky things to define <b>CHECKSECURITY_FILTER</b>.</p>
<p>The <b>CHECKSECURITY_NOFINDERRORS</b> environment variable, if set to the literal &quot;TRUE&quot;, disables find errors from checksecurity (actually, it re-routes them to <b>/dev/null</b> ).</p>
<p>The <b>CHECKSECURITY_NONFSAFS</b> environment variable, if set to the literal &quot;TRUE&quot;, disables the message about <i>nfs</i> and <i>afs</i> file systems that are mounted without the <i>nodev</i> and either the <i>noexec</i> or <i>nosuid</i> options.</p>
<p>If set, the <b>CHECKSECURITY_EMAIL</b> variable defines who is sent a copy of the setuid.changes file.</p>
<p>The <b>CHECKSECURITY_DEVICEFILTER</b> variable specifies a <b>find</b> clause for which matching block and character device files will not be monitored for changing owners and permissions. For example, if you don't want to check for permission changes on tty device files beneath /dev, you could set the following:</p>

<p>CHECKSECURITY_DEVICEFILTER='-path /dev/tty*'</p>
<p>Note that any added or modified suid programs under that path would still be detected. If you want to specify multiple expressions, separate them with '-o', but there is no need to surround the whole clause with parentheses. To disable this filter, specify it as '-false' (which is the default).</p>
<p>Note that if the system gets restarted often checksecurity will report a lot of changes in the /dev/ subdirectory due to timestamp changes. In this case you might want to change it to:</p>

<p>CHECKSECURITY_DEVICEFILTER='-path /dev/'</p>
<p>The <b>CHECKSECURITY_PATHFILTER</b> variable specifies a <b>find</b> clause which will be pruned from the search path. <b>This means that the entire subtree will be completely skipped.</b> Thus, specifying</p>

<p>CHECKSECURITY_PATHFILTER='-path /var/ftp'</p>
<p>then the entire /var/ftp tree will be skipped. To disable this filter, specify it as '-false' (which is the default).</p>
<p><b>LOGDIR</b> sets the name of the directory which stores the files which track the permission and ownership changes. By default, they are in <b>/var/log/setuid</b>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/checksecurity.conf</i></dt> 
<dd>checksecurity configuration file</dd> 
<dt><i>/var/log/setuid/setuid.today</i></dt> 
<dd>setuid files from the most recent run</dd> 
<dt><i>/var/log/setuid/setuid.yesterday</i></dt> 
<dd>setuid files from the previous run</dd>
</dl>
