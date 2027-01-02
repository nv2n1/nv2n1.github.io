---
title: "ssh-ping(1)"
name: "ssh-ping"
section: "1"
letter: "s"
url: "/docs/linux/man/1-ssh-ping/"
description: "ssh-ping – check if host is reachable using ssh_config"
---

<p>ssh-ping – check if host is reachable using ssh_config</p> <h2>SYNOPSIS</h2>
<pre><code>ssh-ping [OPTIONS] [user@]hostname</code></pre><h2>DESCRIPTION</h2>
<p>check if host is reachable using ssh_config</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>Use IPv4 only</dd> 
<dt><b>-6</b></dt> 
<dd>Use IPv6 only</dd> 
<dt><b>-c</b> count</dt> 
<dd>Stop after sending &lt;count&gt; request packets</dd> 
<dt><b>-C</b></dt> 
<dd>Connect as soon as the host responds <br/> and try reconnecting after a SSH session ends (e.g. rebooting). <br/> Useful also for IDRAC, IPMI, ILO devices, Switches, etc... <br/> which don't have a full shell environment. <br/> CTRL+C stops reconnect attempts.</dd> 
<dt><b>-E</b></dt> 
<dd>Exit immediately after first successful ping <br/> (can be used to trigger a follow up task like rsync)</dd> 
<dt><b>-F</b> configfile</dt> 
<dd>Specifies an alternative per-user configuration file. <br/> If a configuration file is given on the command line, <br/> the system-wide configuration file ( <i>/etc/ssh/ssh_config</i> ) will be ignored. <br/> The default for the per-user configuration file is ~/.ssh/config.</dd> 
<dt><b>-h</b></dt> 
<dd>Show this message</dd> 
<dt><b>-i</b> interval</dt> 
<dd>Wait &lt;interval&gt; seconds between sending each request. <br/> The default is 1 second.</dd> 
<dt><b>-l</b> user</dt> 
<dd>Try login with &lt;user&gt; as username. The default is the current value of $USER.</dd> 
<dt><b>-D</b></dt> 
<dd>Print timestamp (unix time + microseconds as in gettimeofday) before each line</dd> 
<dt><b>-H</b></dt> 
<dd>Print timestamp (human readable) before each line</dd> 
<dt><b>-W</b> timeout</dt> 
<dd>Time to wait for a response, in seconds</dd> 
<dt><b>-p</b> port</dt> 
<dd>Port to connect to on the remote host. <br/> This can be specified on a per-host basis in the configuration file.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet output. <br/> Nothing is displayed except the summary lines at startup time and when finished</dd> 
<dt><b>-n</b></dt> 
<dd>No colors. <br/> (e.g. for black on white terminals)</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output</dd> 
<dt><b>--version</b></dt> 
<dd>show version information</dd>
</dl> <h2>TAB_COMPLETIONS</h2>
<p>Ubuntu (and maybe other distros) already ship <br/> shell completions for ssh which can be used:</p>
<dl> 
<dt><b>Bash</b></dt> 
<dd>complete <b>-F</b> _known_hosts ssh-ping</dd> 
<dt><b>Zsh</b></dt> 
<dd>compdef _ssh_hosts ssh-ping</dd> 
<dt><b>Fish</b></dt> 
<dd>complete <b>-c</b> ssh-ping <b>-a</b> &quot;(__fish_print_hostnames)&quot;</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SSH_PING_NO_COLORS</dt> 
<dd>if set, no colors are shown (like <b>-n</b>)</dd>
</dl> <h2>EXIT_CODES</h2>
<dl> 
<dt>0</dt> 
<dd>No requests lost</dd> 
<dt>1</dt> 
<dd>More than 1 request lost</dd> 
<dt>2</dt> 
<dd>All requests lost</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>ssh-ping <b>-E</b> hostname &amp;&amp; echo &quot;First successful ping. Starting rsync...&quot;</dt> 
 
<dt>ssh-ping <b>-q</b> <b>-c</b> 1 hostname &gt;/dev/null &amp;&amp; echo &quot;Host is up!&quot;</dt> 
 
<dt>ssh-ping <b>-q</b> <b>-c</b> 1 hostname &gt;/dev/null || echo &quot;Host is down!&quot;</dt> 
 
<dt>SSH_PING_NO_COLORS=true ssh-ping <b>-c</b> 1 hostname</dt> 

</dl>
