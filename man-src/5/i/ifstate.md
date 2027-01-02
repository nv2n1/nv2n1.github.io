---
title: "ifstate(5)"
name: "ifstate"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ifstate/"
description: "/run/ifstate – interface state database"
---

<p><b>/run/ifstate</b> - interface state database</p> <h2>DESCRIPTION</h2>
<p>The <b>/run/ifstate</b> file describes the present state of the interface configuration -- namely, how many interfaces are up, how many dependencies each interface has which are up (the refcount), and whether or not an interface was explicitly brought up due to request or configuration.</p> <h2>FILE SYNTAX</h2>
<p>At a minimum, the <b>/run/ifstate</b> file contains at least one column, the physical to logical interface mapping. This column is formatted as such:</p>
 <pre>lo=lo
eth0=eth0
wlan0=work</pre> <p>The left side of the mapping is the physical interface, while the right side is the logical interface. This field is required to be present.</p>
<p>The next field is the reference count. This is a number that reflects the number of <b>active</b> dependencies an interface has. As interfaces are brought up and down, the refcount may change. This field is optional.</p>
<p>The final field denotes whether or not an interface was brought up explicitly -- either by being marked as <i>auto</i> or brought up manually using <b><a href="/docs/linux/man/8-ifup/">ifup</a></b>(8). The contents of this field if present is the <i>explicit</i> keyword.</p> <h2>EXAMPLES</h2>
<p>An example from a typical system with localhost, eth0 and a wireguard VPN:</p>
 <pre>lo=lo 1 explicit
eth0=eth0 2 explicit
wg0=wg0 1 explicit</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-interfaces/">interfaces</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Ariadne Conill &lt;ariadne@dereferenced.org&gt;</p>
