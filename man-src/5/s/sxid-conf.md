---
title: "sxid.conf(5)"
name: "sxid-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sxid-conf/"
description: "sxid.conf – configuration settings for sXid"
---

<p><code>sxid.conf</code> – configuration settings for sXid</p> <h2>DESCRIPTION</h2>
<p>This is the configuration file used by <code>sXid</code> to define it's parameters for execution. By default it is /etc/sxid.conf but can be anything using the <code>--config</code> command line option for <code>sXid</code>.</p>
<p>Options in this file are in the form of</p> <pre>OPTION = &quot;VALUE&quot;</pre> <p>Note that the <var>VALUE</var> must be contained in double quotes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><var>ALWAYS_NOTIFY</var></dt> 
<dd>If <code>sXid</code> does not find any changes it will not send an email unless you specify &quot;yes&quot; here.</dd> 
<dt><var>ALWAYS_ROTATE</var></dt> 
<dd>Usually <code>sXid</code> will only rotate the log files when there is a change from the last run. This is usually best, since all logs will record a change rather than just a run of the program. If you want to rotate the logs every time <code>sXid</code> is run, regardless of changes, specify &quot;yes&quot; here.</dd> 
<dt><var>EMAIL</var></dt> 
<dd>Where to send the email containing the output of changes every time <code>sXid</code> is run. Example: <pre>EMAIL = &quot;System Administrator &lt;sysadmin@example.com&gt;&quot;</pre> </dd> 
<dt><var>ENFORCE</var></dt> 
<dd>Normally <code>sXid</code> only flags items which are suid or sgid and are in a <var>FORBIDDEN</var> directory. With this option set to &quot;yes&quot; <code>sXid</code> will remove the s[ug]id bit(s) on any files or directories it finds in forbidden directories and report any changes in the email. Note that directories listed in <var>FORBIDDEN</var> are searched regardless of whether or not they are listed in <var>SEARCH</var>. However, <var>EXCLUDE</var> option still apply to directories that fall under them.</dd> 
<dt><var>EXCLUDE</var></dt> 
<dd>A space separated list of directories to exclude from the search. Note that if a <var>SEARCH</var> path falls under an <var>EXCLUDE</var> path that it will still be searched. This is useful for excluding whole directories and only specifying one. Example: <pre>SEARCH  = &quot;/usr /usr/src/linux&quot;
EXCLUDE = &quot;/usr/src&quot;</pre> </dd> 
<dt><var>EXTRA_LIST</var></dt> 
<dd>File that contains a list of (each on it's own line) of other files that <code>sXid</code> should monitor. This is useful for files that aren't +s, but relate to system integrity (tcpd, inetd, apache...). Example: <pre>EXTRA_LIST = &quot;/etc/sxid.list&quot;</pre> </dd> 
<dt><var>FORBIDDEN</var></dt> 
<dd>A space separated list of directories that are not supposed to contain any suid or sgid items. Items which are suid or sgid in these directories are flagged in the email separately from the other listings whether there are other changes or not. Example: <pre>FORBIDDEN = &quot;/tmp /home&quot;</pre> </dd> 
<dt><var>IGNORE_DIRS</var></dt> 
<dd>Ignore entries for directories in these paths. This means that only files will be recorded. You can effectively ignore all directory entries by setting this to &quot;/&quot;.</dd> 
<dt><var>KEEP_LOGS</var></dt> 
<dd>This is a numerical value for how many log files to keep when rotating.</dd> 
<dt><var>LISTALL</var></dt> 
<dd>Forces a list of all entries to be included in th output. Implies <var>ALWAYS_NOTIFY</var>.</dd> 
<dt><var>LOG_FILE</var></dt> 
<dd>The full path of where to store the log files. These will be rotated, each rotated log being suffixed with a digit. The directories must already exist. This is usually /var/log/sxid.log. Rotated logs would look like /var/log/sxid.log.n where “n” is the number in the rotation. The current log has no suffix.</dd> 
<dt><var>MAIL_PROG</var></dt> 
<dd>Mail program. This changes the default compiled in mailer for reports. You only need this if you have changed it's location and don't want to recompile <code>sXid.</code></dd> 
<dt><var>SEARCH</var></dt> 
<dd>A space separated list of directories to search. <code>sXid</code> will use these as a starting point for it's searches. Example: <pre>SEARCH = &quot;/usr /bin /lib&quot;</pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Ben Collins ⟨bcollins@debian.org⟩</p> <h2>REPORTING BUGS</h2>
<p>Timur Birsh ⟨taem@linukz.org⟩</p> <h2>SEE ALSO</h2>
<p>sxid(1)</p>
