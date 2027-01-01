---
title: "Net::Server::Log::Sys::Syslog(3)"
name: "net-server-log-sys-syslog"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-log-sys-syslog/"
description: "Net::Server::Log::Sys::Syslog – log via Syslog"
---

<p>Net::Server::Log::Sys::Syslog – log via Syslog</p> <h2>SYNOPSIS</h2>
<pre><code>    use base qw(Net::Server::PreFork);
    __PACKAGE__-&gt;run(
        log_file =&gt; 'Sys::Syslog',
        syslog_ident =&gt; 'myapp',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Sys::Syslog logging to the Net::Server system.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>log_file</dt> 
<dd>To begin using Sys::Syslog logging, simply set the Net::Server log_file configuration parameter to &quot;Sys::Syslog&quot;. <p>If the magic name &quot;Sys::Syslog&quot; is used, all logging will take place via the Sys::Syslog module. If syslog is used the parameters &quot;syslog_logsock&quot;, &quot;syslog_ident&quot;, and &quot;syslog_logopt&quot;,and &quot;syslog_facility&quot; may also be defined.</p> </dd> 
<dt>syslog_logsock</dt> 
<dd>Only available if &quot;log_file&quot; is equal to &quot;Sys::Syslog&quot;. May be either unix, inet, native, console, stream, udp, or tcp, or an arrayref of the types to try. Default is &quot;unix&quot; if the version of Sys::Syslog &lt; 0.15 - otherwise the default is to not call setlogsock. <p>See Sys::Syslog.</p> </dd> 
<dt>syslog_ident</dt> 
<dd>Only available if &quot;log_file&quot; is equal to &quot;Sys::Syslog&quot;. Id to prepend on syslog entries. Default is &quot;net_server&quot;. See Sys::Syslog.</dd> 
<dt>syslog_logopt</dt> 
<dd>Only available if &quot;log_file&quot; is equal to &quot;Sys::Syslog&quot;. May be either zero or more of &quot;pid&quot;,&quot;cons&quot;,&quot;ndelay&quot;,&quot;nowait&quot;. Default is &quot;pid&quot;. See Sys::Syslog.</dd> 
<dt>syslog_facility</dt> 
<dd>Only available if &quot;log_file&quot; is equal to &quot;Sys::Syslog&quot;. See Sys::Syslog and syslog. Default is &quot;daemon&quot;.</dd>
</dl> <h2>DEFAULT ARGUMENTS FOR Net::Server</h2>
<p>The following arguments are available in the default &quot;Net::Server&quot; or &quot;Net::Server::Single&quot; modules. (Other personalities may use additional parameters and may optionally not use parameters from the base class.)</p>

<pre>    Key               Value                    Default
    ## syslog parameters (if log_file eq Sys::Syslog)
    syslog_logsock    (native|unix|inet|udp
                       |tcp|stream|console)    unix (on Sys::Syslog &lt; 0.15)
    syslog_ident      &quot;identity&quot;               &quot;net_server&quot;
    syslog_logopt     (cons|ndelay|nowait|pid) pid
    syslog_facility   \w+                      daemon
</pre> <h2>METHODS</h2>
<dl> 
<dt>&quot;initialize&quot;</dt> 
<dd>This method is called during the initilize_logging method of Net::Server. It returns a single code ref that will be stored under the log_function property of the Net::Server object. That code ref takes log_level and message as arguments and calls the initialized log4perl system.</dd> 
<dt>&quot;handle_log_error&quot;</dt> 
<dd>This method is called if the log_function fails for some reason. It is passed the Net::Server object, the error that occurred while logging and an arrayref containing the log level and the message. In turn, this calls the legacy Net::Server::handle_syslog_error method.</dd>
</dl> <h2>LICENCE</h2>
<p>Distributed under the same terms as Net::Server</p>
