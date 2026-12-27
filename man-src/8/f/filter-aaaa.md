---
title: "filter-aaaa(8)"
name: "filter-aaaa"
section: "8"
letter: "f"
url: "/docs/linux/man/8-filter-aaaa/"
description: "filter-aaaa – filter AAAA in DNS responses when A is present"
---

<p>filter-aaaa – filter AAAA in DNS responses when A is present</p> <h2>SYNOPSIS</h2>
<pre><code>plugin query "filter-aaaa.so" [{ parameters }];</code></pre><h2>DESCRIPTION</h2>
<p><b>filter-aaaa.so</b> is a query plugin module for <b>named</b>, enabling <b>named</b> to omit some IPv6 addresses when responding to clients.</p>
<p>Until BIND 9.12, this feature was implemented natively in <b>named</b> and enabled with the <b>filter-aaaa</b> ACL and the <b>filter-aaaa-on-v4</b> and <b>filter-aaaa-on-v6</b> options. These options are no longer available in <b>named.conf</b> but can be passed as parameters to the <b>filter-aaaa.so</b> plugin, for example:</p> 
<pre>plugin query &quot;filter-aaaa.so&quot; {
        filter-aaaa-on-v4 yes;
        filter-aaaa-on-v6 yes;
        filter-aaaa { 192.0.2.1; 2001:db8:2::1; };
};
</pre>
<p>This module is intended to aid transition from IPv4 to IPv6 by withholding IPv6 addresses from DNS clients which are not connected to the IPv6 Internet, when the name being looked up has an IPv4 address available. Use of this module is not recommended unless absolutely necessary.</p>
<p>Note: This mechanism can erroneously cause other servers not to give AAAA records to their clients. If a recursing server with both IPv6 and IPv4 network connections queries an authoritative server using this mechanism via IPv4, it is denied AAAA records even if its client is using IPv6.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>filter-aaaa</b></b></dt> 
<dd>This option specifies a list of client addresses for which AAAA filtering is to be applied. The default is <b>any</b>.</dd> 
<dt><b><b>filter-aaaa-on-v4</b></b></dt> 
<dd>If set to <b>yes</b>, this option indicates that the DNS client is at an IPv4 address, in <b>filter-aaaa</b>. If the response does not include DNSSEC signatures, then all AAAA records are deleted from the response. This filtering applies to all responses, not only authoritative ones. <p>If set to <b>break-dnssec</b>, then AAAA records are deleted even when DNSSEC is enabled. As suggested by the name, this causes the response to fail to verify, because the DNSSEC protocol is designed to detect deletions.</p> <p>This mechanism can erroneously cause other servers not to give AAAA records to their clients. If a recursing server with both IPv6 and IPv4 network connections queries an authoritative server using this mechanism via IPv4, it is denied AAAA records even if its client is using IPv6.</p> </dd> 
<dt><b><b>filter-aaaa-on-v6</b></b></dt> 
<dd>This option is identical to <b>filter-aaaa-on-v4</b>, except that it filters AAAA responses to queries from IPv6 clients instead of IPv4 clients. To filter all responses, set both options to <b>yes</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p>BIND 9 Administrator Reference Manual.</p> <h2>Author</h2>
<p>Internet Systems Consortium</p> <h2>Copyright</h2>
<p>2026, Internet Systems Consortium</p>
