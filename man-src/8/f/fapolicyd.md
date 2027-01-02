---
title: "fapolicyd(8)"
name: "fapolicyd"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fapolicyd/"
description: "fapolicyd – File Access Policy Daemon"
---

<p>fapolicyd – File Access Policy Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>fapolicyd [--debug|--debug-deny|--foreground] [--permissive] [--no-details] [--mounts=PATH] [--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>fapolicyd</b> is a userspace daemon that determines access rights to files based on a trust database and file or process attributes. It can be used to either blacklist or whitelist file access and execution.</p>
<p>Configuring <b>fapolicyd</b> is done with the files in the <i>/etc/fapolicyd/</i> directory. There are three files: <b>compiled.rules</b> , <b>fapolicyd.conf</b> , and <b>fapolicyd.trust.</b> The first one contains the access policy, the second determines the daemon's configuration, and the last allows admin defined trusted files.</p>
<p>The default rules will generate audit events whenever there is a denial. NOTE: you must have at least 1 audit rule loaded for the audit system to create the full FANOTIFY event. It doesn't matter which rule is loaded. To see if you have any denials, you can run the following command:</p>
 <dl> 
<dt><b>ausearch --start today -m fanotify -i</b></dt> 

</dl> <p>or instead of -i, you can add --format text to get an easier to read audit event.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--debug</b></dt> 
<dd>Run the daemon in the foreground and write event information to stderr so policy decisions can be observed.</dd> 
<dt><b>--debug-deny</b></dt> 
<dd>Run the daemon in the foreground and write only deny decisions to stderr.</dd> 
<dt><b>--foreground</b></dt> 
<dd>Run the daemon in the foreground without enabling debug output. This is intended for service managers using readiness or watchdog supervision.</dd> 
<dt><b>--permissive</b></dt> 
<dd>Allow file access even when policy would deny it. This is useful when validating rules before enforcing them.</dd> 
<dt><b>--mounts=PATH</b></dt> 
<dd>In debug mode only, read mount information from the regular file at <i>PATH</i> instead of <i>/proc/mounts.</i> The file must use the same format as <i>/proc/mounts</i>. This is useful when reproducing mount-related issues with a captured or filtered mount list.</dd> 
<dt><b>--no-details</b></dt> 
<dd>Suppress process and file names in the shutdown usage report while keeping the aggregate statistics.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information and exit.</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGTERM</b></dt> 
<dd>causes fapolicyd to discontinue processing events, write it's performance report, and exit.  </dd> 
<dt><b>SIGHUP</b></dt> 
<dd>causes fapolicyd to reload the trust database.  </dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>causes fapolicyd to dump the requested report to <i>/run/fapolicyd/fapolicyd.state</i> or <i>/run/fapolicyd/fapolicyd.metrics</i>. See <b>fapolicyd.state</b>(5) and <b>fapolicyd.metrics</b>(5). When <b>reset_strategy=manual</b> is configured, a SIGUSR1 report that carries reset intent (only possible programmatically) also resets runtime metric counters after the report is written. Plain SIGUSR1 reports do not reset counters. SIGUSR1 can also carry timing start and stop intents. Those intents are honored only for privileged senders when <b>timing_collection=manual</b> is active; stopped timing runs are written to <i>/run/fapolicyd/fapolicyd.timing</i>.  </dd>
</dl> <h2>NOTES</h2>
<p>Whatever you do, DO NOT TRY TO ATTACH WITH PTRACE. Ptrace attachment sends a SIGSTOP which cannot be blocked. Since your whole system depends on fapolicyd approving access to glibc and various critical libraries, that will not happen until SIGCONT is sent. The system can deadlock if the continue signal is not sent.</p>
<p>To get audit events, you must have auditing enabled and at least one systemcall rule loaded. Otherwise you will not get any events.</p>
<p>If the rpmdb is set as a trust source, you should minimize the number of 32 bit packages on the system. In such cases, there may be a 32 bit and 64 file with the same pathname. Obviously only one can exist on the disk. So, this will always cause database miscompares and cause a delay in the daemon being operational.</p>
<p>The <b>compiled.rules</b> file is the resulting merge of component rules in /etc/fapolicyd/rules.d/ See the <b>fagenrules</b> man page for more information.</p>
<p>When built with systemd watchdog support, the packaged service uses <b>Type=notify</b> and starts fapolicyd with <b>--foreground</b>. See <i>systemd-watchdog.md</i> in the documentation directory for watchdog timeout and drop-in examples.</p>
<p>If you are running in the debug mode and wish to compare rule numbers reported in the output with which rule is actually triggering, you can see the rules with the corresponding number by running the following command:</p>

<pre><b>fapolicyd-cli --list</b></pre>
 <h2>FILES</h2>
<p><b>/etc/fapolicyd/fapolicyd.conf</b> - daemon configuration</p>
<p><b>/etc/fapolicyd/compiled.rules</b> - access control rules</p>
<p><b>/etc/fapolicyd/fapolicyd.trust</b> - admin defined trusted files</p>
<p><b>/var/log/fapolicyd-access.log</b> - information about what was being accessed.</p>
<p><b>/run/fapolicyd/fapolicyd.state</b> - daemon state report. See <b>fapolicyd.state</b>(5).</p>
<p><b>/run/fapolicyd/fapolicyd.metrics</b> - runtime metrics report. See <b>fapolicyd.metrics</b>(5).</p>
<p><b>/run/fapolicyd/fapolicyd.timing</b> - manual decision timing report. See <b>fapolicyd.timing</b>(5).</p>
 <h2>SEE ALSO</h2>
<p><b>fapolicyd-cli</b>(8), <b>fapolicyd.rules</b>(5), <b>fapolicyd.state</b>(5), <b>fapolicyd.metrics</b>(5), <b>fapolicyd.timing</b>(5), <b>fapolicyd.trust</b>(5), <b>fapolicyd-filter.conf</b>(5), <b>fagenrules</b>(8), and <b>fapolicyd.conf</b>(5)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
