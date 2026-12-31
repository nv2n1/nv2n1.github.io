---

title: "zone2ldap(1)"
name: "zone2ldap"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zone2ldap/"
description: "zone2ldap – convert zonefiles to ldif"
---

<p>zone2ldap – convert zonefiles to ldif</p> <h2>SYNOPSIS</h2>
<pre><code>zone2ldap {--named-conf=PATH,--zone-file=PATH --zone-name=NAME} [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p><b>zone2ldap</b> is a program that converts BIND zonefiles to ldif format which can inserted to an LDAP server.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--basedn<b>=</b></b><i><b>&lt;DN&gt;</b></i></dt> 
<dd>Base DN to store objects below</dd> 
<dt><b>--dnsttl</b></dt> 
<dd>Add dnsttl attribute to every entry</dd> 
<dt><b>--layout<b>=</b></b><i><b>&lt;layout&gt;</b></i></dt> 
<dd>How to arrange entries in the directory (&quot;simple&quot; or &quot;tree&quot;)</dd> 
<dt><b>--named-conf<b>=</b></b><i><b>&lt;PATH&gt;</b></i></dt> 
<dd>Path to a BIND named.conf to parse</dd> 
<dt><b>--resume</b></dt> 
<dd>Continue after errors</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose comments on operation</dd> 
<dt><b>--zone-file<b>=</b></b><i><b>&lt;PATH&gt;</b></i></dt> 
<dd>Zone file to parse</dd> 
<dt><b>--zone-name<b>=</b></b><i><b>&lt;NAME&gt;</b></i></dt> 
<dd>Specify a zone name if zone is set</dd>
</dl><h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-pdns_server/">pdns_server</a>(1)</p> <h2>AUTHOR</h2>
<p>PowerDNS.COM BV</p> <h2>COPYRIGHT</h2>
<p>PowerDNS.COM BV</p>
