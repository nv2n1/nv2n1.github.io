---
title: "krb.conf(5)"
name: "krb-conf"
section: "5"
letter: "k"
url: "/docs/linux/man/5-krb-conf/"
description: "krb.conf – Configures the kerberos realm to AFS cell mapping"
---

<p>krb.conf – Configures the kerberos realm to AFS cell mapping</p> <h2>DESCRIPTION</h2>
<p>/etc/openafs/server/krb.conf is an optional file that resides on an OpenAFS server and is used to specify which Kerberos5 realms are trusted to authenticate to the local AFS cell. The format of the file is one or more realms separated by white space on the first line of the file. If the Kerberos5 realm matches the AFS cell name (case-insensitive), then this file can be omitted. krb.conf is only needed when the Kerberos5 realm does not match the cell name or multiple Kerberos5 realms authenticate to the same AFS cell.</p> <h2>SEE ALSO</h2>
<p><b>krb.excl</b>(5)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 Jason Edgecombe &lt;jason@rampaginggeek.com&gt;</p>
<p>This documentation is covered by the BSD License as written in the doc/LICENSE file. This man page was written by Jason Edgecombe for OpenAFS.</p>
