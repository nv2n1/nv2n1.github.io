---
title: "fgadm(8)"
name: "fgadm"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fgadm/"
description: "fgadm – filtergen command program"
---

<p>fgadm – filtergen command program</p>
 <h2>SYNOPSIS</h2>
<pre><code>fgadm [ check | reload | save | stop ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fgadm</b> is a simple command interface for managing <b>filtergen</b>(8) based packet filters.</p>
 <h2>USAGE</h2>
<p><b>fgadm</b> can be used to stop existing filters (thus turning them off), reload new packet filters, save currently running filters for longevity, and to check filter scripts for errors before reloading.</p>

<p>The following commands are accepted by <b>fgadm</b>:</p>

<dl> 
<dt><b>check</b></dt> 
<dd>Check the filter script <i>/etc/filtergen/rules.filter</i> for errors. The generated filter will be printed on standard output, and errors printed to standard error.  </dd> 
<dt><b>reload</b></dt> 
<dd>Replace the current live packet filter with the one in <i>/etc/filtergen/rules.filter</i>. The script will be tested for errors before reloading.  </dd> 
<dt><b>save</b></dt> 
<dd>The current live packet filter will be saved in a distribution-friendly way. On Red Hat systems, this will save the iptables or ipchains firewall that is currently loaded into the kernel to load at boot with the <i>iptables</i> or <i>ipchains</i> initscript.  </dd> 
<dt><b>stop</b></dt> 
<dd>This command will flush the current live packet filter out and put it in a default accept mode, thus no firewalling will be in place. This is useful to abort firewalls in an emergency.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>One may find the following sequence of commands useful for making firewall changes on live servers:</p>
<p># <b>at now + 2 min</b> <br/> warning: commands will be executed using (in order) a) $SHELL b) login shell c) /bin/sh <br/> at&gt; <b>fgadm stop</b> <br/> at&gt; <b>^D</b>&lt;EOT&gt; <br/> job 53 at 2004-06-07 17:25 <br/> # <b>fgadm check</b> <br/> # <b>fgadm reload</b> <br/> # <b>atq</b> <br/> 53 <br/> # <b>atrm 53</b> <br/> # <b>fgadm save</b></p>
 <h2>FILES</h2> <h3>/etc/filtergen/rules.filter</h3>
<p>Packet filter descriptions are read from this file when <b>fgadm</b> is used.</p>
 <h3>/etc/filtergen/fgadm.conf</h3>
<p>This file alters the behaviour of <b>filtergen</b> as called from <b>fgadm</b>.</p>
 <h2>BUGS</h2>
<p><b>fgadm save</b> does not work on Debian systems with iptables due to a lack of common sense in the iptables package.</p>
 <h2>SEE ALSO</h2>
<p><b>filtergen</b>(8), <b>filter_syntax</b>(5), <b>filter_backends</b>(5)</p>
 <h2>AUTHOR</h2>
<p><b>fgadm</b> was written by Jamie Wilkinson &lt;jaq@spacepants.org&gt; for the filtergen package, to ease maintenance of filtergen-based firewalls.</p>
