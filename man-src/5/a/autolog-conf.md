---
title: "autolog.conf(5)"
name: "autolog-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-autolog-conf/"
description: "autolog.conf – Configuration file for the autolog command"
---

<p>autolog.conf – Configuration file for the autolog command</p> <h2>DESCRIPTION</h2>
<p>The configuration file consists of multiple lines, each of which describes a class of processes subject (or not subject) to a certain auto logout procedure. A line consists of any number of switches. Value switches are of the form: &quot;name=value&quot;. Boolean switches are of the form: &quot;name&quot; or &quot;noname&quot;.</p>
<p>Using these switches, you can define a username, a group, and a tty line. These descriptions can contain wildcard characters (regular expressions). You can also define an idle time, a grace period and a few other options. When reading the configuration file, the program creates a record for each configuration line. A value is assigned to each variable in the record regardless of whether or not you specify one explicitly. Values for missing variables are provided by defaults which are compiled in and can be modified from the command line.</p>
<p>If no entries are found matching a given process, that process will be spared from an untimely demise. Therefore, it is a good idea to always have a &quot;cleanup&quot; line at the end of the configuration file to catch anything that might have been missed by the more explicit definitions. Since the default name, group, and line are all &quot;.+&quot;, a simple line like:</p>
<p> <br/> idle=30</p>
<p>will do. Actually, any one switch can be specified on the line and all the others will get the default values.</p>
<p>If no configuration file is found, the program will create a single entry which has all values set from the defaults. This entry will match any process on any port (name=.+ line=.+ group=.+). Therefore, the default action is to kill all processes.</p> <h2>ENTRIES</h2>
<dl> 
<dt><b>name=</b></dt> 
<dd>A regular expression specifying which username(s) to match.</dd> 
<dt><b>group=</b></dt> 
<dd>A regular expression specifying which group(s) to match.</dd> 
<dt><b>line=</b></dt> 
<dd>A regular expression specifying which tty line(s) to match. Omit the &quot;/dev/&quot; part of the special name.</dd> 
<dt><b>idle=</b></dt> 
<dd>An integer specifying the number of --minutes-- of idle (or connect) time to allow before beginning automatic logoff. An idle time of 0 exempts the process from automatic logoff.</dd> 
<dt><b>grace=</b></dt> 
<dd>An integer specifying the number of --seconds-- from the initial warning to killing the process.</dd> 
<dt><b>ban=</b></dt> 
<dd>An integer specifying the number of --minutes-- from killing the process to the moment, the user may login again. (after exceeding his session).  </dd> 
<dt><b>hard</b></dt> 
<dd>A boolean value indicating total connect time will be considered rather than idle time.</dd> 
<dt><b>mail</b></dt> 
<dd>A boolean value indicating that mail will be sent to the user explaining that he was killed.</dd> 
<dt><b>clear</b></dt> 
<dd>A boolean value indicating that the screen will be cleared before a warning message is sent.</dd> 
<dt><b>warn</b></dt> 
<dd>A boolean value indicating that a warning message will be sent at the beginning of the &quot;grace&quot; period.</dd> 
<dt><b>log</b></dt> 
<dd>A boolean value indicating that activities will be logged to the logfile (if it exists).  </dd>
</dl> <h2>FURTHER ENTRIES</h2>
<p>There is another group of entries, which allows one to set some general options. Each of them takes a whole line. Don't mix them with the other entries from before.</p>
<dl> 
<dt><b>nolostkill</b></dt> 
<dd>A boolean value indicating whether lost processes should be killed. If there is a process with uid between 500 and 60000 and the owner is not logged in, it is assumed as lost and will be killed.  </dd> 
<dt><b>ps=command</b></dt> 
<dd>on some strange or old systems the ps-command has different parameters. This makes it possible to set a completely different command. It is only important, that this command delivers one heading line and then lines with usernames and process-ids (pid). e.g.: ps=ps aux  </dd>
</dl> <h2>EXAMPLE</h2><p> name=root line=tty[1-7] idle=0 <br/> name=guest idle=5 grace=60 nomail hard warn <br/> group=lynx-.* idle=10 grace=60 clear <br/> idle=60 grace=30</p>
 <h2>AUTHOR</h2>
<p>Kyle Bateman &lt;kyle@actarg.com&gt; (autolog 0.35),</p>
<dl> 
<dt>James Dingwall &lt;james.dingwall@ncrvoyix.com&gt;</dt> 
 
<dt> <br/> (autolog 0.42.2)</dt> 

</dl>
<p>This manual page was modified for <b>Debian</b> by Paul Telford &lt;pxt@debian.org&gt;</p>
