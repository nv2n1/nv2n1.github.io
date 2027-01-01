---
title: "Net::Server::Log::Log::Log4perl(3)"
name: "net-server-log-log-log4perl"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-server-log-log-log4perl/"
description: "Net::Server::Log::Log::Log4perl – log via Log4perl"
---

<p>Net::Server::Log::Log::Log4perl – log via Log4perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use base qw(Net::Server::PreFork);
    __PACKAGE__-&gt;run(
        log_file =&gt; 'Log::Log4perl',
        log4perl_conf =&gt; '/path/to/my/log4perl.conf',
        log4perl_logger =&gt; 'myapp',
    );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides Log::Log4perl style logging to the Net::Server system.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>log_file</dt> 
<dd>To begin using Log::Log4perl logging, simply set the Net::Server log_file configuration parameter to &quot;Log::Log4perl&quot;. <p>If the magic name &quot;Log::Log4perl&quot; is used, all logging will be directed to the Log4perl system. If used, the &quot;log4perl_conf&quot;, &quot;log4perl_poll&quot;, &quot;log4perl_logger&quot; may also be defined.</p> </dd> 
<dt>log4perl_conf</dt> 
<dd>Only available if &quot;log_file&quot; is equal to &quot;Log::Log4perl&quot;. This is the filename of the log4perl configuration file - see Log::Log4perl. If this is not set, will die on startup. If the file is not readable, will die.</dd> 
<dt>log4perl_poll</dt> 
<dd>If set to a value, will initialize with Log::Log4perl::init_and_watch with this polling value. This can also be the string &quot;HUP&quot; to re-read the log4perl_conf when a HUP signal is received. If set to 0, no polling is done. See Log::Log4perl for more details.</dd> 
<dt>log4perl_logger</dt> 
<dd>This is the facility name. Defaults to &quot;Net::Server&quot;.</dd>
</dl> <h2>DEFAULT ARGUMENTS FOR Net::Server</h2>
<p>The following arguments are available in the default &quot;Net::Server&quot; or &quot;Net::Server::Single&quot; modules. (Other personalities may use additional parameters and may optionally not use parameters from the base class.)</p>

<pre>    Key               Value                    Default
    ## log4perl parameters (if log_file eq Log::Log4perl)
    log4perl_conf     &quot;filename&quot;               will die if not set
    log4perl_poll     number or HUP            0 (no polling)
    log4perl_logger   &quot;name&quot;                   &quot;Net::Server&quot;
</pre> <h2>METHODS</h2>
<dl> 
<dt>&quot;initialize&quot;</dt> 
<dd>This method is called during the initilize_logging method of Net::Server. It returns a single code ref that will be stored under the log_function property of the Net::Server object. That code ref takes log_level and message as arguments and calls the initialized log4perl system.</dd>
</dl> <h2>LICENCE</h2>
<p>Distributed under the same terms as Net::Server</p>
