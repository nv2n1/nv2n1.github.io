---
title: "and.priorities(5)"
name: "and-priorities"
section: "5"
letter: "a"
url: "/docs/linux/man/5-and-priorities/"
description: "/etc/and.priorities – priority database for the auto nice daemon."
---

<p>/etc/and.priorities – priority database for the auto nice daemon.</p>

 <h2>VERSION</h2>
<p>This manual page documents and.priorities for <b>and</b> version 1.2.2.</p>

 <h2>DESCRIPTION</h2>
<p>This is the priority database file for <b>and.</b> It stores (user, group, command, parent, nicelevels) tuples (hereafter called entries) to determine the new nice level (or the kill signal, for that matter) when a job reaches one of the time limits defined in <i>/etc/and.conf.</i> (See lv1time, lv2time, and lv3time on the and.conf manual page for details.) See the <b>affinity</b> setting in <i>/etc/and.conf</i> for how ambiguities between the fields (user, group, command, parent) are dealt with when searching the database to determine the new nice level for a job. Note that if more than one entry matches with the same accuracy (e.g. with a parent= entry and an ancestor= entry), the <b>last entry wins!</b></p>
<p>Comments start with a # in the <b>first column.</b> Empty lines are ignored. Unlike with other configuration files, lines <b>cannot be concatenated</b> with a backslash. Furthermore, this file is <b>case sensitive.</b></p>
<p><b>and</b> allows for host-specific sections in the configuration file. These work as lines of the form <i>on somehost</i> and work as follows: the parser determines if the host name (as returned by gethostname) matches the extended regular expression that follows the <i>on</i> keyword. If it does, it just keeps processing the file as if nothing had happened. If it does not match, however, everything up to the next <i>on</i> keyword is skipped. So if you want to end a host-specific section, you must write <i>on .*</i> (which matches all hosts) to switch back to normal.</p>
<p>Don't forget to <b>kill -HUP</b> the auto nice daemon to enable the changes.</p>

 <h2>SETTINGS</h2>
<p>A valid entry consists of a line of six columns, separated by one or more spaces. These columns are: (in that order)</p>

<dl> 
<dt><b>user</b></dt> 
<dd>The user ID the command is running under. May be a user name (which will be looked up in the password file and, if enabled, via NIS), or a numeric user ID, or an asterisk for any user.  </dd> 
<dt><b>group</b></dt> 
<dd>The group ID the command is running under. May be a group name (which will be looked up in the group file and again, if enabled, via NIS), or a numeric group ID, or an asterisk for any group.  </dd> 
<dt><b>command</b></dt> 
<dd>The name of the command, without path. May be a command, a regular expression to match multiple commands, or an asterisk for any command. Note that &quot;foobar&quot; will <b>not</b> match &quot;/usr/bin/foobar&quot; - you probably mean &quot;.*foobar&quot; or even &quot;.*foobar.*&quot;.  </dd> 
<dt><b>parent</b></dt> 
<dd>There are two modes of operation for the parent field, determined by a keyword: <b>parent=foobar</b> will match if a process' direct parent process matches the command or regular expression after the equal sign, whereas <b>ancestor=foobar</b> will match if <i>any</i> ancestor process matches. After the keyword and the equal sign goes the name of the parent process, without path. May be a command, a regular expression to match multiple commands, or an asterisk for any command. (You can just use the asterisk if you want to ignore parents for this entry.) Note that again &quot;foobar&quot; will <b>not</b> match &quot;/usr/bin/foobar&quot;, as with command.  </dd> 
<dt><b>nicelevel 1</b></dt> 
<dd>The nice level after lv1time CPU time was used by the command. Positive numbers and 0 are interpreted as nice levels; negative numbers are interpreted as signals to be sent to the command. A &quot;nice level&quot; of 19 will almost stop the job, -9 will actually kill it. (Like in kill -9.) lv1time can be set in <i>/etc/and.conf</i>  </dd> 
<dt><b>nicelevel 2</b></dt> 
<dd>Same but after lv2time.  </dd> 
<dt><b>nicelevel 3</b></dt> 
<dd>Same but after lv3time.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are some entries from the real world (i.e. from &quot;my&quot; cluster at the Institute). As lv[123]time, 5 min., 20 min., and 1 hour is assumed. (Which is the default. See <i>/etc/and.conf</i> for details.) You might also check the default priority database that comes with <b>and.</b></p>

<p># A finer default nice level <br/> * * * * 4 8 12</p>
<p># User dau is an idiot, so treat him like accordingly <br/> dau * * * 19 19 19</p>
<p># Netscape sometimes goes berserk, we must stop it <br/> * * netscape * 4 -9 -9</p>
<p># Most hosts are free for everyone but some are <br/> # especially for the FOO group <br/> * * * * 4 8 12 <br/> on (bar|baz) <br/> * * * * 8 12 16 <br/> # ... or, more radical: * * * * -9 -9 -9 <br/> * foo * * 4 8 12 <br/> on .*</p>
<p># KDE screen savers... <br/> * * .*kss * 16 16 16</p>
<p># Grid jobs (assuming they are started by a master <br/> # process) <br/> * * * ancestor=grid_master 10 10 10 <br/> # Now some clever yet deceitful user might start all <br/> # his jobs using a shell script named grid_master. <br/> # He shall regret... whereas the original grid_master <br/> # (owned by grid) is left alone. <br/> * * grid_master * -9 -9 -9 <br/> grid * grid_master * 0 0 0</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/etc/and.priorities</b></dt> 
<dd>The priority database (in plain text). Contains the (user, group, command, nicelevels) tuples. This is what this manual page is about.   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-and/">and</a></b>(8), <b>and.conf</b>(5), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b>renice</b>(8)</p>

 <h2>INTERNET</h2>
<p><b>http://and.sourceforge.net/</b></p>

 <h2>AUTHOR</h2>
<p>The auto nice daemon and this manual page were written by Patrick Schemitz &lt;schemitz@users.sourceforge.net&gt;</p>
