---

title: "ds-logpipe(1)"
name: "ds-logpipe"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ds-logpipe/"
description: "ds-logpipe.py – Create and read from a named pipe instead of a log file"
---

<p>ds-logpipe.py – Create and read from a named pipe instead of a log file</p> <h2>SYNOPSIS</h2>
<pre><code>ds-logpipe.py /full/path/to/namedpipe
[-m maxlinestobuffer] [-u userid] [-s serverpidfile] [-t servertimeout] [--plugin=/path/to/pluginfile.py] [pluginfile.arg=value]</code></pre><h2>DESCRIPTION</h2>
<p>The Named Pipe Log Script allows you to replace a log file with a named pipe attached to a script. The server can then send the log output to a script instead of to a log file. This allows you to do many different things such as:</p>
<p> <br/> * log only certain events e.g. failed binds, connections from certain ip addresses, etc. <br/> * log only lines that match a certain pattern <br/> * log only the last N lines - useful for enabling full error log debug levels in production environments <br/> * send an email or other notification when a certain event is detected</p>
<p>The script is written in python, and allows plugins. By default, the script will log the last N lines (default 1000). There are two plugins provided - one to log only failed bind attempts, and one that will log only lines that match given regular expressions.</p> <h2>OPTIONS</h2>
<p>A summary of options is included below.</p>
<dl> 
<dt><b>/full/path/to/namedpipe</b></dt> 
<dd>Required - full path and file name of the named pipe. If this does not exist, it will be created. If it exists and is a named pipe, the script will use it. If it exists and is not a pipe, the script will abort. The ownership will be the same as the user running the script (or see the -u option below).</dd> 
<dt><b>-m|--maxlines=N</b></dt> 
<dd>Number of lines to buffer - default is 1000</dd> 
<dt><b>-u|--userid=user</b></dt> 
<dd>The pipe and any other files created by the script will be chown()'d to this userid. This may be a string userid name or a numeric userid value.</dd> 
<dt><b>-s|--serverpidfile=/path/to/servername.pid</b></dt> 
<dd>If you want the script to exit when a particular directory server exists, specify the full path to the file containing the server pid. The default is usually something like /var/run/dirsrv/slapd-&lt;instancename&gt;.pid where &lt;instancename&gt; is usually the hostname</dd> 
<dt><b>-t|--servertimeout=N</b></dt> 
<dd>Since the serverpidfile may not exist yet when the script is run, the script will wait by default 60 seconds for the pid file to exist and the server to be started. Use this option to specify a different timeout. The -t option only applies when using -s or --serverpid - otherwise it does nothing.</dd> 
<dt><b>--serverpid=P</b></dt> 
<dd>IF the server you want to track is already running, you can specify it using this argument. If the specified pid is not valid, the script will abort.</dd> 
<dt><b>-p|--plugin=/full/path/to/pluginname.py</b></dt> 
<dd>Specify a plugin to use. The plugin must be a python file and must end in <i>.py</i>. It must specify a function called <i>plugin</i> and may specify functions called <i>pre</i> and <i>post</i>.</dd> 
<dt><b>pluginname.arg1=value ... pluginname.argN=value</b></dt> 
<dd>You can specify arguments to plugins on the command line. If there is a plugin specified as --plugin=/full/path/to/pluginname.py, the arguments for that plugin are specified as <i>pluginname.argname=value</i>. The script parses these arguments and passes them to the plugin <i>pre</i> function as a python dict. IF there is more than one argument named <i>pluginname.argname</i> the values are passed as a python list.</dd>
</dl> <h2>DIRECTORY SERVER NOTES</h2>
<p>The directory server will usually need to be configured to log to the named pipe instead of the usual log file. For example, use the following LDIF to tell the server to use the file <i>access.pipe</i> for the access log: <br/> dn: cn=config <br/> changetype: modify <br/> replace: nsslapd-accesslog-maxlogsperdir <br/> nsslapd-accesslog-maxlogsperdir: 1 <br/> - <br/> replace: nsslapd-accesslog-logexpirationtime <br/> nsslapd-accesslog-logexpirationtime: -1 <br/> - <br/> replace: nsslapd-accesslog-logrotationtime <br/> nsslapd-accesslog-logrotationtime: -1 <br/> - <br/> replace: nsslapd-accesslog <br/> nsslapd-accesslog: /var/log/dirsrv/slapd-localhost/access.pipe <br/> - <br/> replace: nsslapd-accesslog-logbuffering <br/> nsslapd-accesslog-logbuffering: off</p>
<p>NOTE: Before doing this, you should save your current configuration so you can restore it later. <br/> ldapsearch ... -s base -b &quot;cn=config&quot; nsslapd-accesslog-maxlogsperdir nsslapd-accesslog-logexpirationtime nsslapd-accesslog-logrotationtime nsslapd-accesslog &gt; savedaccesslog.ldif</p>
<p>The error log and audit log have similarly named configuration attributes e.g. nsslapd-errorlog, nsslapd-auditlog. Note that the audit log is disabled by default - use nsslapd-auditlog-logging-enabled: on to enable it.</p> <h2>AUTHOR</h2>
<p>ds-logpipe.py was written by the 389 Project.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/389ds/389-ds-base/issues/new</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Red Hat, Inc. <br/> This is free software. You may redistribute copies of it under the terms of the Directory Server license found in the LICENSE file of this software distribution. This license is essentially the GNU General Public License version 2 with an exception for plug-in distribution.</p>
