---
title: "slapd-monitor(5)"
name: "slapd-monitor"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapd-monitor/"
description: "slapd-monitor – Monitor backend to slapd"
---

<p>slapd-monitor – Monitor backend to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The <b>monitor</b> backend to <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8) is not an actual database; if enabled, it is automatically generated and dynamically maintained by <b>slapd</b> with information about the running status of the daemon.</p>
<p>To inspect all monitor information, issue a subtree search with base cn=Monitor, requesting that attributes &quot;+&quot; and &quot;*&quot; are returned. The monitor backend produces mostly operational attributes, and LDAP only returns operational attributes that are explicitly requested. Requesting attribute &quot;+&quot; is an extension which requests all operational attributes.</p> <h2>CONFIGURATION</h2>
<p>These <b>slapd.conf</b> options apply to the <b>monitor</b> backend database. That is, they must follow a &quot;database monitor&quot; line and come before any subsequent &quot;backend&quot; or &quot;database&quot; lines.</p>
<p>As opposed to most databases, the <b>monitor</b> database can be instantiated only once, i.e. only one occurrence of &quot;database monitor&quot; can occur in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file. Moreover, the suffix of the database cannot be explicitly set by means of the <b>suffix</b> directive. The suffix is automatically set to &quot;<i>cn=Monitor</i>&quot;.</p>
<p>The <b>monitor</b> database honors the <b>rootdn</b> and the <b>rootpw</b> directives, and the usual ACL directives, e.g. the <b>access</b> directive.</p>
<p>Other database options are described in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) manual page.</p> <h2>USAGE</h2>
<p>The usage is:</p>
<dl> 
<dt>1) enable the <b>monitor</b> backend at configure:</dt> 

</dl>
 <pre>configure --enable-monitor</pre> <dl> 
<dt>2) activate the <b>monitor</b> database in the <b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5) file:</dt> 

</dl>
 <pre>database monitor</pre> <dl> 
<dt>3) add ACLs as detailed in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5) to control access to the database, e.g.:</dt> 

</dl>
 <pre>access to dn.subtree=&quot;cn=Monitor&quot;
	by dn.exact=&quot;uid=Admin,dc=my,dc=org&quot; write
	by users read
	by * none</pre> <dl> 
<dt>4) ensure that the <b>core.schema</b> file is loaded.</dt> 
<dd>The <b>monitor</b> backend relies on some standard track attributeTypes that must be already defined when the backend is started.</dd>
</dl> <h2>ACCESS CONTROL</h2>
<p>The <b>monitor</b> backend honors access control semantics as indicated in <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5), including the <b>disclose</b> access privilege, on all currently implemented operations.</p> <h2>KNOWN LIMITATIONS</h2>
<p>The <b>monitor</b> backend does not honor size/time limits in search operations.</p> <h2>FILES</h2>
<dl> 
<dt><b>/etc/ldap/slapd.conf</b></dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), <b><a href="/docs/linux/man/5-slapd-access/">slapd.access</a></b>(5), <b><a href="/docs/linux/man/8-slapd/">slapd</a></b>(8), <b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
