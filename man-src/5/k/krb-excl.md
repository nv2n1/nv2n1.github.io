---
title: "krb.excl(5)"
name: "krb-excl"
section: "5"
letter: "k"
url: "/docs/linux/man/5-krb-excl/"
description: "krb.excl – Lists exclusions for mapping kerberos principals to AFS identities"
---

<p>krb.excl – Lists exclusions for mapping kerberos principals to AFS identities</p> <h2>DESCRIPTION</h2>
<p><i>/etc/openafs/server/krb.excl</i> is an optional file that resides on an OpenAFS server and is used to list exceptions to the algorithm of mapping kerberos principals to AFS identities. It contains the name of one or more principals; each principal should be on a line by itself. If a principal appears in this file, that principal will never be recognized by an OpenAFS server as a local identity, even if the realm is specified as a local realm in <b>krb.conf</b>(5).</p>
<p>The principal names specified in this file must include the realm, and should be in Kerberos 4 format. That is, specify &quot;user.inst@REALM&quot;, not &quot;user/inst@REALM&quot;, &quot;user.inst&quot;, nor &quot;user/inst&quot;.</p> <h2>RATIONALE</h2>
<p>It is possible to use the <b>krb.conf</b>(5) configuration file to specify that multiple Kerberos realms can be considered `local' realms by OpenAFS fileservers, and those realms can be used nearly interchangeably. A site may list &quot;FOO.EXAMPLE.COM&quot; and &quot;BAR.EXAMPLE.COM&quot; to allow users to access AFS by using Kerberos tickets from either &quot;FOO.EXAMPLE.COM&quot; or &quot;BAR.EXAMPLE.COM&quot;, and be treated as AFS users local to that cell.</p>
<p>In many setups, one realm is really a `local' realm that is managed by the AFS administrators, and another `foreign' realm is specified in <i>krb.conf</i> that is managed by someone else, but in the same organization. In such a case, the principal names for users are the same, so users should be able to use either realm to authenticate to AFS. However, the principals for administrators are not the same between the two realms, and so the administrators in the `foreign' realm should not be considered AFS administrators. Specifying the administrator principals in the `foreign' realm prevents this, but still allows users to use either realm.</p> <h2>EXAMPLES</h2>
<p>The realms &quot;FOO.EXAMPLE.COM&quot; and &quot;AD.EXAMPLE.COM&quot; are configured to both be local realms, but &quot;AD.EXAMPLE.COM&quot; should not be used by AFS administrators. The AFS administrators are &quot;admin&quot; and &quot;smith.admin&quot;. <i>krb.excl</i> contains:</p>

<pre>   admin@AD.EXAMPLE.COM
   smith.admin@AD.EXAMPLE.COM
</pre>
<p>Now if someone authenticates with tickets for &quot;smith/admin@AD.EXAMPLE.COM&quot;, they will not be recognized as the &quot;smith.admin&quot; AFS identity. However, &quot;smith@AD.EXAMPLE.COM&quot; will be treated as the &quot;smith&quot; AFS identity, and &quot;smith/admin@FOO.EXAMPLE.COM&quot; will still be treated as &quot;smith.admin&quot;.</p> <h2>SEE ALSO</h2>
<p><b>krb.conf</b>(5)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Sine Nomine Associates</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Andrew Deason for OpenAFS.</p>
