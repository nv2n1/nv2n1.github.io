---
title: "gdnsd-plugin-extmon(8)"
name: "gdnsd-plugin-extmon"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gdnsd-plugin-extmon/"
description: "gdnsd-plugin-extmon – gdnsd plugin for monitoring via external commands"
---

<p>gdnsd-plugin-extmon – gdnsd plugin for monitoring via external commands</p> <h2>SYNOPSIS</h2>
<p>Example plugin config:</p><pre><code>  service_types =&gt; {
    wget_ssl_index =&gt; {
      plugin =&gt; "extmon",
      timeout =&gt; 15,
      interval =&gt; 30,
      cmd =&gt; ["/usr/bin/wget", "-T", "3", "-q", "-O", "/dev/null", "https://%%ITEM%%/index.html"]
    },
    svc_alwaysok =&gt; {
      plugin =&gt; "extmon",
      timeout =&gt; 1,
      direct =&gt; true,
      cmd =&gt; ["/bin/sh", "-c", "exit 0"]
    },
    svc_alwaysfail_via_timeout =&gt; {
      plugin =&gt; "extmon",
      timeout =&gt; 2,
      max_proc =&gt; 10,
      cmd =&gt; ["/bin/sh", "-c", "sleep 5"]
    }
  }
  # optional, if installed path confuses the daemon...
  plugins =&gt; {
    extmon =&gt; { helper_path =&gt; "/usr/libexec/gdnsd/gdnsd_extmon_helper" }
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>gdnsd-plugin-extmon</b> allows you to configure external commands to provide monitoring feedback to the dynamic address plugins.</p> <h2>CONFIGURATION - GLOBAL</h2>
<p>These are plugin-global settings which are configured within &quot;plugins =&gt; { extmon =&gt; { ... } }&quot;.</p>
<dl> 
<dt><b>helper_path</b></dt> 
<dd>String pathname, optional. <p>Normally, this plugin will successfully locate its helper binary <i>gdnsd_extmon_helper</i> in the installation libexec directory at <i>/usr/libexec/gdnsd/gdnsd_extmon_helper</i>. If for some reason it can't do so, e.g. due to a relocated installation, you can set an explicit full pathname to the helper here.</p> </dd> 
<dt><b>helper_failure_action</b></dt> 
<dd>String, either &quot;stasis&quot; or &quot;kill_daemon&quot;. Default is &quot;stasis&quot;. <p>This configures the behavior of the plugin if the helper process <i>gdnsd_extmon_helper</i> unexpectedly dies, which prevents the gathering of any further legitimate monitoring state updates.</p> <p>Regardless of this setting, there will be at least one syslog message indicating the failure.</p> <p>If set to &quot;stasis&quot;, all monitored states are left as-is with no further updates. The downside is that unless someone notices the syslog message, this failure mode is hard to notice.</p> <p>If set to &quot;kill_daemon&quot;, the whole gdnsd daemon will fail fatally.</p> </dd>
</dl> <h2>CONFIGURATION - PER-SERVICE-TYPE</h2>
<p>The universal, plugin-neutral service_type parameters all apply in their usual sense: &quot;up_thresh&quot;, &quot;ok_thresh&quot;, &quot;down_thresh&quot;, &quot;interval&quot;, &quot;plugin&quot;, and &quot;timeout&quot;. See <b>gdnsd.config</b>(5) for basic information on these. The following are specific to this &quot;extmon&quot; plugin:</p>
<dl> 
<dt><b>cmd</b></dt> 
<dd>Array of one or more strings, required. <p>This sets the command and arguments to execute for the monitoring check. The array is passed directly to execv() for execution (with re-use of the first element as the pathname to execute). If you need to use shell facilities, start the argument list with e.g. &quot;&quot;/bin/sh&quot;, &quot;-c&quot;, ...&quot;.</p> <p>All argument strings are searched for the magic string &quot;%%ITEM%%&quot; (which can appear multiple times per argument). Everywhere this magic string is found, the IP address or CNAME text of the resource being monitored will be substituted in its place.</p> <p>The command must exit with an exit value of zero for success or non-zero for failure.</p> </dd> 
<dt><b>direct</b></dt> 
<dd>Boolean, default false. <p>Normally extmon's results are processed by the same anti-flap state machine used for traditional monitors like the HTTP and TCP monitoring plugins. This means the results are subject to the various thresholds (&quot;ok_thresh&quot;, &quot;up_thresh&quot;, &quot;down_thresh&quot;) and it may take some time for a new persistent state to actually affect resolution.</p> <p>If &quot;direct&quot; is set to &quot;true&quot;, the results of extmon's monitoring are applied directly and immediately as the final state of the monitored resources after every monitoring check. If your command flaps back and forther between success and failure on every run, so will the internal state and so will the resulting changes in resolution. Useful if extmon is actually gathering state from an external complex monitoring environment that has already taken care of things like anti-flap measures.</p> </dd> 
<dt><b>max_proc</b></dt> 
<dd>Integer, default 0 (unlimited). <p>The maximum number of concurrent processes to spawn.</p> <p>This sets the limit on the number of concurrent commands that will be run. If the limit is exceeded, excess commands are rescheduled for 0.1 seconds later. After a few runs, the processes will be spread out enough to run without running into the limit.</p> </dd>
</dl> <h2>EXECUTION ENVIRONMENT</h2>
<p>The plugin launches a helper binary <i>gdnsd_extmon_helper</i> during daemon startup, and this helper does the actual runtime command executions. It manages the timeouts and intervals and feeds results back to the plugin over a pipe. This communication is one-way at runtime (no daemon -&gt; helper traffic) for security reasons (to help ensure that a compromised daemon can't easily leverage the helper to muck with the execution of the external commands). This separation also prevents a class of functional and security bugs related to mixing runtime pthreads with routine forking to exec the child processes.</p>
<p>The executed scripts will run with the same userid the daemon normally drops privileges to.</p>
<p>The stdout, stdin, and stderr descriptors will usually be set to <i>/dev/null</i>. stdout and stderr may be open to the current tty if the main daemon was started in foreground debugging mode via &quot;-f start&quot;.</p> <h2>SEE ALSO</h2>
<p><b>gdnsd.config</b>(5), <b>gdnsd</b>(8)</p>
<p>The gdnsd manual.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2012 Brandon L Black &lt;blblack@gmail.com&gt;</p>
<p>This file is part of gdnsd.</p>
<p>gdnsd is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>gdnsd is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with gdnsd. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
