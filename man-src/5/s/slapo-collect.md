---
title: "slapo-collect(5)"
name: "slapo-collect"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slapo-collect/"
description: "slapo-collect – Collective attributes overlay to slapd"
---

<p>slapo-collect – Collective attributes overlay to slapd</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ldap/slapd.conf</code></pre><h2>DESCRIPTION</h2>
<p>The collect overlay is used to provide a relatively coarse implementation of RFC 3671 collective attributes. In X.500, a collective attribute is &quot;a user attribute whose values are the same for each member of an entry collection&quot;.</p>
<p>Collective attributes are added to entries returned by a search operation when the entry is within the scope of the related ancestor. Collective attributes can only be modified when the modification affects the related ancestor.</p>
 <h2>CONFIGURATION</h2>
<p>This <b>slapd.conf</b> option applies to the collect overlay. It should appear after the <b>overlay</b> directive.</p>
<dl> 
<dt><b>collectinfo &lt;DN&gt; &lt;attrlist&gt;</b></dt> 
<dd>Specify the <b>DN</b> of the ancestor entry and the set of related collective attributes, where <b>attrlist</b> is a comma-separated list of attributes. The <b>DN</b> should be within the naming context of the database.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/ldap/slapd.conf</dt> 
<dd>default slapd configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a></b>(5), <b><a href="/docs/linux/man/5-slapd-config/">slapd-config</a></b>(5), The <b><a href="/docs/linux/man/5-slapo-collect/">slapo-collect</a></b>(5) overlay supports dynamic configuration via <b>back-config</b>.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This module was written in 2003 by Howard Chu. This man page was written in 2008 by Pierangelo Masarati. <b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
