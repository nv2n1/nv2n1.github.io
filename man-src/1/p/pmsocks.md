---

title: "pmsocks(1)"
name: "pmsocks"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmsocks/"
description: "pmsocks – shell wrapper for performance monitoring across firewalls"
---

<p><b>pmsocks</b> - shell wrapper for performance monitoring across firewalls</p> <h2>SYNOPSIS</h2>
<pre><code>pmsocks path [args ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pmsocks</b> allows Performance Co-Pilot (PCP) clients running on hosts located on the internal side of a TCP/IP firewall to monitor remote hosts on the other side of the firewall. This assumes the firewall has been configured with a compliant <b>sockd</b> daemon and the necessary access controls are satisfied.</p>
<p><b>pmsocks</b> is a thin shell wrapper around the <b><a href="/docs/linux/man/8-tsocks/">tsocks</a></b>(8) library using the <b><a href="/docs/linux/man/1-tsocks/">tsocks</a></b>(1) utility, which are not included with PCP. You can obtain <b>tsocks</b> from <b>https://tsocks.sourceforge.net/</b>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tsocks.conf</i></dt> 
<dd>configuration file for the <b><a href="/docs/linux/man/8-tsocks/">tsocks</a></b>(8) library.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), <b><a href="/docs/linux/man/1-pmproxy/">pmproxy</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/8-tsocks/">tsocks</a></b>(8).</p>
