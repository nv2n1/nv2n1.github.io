---
title: "slapo-sssvlv(5)"
name: "slapo-sssvlv"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-sssvlv/"
description: "slapo-sssvlv – Server Side Sorting and Virtual List View overlay to slapd"
---

<p>slapo-sssvlv – Server Side Sorting and Virtual List View overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>This overlay implements the LDAP Server Side Sorting (RFC2891) control as well as the Virtual List View control. It also replaces the default implementation of the LDAP PagedResults (RFC2696) control, to ensure that it works with Sorting. The overlay can be used with any backend or globally for all backends.</p>
<p>Since a complete result set must be generated in memory before sorting can be performed, processing sort requests can have a large impact on the server's memory use. As such, any connection is limited to having only a limited number of sort requests active at a time. Additional limits may be configured as described below.</p>
 <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> options apply to the SSSVLV overlay. They should appear after the <b>overlay</b> directive.</p>
<dl> 
<dt><b>sssvlv-max &lt;num&gt;</b></dt> 
<dd>Set the maximum number of concurrent sort requests allowed across all connections. The default is one half of the number of server threads.</dd> 
<dt><b>sssvlv-maxkeys &lt;num&gt;</b></dt> 
<dd>Set the maximum number of keys allowed in a sort request. The default is 5.</dd> 
<dt><b>sssvlv-maxperconn &lt;num&gt;</b></dt> 
<dd>Set the maximum number of concurrent paged search requests per connection. The default is 5. The number of concurrent requests remains limited by <b>sssvlv-max.</b></dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd> 
<dt>/etc/ldap/slapd.d</dt> 
<dd>default slapd configuration directory</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5).</p>
<p>&quot;OpenLDAP Administrator's Guide&quot; (http://www.OpenLDAP.org/doc/admin/)</p>
<p>IETF LDAP Virtual List View proposal by D. Boreham, J. Sermersheim, and A. Kashi in IETF document &quot;draft-ietf-ldapext-ldapv3-vlv-09.txt&quot;.</p> <h2>AUTHOR</h2>
<p>Howard Chu</p>
