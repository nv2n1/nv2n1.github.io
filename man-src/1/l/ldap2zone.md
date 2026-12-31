---

title: "ldap2zone(1)"
name: "ldap2zone"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldap2zone/"
description: "ldap2zone – convert zones saved inside the LDAP to bind9 zone files"
---

<p>ldap2zone – convert zones saved inside the LDAP to bind9 zone files</p> <h2>SYNOPSIS</h2>
<pre><code>ldap2zone zone-name LDAP-URL default-ttl [serial]</code></pre><h2>DESCRIPTION</h2>
<p>Convert zones saved in LDAP to ordinary zones files via <b>ldap2zone</b> in order to avoid dependencies from LDAP to bind.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>zone-name</b></dt> 
<dd>name of the zone to be extracted from LDAP. This can be a forward or a reverse zone.</dd> 
<dt><b>LDAP-URL</b></dt> 
<dd>URL to access the LDAP server in the format ldap[s]://server-ip/base.</dd> 
<dt><b>default-ttl</b></dt> 
<dd>Zone TTL in seconds</dd> 
<dt><b>serial</b></dt> 
<dd>Zone serial number.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>The script return zero values on success.</p> <h2>EXAMPLES</h2>
<p><b>ldap2zone</b> example.net ldap://ldap.example.net/dc=example,dc=net 1200 200708291528</p> <h2>AUTHOR</h2>
<p>Cajus Pollmeier &lt;cajus@debian.org&gt;</p>
