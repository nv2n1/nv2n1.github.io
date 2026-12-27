---
title: "filter-a(8)"
name: "filter-a"
section: "8"
letter: "f"
url: "/docs/linux/man/8-filter-a/"
description: "filter-a – filter A in DNS responses when AAAA is present"
---

<p>filter-a – filter A in DNS responses when AAAA is present</p> <h2>SYNOPSIS</h2>
<pre><code>plugin query "filter-a.so" [{ parameters }];</code></pre><h2>DESCRIPTION</h2>
<p><b>filter-a.so</b> is a query plugin module for <b>named</b>, enabling <b>named</b> to omit some IPv4 addresses when responding to clients.</p>
<p>For example:</p> 
<pre>plugin query &quot;filter-a.so&quot; {
        filter-a-on-v6 yes;
        filter-a-on-v4 yes;
        filter-a { 192.0.2.1; 2001:db8:2::1; };
};
</pre>
<p>This module is intended to aid transition from IPv4 to IPv6 by withholding IPv4 addresses from DNS clients which are not connected to the IPv4 Internet, when the name being looked up has an IPv6 address available. Use of this module is not recommended unless absolutely necessary.</p>
<p>Note: This mechanism can erroneously cause other servers not to give A records to their clients. If a recursing server with both IPv6 and IPv4 network connections queries an authoritative server using this mechanism via IPv6, it is denied A records even if its client is using IPv4.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>filter-a</b></b></dt> 
<dd>This option specifies a list of client addresses for which A filtering is to be applied. The default is <b>any</b>.</dd> 
<dt><b><b>filter-a-on-v6</b></b></dt> 
<dd>If set to <b>yes</b>, this option indicates that the DNS client is at an IPv6 address, in <b>filter-a</b>. If the response does not include DNSSEC signatures, then all A records are deleted from the response. This filtering applies to all responses, not only authoritative ones. <p>If set to <b>break-dnssec</b>, then A records are deleted even when DNSSEC is enabled. As suggested by the name, this causes the response to fail to verify, because the DNSSEC protocol is designed to detect deletions.</p> <p>This mechanism can erroneously cause other servers not to give A records to their clients. If a recursing server with both IPv6 and IPv4 network connections queries an authoritative server using this mechanism via IPv6, it is denied A records even if its client is using IPv4.</p> </dd> 
<dt><b><b>filter-a-on-v4</b></b></dt> 
<dd>This option is identical to <b>filter-a-on-v6</b>, except that it filters A responses to queries from IPv4 clients instead of IPv6 clients. To filter all responses, set both options to <b>yes</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p>BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
