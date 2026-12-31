---
title: "l2tp-secrets(5)"
name: "l2tp-secrets"
section: "5"
letter: "l"
url: "/docs/linux/man/5-l2tp-secrets/"
description: "l2tp-secrets – L2TPD secrets file"
---

<p>l2tp-secrets – L2TPD secrets file</p>
 <h2>DESCRIPTION</h2>
<p>The l2tp-secrets file contains challenge-response authentication information for xl2tpd, the implementation of l2tp protocol. The format of the file is derived from the pap and chap secrets file format used in pppd.</p>
<p>The secrets file is composed of zero or more lines with 3 fields each. Each line represents an authentication secret. The 3 fields represent our hostname, the remote hostname and the secret used in the authentication process.</p>
<p>The first field is for our hostname, a &quot;*&quot; may be used as a wildcard.</p>
<p>The second field is for the remote system's hostname. Again, a &quot;*&quot; may be used as a wildcard.</p>
<p>The third field is the secret used if the previous two fields match the hostnames of the systems involved. The secret should, ideally, be at 16 characters long (the length of an MD5 digest output), and should probably be longer to ensure sufficient security. There is no minimum length requirement, however.</p>
 <h2>FILES</h2>
<p>/etc/xl2tpd/xl2tpd.conf</p>
<p>/etc/xl2tpd/l2tp-secrets</p>
<p>/var/run/xl2tpd/l2tp-control</p>
 <h2>BUGS</h2>
<p>Please send bugs and comment to xl2tpd@lists.xelerance.com</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-xl2tpd/">xl2tpd</a>(8), <a href="/docs/linux/man/5-xl2tpd-conf/">xl2tpd.conf</a>(5)</p>
 <h2>AUTHORS</h2>
<p>Michael Richardson &lt;mcr@xelerance.com&gt; Paul Wouters &lt;paul@xelerance.com&gt;</p>
<p>Patched contributed by: <br/> Jacco de Leeuw &lt;jacco2@dds.nl&gt; <br/> Cedric Schieli &lt;cschieli@gmail.com&gt;</p>
<p>Previous development was hosted at sourceforge (http://www.sourceforge.net/projects/l2tpd) by:</p>
<p>Scott Balmos &lt;sbalmos@iglou.com&gt; <br/> David Stipp &lt;dstipp@one.net&gt; <br/> Jeff McAdams &lt;jeffm@iglou.com&gt;</p>

<p>Based off of l2tpd version 0.60 <br/> Copyright (C)1998 Adtran, Inc. <br/> Mark Spencer &lt;markster@marko.net&gt;</p>
