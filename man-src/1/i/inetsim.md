---
title: "inetsim(1)"
name: "inetsim"
section: "1"
letter: "i"
url: "/docs/linux/man/1-inetsim/"
description: "inetsim – INetSim is a suite for simulating common internet services"
---

<p>inetsim – INetSim is a suite for simulating common internet services</p> <h2>SYNOPSIS</h2>
<pre><code>inetsim [--config &lt;configuration file&gt;] [--version] [--data-dir &lt;data directory&gt;] [--log-dir &lt;log directory&gt;] [--report-dir &lt;report directory&gt;] [--bind-address &lt;ip address&gt;] [--max-childs &lt;maximum child processes&gt;] [--user &lt;user name&gt;] [--faketime-init-delta &lt;initial time delta&gt;] [--faketime-auto-delay &lt;delay time&gt;] [--faketime-auto-incr &lt;stepwidth&gt;] [--session &lt;session name&gt;] [--pidfile &lt;pid file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>INetSim</b> simulates common internet services like <i>DNS</i>, <i>HTTP</i>, <i>SMTP</i> or <i>POP3</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--config</b> &lt;<i>configuration file</i>&gt;</dt> 
<dd>The configuration file to use, default is /etc/inetsim/inetsim.conf.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information.</dd> 
<dt><b>--data-dir</b> &lt;<i>data directory</i>&gt;</dt> 
<dd>The data directory to use, default is /var/lib/inetsim/.</dd> 
<dt><b>--log-dir</b> &lt;<i>log directory</i>&gt;</dt> 
<dd>The log directory to use, default is /var/log/inetsim/.</dd> 
<dt><b>--report-dir</b> &lt;<i>report directory</i>&gt;</dt> 
<dd>The report directory to use, default is /var/log/inetsim/report/.</dd> 
<dt><b>--bind-address</b> &lt;<i>IP address</i>&gt;</dt> 
<dd>The IP address to bind services to.</dd> 
<dt><b>--max-childs</b> &lt;<i>maximum child processes</i>&gt;</dt> 
<dd>The maximum number of child processes (number of parallel connections) for each service. Default is 10.</dd> 
<dt><b>--user</b> &lt;<i>username</i>&gt;</dt> 
<dd>User to run services. Default is 'inetsim'.</dd> 
<dt><b>--faketime-init-delta</b> &lt;<i>initial time delta</i>&gt;</dt> 
<dd>Initial number of seconds (positive or negative) relative to current date/time for fake time used by all services. This overrides the option 'faketime-init-delta' in the configuration file. Default is 0 (use current date/time).</dd> 
<dt><b>--faketime-auto-delay</b> &lt;<i>delay time</i>&gt;</dt> 
<dd>Number of seconds to wait before incrementing or decrementing fake time by amount of seconds specified with <b>faketime-auto-incr</b>. Setting to '0' disables this option. This overrides the option 'faketime-auto-delay' in the configuration file. Default is 0 (disabled).</dd> 
<dt><b>--faketime-auto-incr</b> &lt;<i>stepwidth</i>&gt;</dt> 
<dd>Number of seconds by which fake time is incremented or decremented at regular intervals specified by <b>faketime_auto_delay</b>. This option only takes effect if <b>faketime-auto-delay</b> is enabled (not set to '0'). This overrides the option 'faketime-auto-incr' in the configuration file. Default is 3600.</dd> 
<dt><b>--session</b> &lt;<i>session name</i>&gt;</dt> 
<dd>Session name to use, default is the PID of the parent process.</dd> 
<dt><b>--pidfile</b> &lt;<i>pid file</i>&gt;</dt> 
<dd>The pid file to use, default is /run/inetsim.pid.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start the simulation with session name 'simtest5'</p>

<pre>        # inetsim --session simtest5
</pre>
<p>Start the simulation with a one-day-jump to the future after 60 seconds</p>

<pre>        # inetsim --faketime-auto-delay 60 --faketime-auto-incr 86400
</pre>
<p>dito, but with jump to the past</p>

<pre>        # inetsim --faketime-auto-delay 60 --faketime-auto-incr -86400
</pre> <h2>REQUIRES</h2>
<p>Perl 5, Net::Server, Net::DNS, IO::Socket, IPC::Shareable, Digest::SHA, nfqueue (optional)</p> <h2>AUTHOR</h2>
<p>Matthias Eckert &lt;me@inetsim.org&gt;, Thomas Hungenberg &lt;th@inetsim.org&gt;</p>
