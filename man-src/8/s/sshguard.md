---
title: "sshguard(8)"
name: "sshguard"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sshguard/"
description: "sshguard – block brute-force attacks by aggregating system logs"
---

<p>sshguard – block brute-force attacks by aggregating system logs</p> <h2>SYNOPSIS</h2>
<pre><code>sshguard [-hv] [-a threshold] [-b threshold:blacklist_file] [-i pidfile] [-p blocktime] [-s detection_time] [-w address | whitelist_file] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>sshguard</b> protects hosts from brute-force attacks against SSH and other services. It aggregates system logs and blocks repeat offenders using one of several firewall backends.</p>
<p><b>sshguard</b> can monitor log files and the standard output of running a shell command. Log messages are parsed line-by-line for recognized attack patterns. Attackers are blocked when enough attack patterns are detected in a configurable time interval. Attackers are blocked temporarily but can also be permanently blocked using the blacklist option.</p>
<p><b>sshguard</b> must be configured before its first run. See <b>sshguard-setup(7)</b>.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>-a</b> <i>threshold</i> (default 30)</b></dt> 
<dd>Each detected attack increases an attacker's attack score, usually by 10. Block attackers when their attack score exceeds <i>threshold</i>.</dd> 
<dt><b><b>-b</b> <i>threshold</i>:<i>blacklist_file</i></b></dt> 
<dd>Blacklist an attacker when its attack score exceeds <i>threshold</i>. Blacklisted addresses are written to <i>blacklist-file</i> and never unblocked, even after restarting <b>sshguard</b>.</dd> 
<dt><b><b>-i</b> <i>pidfile</i></b></dt> 
<dd>Write the PID of <b>sshguard</b> to <i>pidfile</i>. <i>pidfile</i> is removed when <b>sshguard</b> exits.</dd> 
<dt><b><b>-p</b> <i>blocktime</i> (default 120)</b></dt> 
<dd>Block first-time attackers for <i>blocktime</i> seconds. Subsequent blocks increase in duration by a factor of 2. Since <b>sshguard</b> unblocks attackers at random intervals, actual block times may be somewhat longer.</dd> 
<dt><b><b>-s</b> <i>detection_time</i> (default 1800)</b></dt> 
<dd>Reset an attacker's attack score after <i>detection_time</i> seconds since the last attack. This means that attackers who attack every <i>detection_time</i> seconds are never blocked by <b>sshguard</b>. However, an increased <i>detection_time</i> may have an impact on legitimate users.</dd> 
<dt><b>[<b>-w</b> <i>address</i> | <i>whitelist_file</i>]</b></dt> 
<dd>Whitelist a single address, hostname, or address block given as <i>address</i>. This option can be given multiple times. Alternatively, provide an absolute path to a <i>whitelist_file</i> containing addresses to whitelist. See WHITELISTING.</dd> 
<dt><b><b>-h</b></b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>Print version information and exit.</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>SSHGUARD_USER</b></dt> 
<dd>When set, sandboxed processes drop permissions by changing to this user. Normally set and overridden in <i>sshguard.conf</i> using the SSHGUARD_USER variable.</dd> 
<dt><b>SSHGUARD_DEBUG</b></dt> 
<dd>Set to enable verbose output from <b>sshg-blocker</b>.</dd> 
<dt><b>SSHGUARD_STATS_DIR</b></dt> 
<dd>When set, write Prometheus-compatible statistics to .prom files in this directory every minute. The STATS_DIR variable in <i>sshguard.conf</i> will set and override this environment variable.</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b>%PREFIX%/etc/sshguard.conf</b></dt> 
<dd>See sample configuration file.</dd>
</dl><h2>WHITELISTING</h2>
<p>Whitelisted addresses are never blocked. Addresses can be specified on the command line or be stored in a file.</p>
<p>On the command line, give the <b>-w</b> option one or more times with an IP address, CIDR address block, or hostname as an argument. Hostnames are resolved once at startup. If a hostname resolves to multiple addresses, all of them are whitelisted. For example:</p> 
<pre>sshguard -w 192.168.1.10 -w 192.168.0.0/24 -w friend.example.com
    -w 2001:0db8:85a3:0000:0000:8a2e:0370:7334
    -w 2002:836b:4179::836b:0000/126
</pre>
<p>If the argument to <b>-w</b> begins with a forward slash ('/') or dot ('.'), the argument is treated as the path to a whitelist file.</p>
<p>The whitelist file contains comments (lines beginning with '#'), addresses, address blocks, or hostnames, one per line.</p> <h2>SEE ALSO</h2>
<p>sshguard-setup(7)</p>
