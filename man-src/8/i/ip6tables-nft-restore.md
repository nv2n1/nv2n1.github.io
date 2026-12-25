---
title: "ip6tables-nft-restore(8)"
name: "ip6tables-nft-restore"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip6tables-nft-restore/"
description: "xtables-nft – iptables using nftables kernel api"
---

<p>xtables-nft – iptables using nftables kernel api</p>
 <h2>DESCRIPTION</h2>
<p><b>xtables-nft</b> are versions of iptables that use the nftables API. This is a set of tools to help the system administrator migrate the ruleset from <b><a href="/docs/linux/man/8-iptables/">iptables</a>(8)</b>, <b><a href="/docs/linux/man/8-ip6tables/">ip6tables</a>(8)</b>, <b><a href="/docs/linux/man/8-arptables/">arptables</a>(8)</b>, and <b><a href="/docs/linux/man/8-ebtables/">ebtables</a>(8)</b> to <b><a href="/docs/linux/man/8-nftables/">nftables</a>(8)</b>.</p>
<p>The <b>xtables-nft</b> set is composed of several commands:</p>
<dl> 
<dt>•</dt> 
<dd>iptables-nft</dd> 
<dt>•</dt> 
<dd>iptables-nft-save</dd> 
<dt>•</dt> 
<dd>iptables-nft-restore</dd> 
<dt>•</dt> 
<dd>ip6tables-nft</dd> 
<dt>•</dt> 
<dd>ip6tables-nft-save</dd> 
<dt>•</dt> 
<dd>ip6tables-nft-restore</dd> 
<dt>•</dt> 
<dd>arptables-nft</dd> 
<dt>•</dt> 
<dd>ebtables-nft <p>These tools use the libxtables framework extensions and hook to the nf_tables kernel subsystem using the <b>nft_compat</b> module.</p>  </dd>
</dl> <h2>USAGE</h2>
<p>The xtables-nft tools allow you to manage the nf_tables backend using the native syntax of <b><a href="/docs/linux/man/8-iptables/">iptables</a>(8)</b>, <b><a href="/docs/linux/man/8-ip6tables/">ip6tables</a>(8)</b>, <b><a href="/docs/linux/man/8-arptables/">arptables</a>(8)</b>, and <b><a href="/docs/linux/man/8-ebtables/">ebtables</a>(8)</b>.</p>
<p>You should use the xtables-nft tools exactly the same way as you would use the corresponding original tools.</p>
<p>Adding a rule will result in that rule being added to the nf_tables kernel subsystem instead. Listing the ruleset will use the nf_tables backend as well.</p>
<p>When these tools were designed, the main idea was to replace each legacy binary with a symlink to the xtables-nft program, for example:</p>

<pre>	/sbin/iptables -&gt; /usr/sbin/iptables-nft-multi
	/sbin/ip6tables -&gt; /usr/sbin/ip6tables-nft-multi
	/sbin/arptables -&gt; /usr/sbin/arptables-nft-multi
	/sbin/ebtables -&gt; /usr/sbin/ebtables-nft-multi</pre>
<p>The iptables version string will indicate whether the legacy API (get/setsockopt) or the new nf_tables api is used:</p>
<pre>	iptables -V
	iptables v1.7 (nf_tables)</pre>
 <h2>DIFFERENCES TO LEGACY IPTABLES</h2>
<p>Because the xtables-nft tools use the nf_tables kernel API, rule additions and deletions are always atomic. Unlike iptables-legacy, iptables-nft -A .. will NOT need to retrieve the current ruleset from the kernel, change it, and re-load the altered ruleset. Instead, iptables-nft will tell the kernel to add one rule. For this reason, the iptables-legacy --wait option is a no-op in iptables-nft.</p>
<p>Use of the xtables-nft tools allow monitoring ruleset changes using the <b><a href="/docs/linux/man/8-xtables-monitor/">xtables-monitor</a>(8)</b> command.</p>
<p>When using -j TRACE to debug packet traversal to the ruleset, note that you will need to use <b><a href="/docs/linux/man/8-xtables-monitor/">xtables-monitor</a>(8)</b> in --trace mode to obtain monitoring trace events.</p>
 <h2>EXAMPLES</h2>
<p>One basic example is creating the skeleton ruleset in nf_tables from the xtables-nft tools, in a fresh machine:</p>

<pre>	root@machine:~# iptables-nft -L
	[...]
	root@machine:~# ip6tables-nft -L
	[...]
	root@machine:~# arptables-nft -L
	[...]
	root@machine:~# ebtables-nft -L
	[...]
	root@machine:~# nft list ruleset
	table ip filter {
		chain INPUT {
			type filter hook input priority 0; policy accept;
		}
		chain FORWARD {
			type filter hook forward priority 0; policy accept;
		}
		chain OUTPUT {
			type filter hook output priority 0; policy accept;
		}
	}
	table ip6 filter {
		chain INPUT {
			type filter hook input priority 0; policy accept;
		}
		chain FORWARD {
			type filter hook forward priority 0; policy accept;
		}
		chain OUTPUT {
			type filter hook output priority 0; policy accept;
		}
	}
	table bridge filter {
		chain INPUT {
			type filter hook input priority -200; policy accept;
		}
		chain FORWARD {
			type filter hook forward priority -200; policy accept;
		}
		chain OUTPUT {
			type filter hook output priority -200; policy accept;
		}
	}
	table arp filter {
		chain INPUT {
			type filter hook input priority 0; policy accept;
		}
		chain FORWARD {
			type filter hook forward priority 0; policy accept;
		}
		chain OUTPUT {
			type filter hook output priority 0; policy accept;
		}
	}</pre>
<p>(please note that in fresh machines, listing the ruleset for the first time results in all tables an chain being created).</p>
<p>To migrate your complete filter ruleset, in the case of <b><a href="/docs/linux/man/8-iptables/">iptables</a>(8)</b>, you would use:</p>

<pre>	root@machine:~# iptables-legacy-save &gt; myruleset # reads from x_tables
	root@machine:~# iptables-nft-restore myruleset   # writes to nf_tables</pre><p>or</p><pre>	root@machine:~# iptables-legacy-save | iptables-translate-restore | less</pre>
<p>to see how rules would look like in the nft <b><a href="/docs/linux/man/8-nft/">nft</a>(8)</b> syntax.</p>
 <h2>LIMITATIONS</h2>
<p>You should use <b>Linux kernel &gt;= 4.17</b>.</p>
<p>The CLUSTERIP target is not supported.</p>
<p>To get up-to-date information about this, please head to <b>http://wiki.nftables.org/</b>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nft/">nft</a>(8)</b>, <b><a href="/docs/linux/man/8-xtables-translate/">xtables-translate</a>(8)</b>, <b><a href="/docs/linux/man/8-xtables-monitor/">xtables-monitor</a>(8)</b></p>
 <h2>AUTHORS</h2>
<p>The nftables framework is written by the Netfilter project (https://www.netfilter.org).</p>
<p>This manual page was written by Arturo Borrero Gonzalez &lt;arturo@debian.org&gt; for the Debian project, but may be used by others.</p>
<p>This documentation is free/libre under the terms of the GPLv2+.</p>
