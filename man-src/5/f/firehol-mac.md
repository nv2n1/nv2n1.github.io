---
title: "firehol-mac(5)"
name: "firehol-mac"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-mac/"
description: "firehol-mac – ensure source IP and source MAC address match"
---

<p>firehol-mac – ensure source IP and source MAC address match</p> <h2>SYNOPSIS</h2>
<pre><code>mac IP macaddr</code></pre><h2>DESCRIPTION</h2>
<p>Any mac commands will affect all traffic destined for the firewall host, or to be forwarded by the host. They must be declared before the first router or interface.</p> <p><b>Note</b></p>
<p>There is also a mac parameter which allows matching MAC addresses within individual rules (see firehol-params(5)).</p> <p>The mac helper command DROPs traffic from the <i>IP</i> address that was not sent using the <i>macaddr</i> specified.</p>
<p>When packets are dropped, a log is produced with the label “MAC MISSMATCH” (sic.). mac obeys the default log limits (see [LOGGING][] in firehol-params(5)).</p> <p><b>Note</b></p>
<p>This command restricts an IP to a particular MAC address. The same MAC address is permitted send traffic with a different IP.</p> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>mac 192.0.2.1    00:01:01:00:00:e6
mac 198.51.100.1 00:01:01:02:aa:e8
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><a href="/docs/linux/man/1-firehol/">firehol</a>(1) - FireHOL program</dd> 
<dt>•</dt> 
<dd>firehol.conf(5) - FireHOL configuration</dd> 
<dt>•</dt> 
<dd>firehol-params(5) - optional rule parameters</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/firehol-manual.pdf">FireHOL Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">FireHOL Online Documentation</a></dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
