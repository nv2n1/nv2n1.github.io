---
title: "autolog(8)"
name: "autolog"
section: "8"
letter: "a"
url: "/docs/linux/man/8-autolog/"
description: "autolog – Log out idle users"
---

<p>autolog – Log out idle users</p> <h2>SYNOPSIS</h2>
<pre><code>autolog [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The program reads the utmp file, entry by entry. The username for each 'user process' is compared to the entries in the configuration file (see <b>autolog.conf(5)</b> ). The first entry to match both the name, the group, and the tty line of the process will be used to conduct the automatic logout.</p>
 <h2>CALL</h2>
<dl> 
<dt><b>/etc/init.d/autolog start</b></dt> 
 
<dt>or</dt> 
 
<dt><b>autolog</b></dt> 
<dd>to run this program in daemon-mode</dd> 
<dt><b>autolog -o</b></dt> 
<dd>to run this program as &quot;ordinary&quot; program. Keep in mind: Also when running as ordinary program, it will stay in memory until all its jobs are done.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>(all processes) Print information on ALL utmp entries--not just user processes.</dd> 
<dt><b>-d</b></dt> 
<dd>(debug mode) This is helpful in setting up your configuration file. The program runs in foreground rather than forking and it prints out verbose messages about what it is doing.</dd> 
<dt><b>-n</b></dt> 
<dd>(nokill) Use this to prevent autolog from actually &quot;killing&quot; anyone. Use -d and -n together when setting up a new configuration file. ( This will not affect killing of lost processes. )</dd> 
<dt><b>-o</b></dt> 
<dd>(ordinary) Use this to run this program as ordinary program, not as daemon. Program will end, when its job is done. In this case, some data is kept in &quot;/var/lib/autolog/autolog.data&quot;. This is read, when the program is called again.</dd> 
<dt><b>-f config_file_name</b></dt> 
<dd>Use this to override the default: &quot;/etc/autolog.conf&quot;</dd> 
<dt><b>-l log_file_name</b></dt> 
<dd>Use this to override the default: &quot;/var/log/autolog.log&quot;. Note that if this file doesn't exist, no logging will happen. Create the file (with touch) to enable logging.</dd> 
<dt><b>-t idle_time</b></dt> 
<dd>Use this to override the internal default idle time (minutes)</dd> 
<dt><b>-g grace_period</b></dt> 
<dd>Use this to override the internal default grace period (seconds)</dd> 
<dt><b>-m yes/no</b></dt> 
<dd>Use this to override the internal mailing switch. If &quot;yes&quot; the program will send mail to the users right after killing them.</dd> 
<dt><b>-c yes/no</b></dt> 
<dd>Use this to override the internal &quot;pre-clear&quot; switch. If &quot;yes&quot; the program will clear the terminal screen before warning the user.</dd> 
<dt><b>-w yes/no</b></dt> 
<dd>Do timeouts based on total session time--not idle time. (hard)</dd> 
<dt><b>-l yes/no</b></dt> 
<dd>If set to &quot;yes&quot; activities will be written to the logfile if present.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Kyle Bateman &lt;kyle@actarg.com&gt; (autolog 0.35),</p>
<dl> 
<dt>James Dingwall &lt;james.dingwall@ncrvoyix.com&gt;</dt> 
 
<dt> <br/> (autolog 0.42.2)</dt> 

</dl>
<p>This manual page was modified for <b>Debian</b> by Paul Telford &lt;pxt@debian.org&gt;</p>
