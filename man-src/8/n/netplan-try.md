---
title: "netplan-try(8)"
name: "netplan-try"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-try/"
description: "netplan-try – try a configuration, optionally rolling it back"
---

<p>netplan-try – try a configuration, optionally rolling it back</p> <h2>SYNOPSIS</h2>
<p>netplan [--debug] try -h|--help</p><p>netplan [--debug] try [--config-file CONFIG_FILE] [--timeout TIMEOUT]</p><h2>DESCRIPTION</h2>
<p><b></b><b>netplan try</b><b></b> takes a <b></b><b>netplan</b><b></b>(5) configuration, applies it, and automatically rolls it back if the user does not confirm the configuration within a time limit.</p>
<p>A configuration can be confirmed or rejected interactively or by sending the SIGUSR1 or SIGINT signals.</p>
<p>This may be especially useful on remote systems, to prevent an administrator being permanently locked out of systems in the case of a network configuration error.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print basic help.</dd> 
<dt>--debug</dt> 
<dd>Print debugging output during the process.</dd> 
<dt>--config-file <i></i><i>CONFIG_FILE</i><i></i></dt> 
<dd>In addition to the usual configuration, apply <i></i><i>CONFIG_FILE</i><i></i>. It must be a YAML file in the <b></b><b>netplan</b><b></b>(5) format.</dd> 
<dt>--timeout <i></i><i>TIMEOUT</i><i></i></dt> 
<dd>Wait for <i></i><i>TIMEOUT</i><i></i> seconds before reverting. Defaults to 120 seconds. Note that some network configurations (such as STP) may take over a minute to settle.</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p><b></b><b>netplan try</b><b></b> uses similar procedures to <b></b><b>netplan apply</b><b></b>, so some of the same caveats apply around virtual devices.</p>
<p>There are also some known bugs: if <b></b><b>netplan try</b><b></b> times out or is cancelled, make sure to verify if the network configuration has in fact been reverted.</p>
<p>As with <b></b><b>netplan apply</b><b></b>, a reboot should fix any issues. However, be sure to verify that the configuration on disk is in the state you expect before rebooting!</p> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-generate</b><b></b>(8), <b></b><b>netplan-apply</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Daniel Axtens (<a href="mailto:daniel.axtens@canonical.com">daniel.axtens@canonical.com</a>).</p>
