---
title: "ip-ioam(8)"
name: "ip-ioam"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ip-ioam/"
description: "ip-ioam – IPv6 In-situ OAM (IOAM)"
---

<p>ip-ioam – IPv6 In-situ OAM (IOAM)</p> <h2>SYNOPSIS</h2>
<p>ip ioam { COMMAND | help }</p><p>ip ioam namespace show</p><p>ip ioam namespace add ID [ data DATA32 ] [ wide DATA64 ]</p><p>ip ioam namespace del ID</p><p>ip ioam schema show</p><p>ip ioam schema add ID DATA</p><p>ip ioam schema del ID</p><p>ip ioam namespace set ID schema { ID | none }</p><p>ip ioam monitor</p><h2>DESCRIPTION</h2>
<p>The <b>ip ioam</b> command is used to configure IPv6 In-situ OAM (IOAM6) internal parameters, namely IOAM namespaces and schemas.</p>
<p>Those parameters also include the mapping between an IOAM namespace and an IOAM schema.</p>
<p>The <b>ip ioam monitor</b> command displays IOAM data received.</p>
 <h2>EXAMPLES</h2> <h3>Configure an IOAM namespace (ID = 1) with both data (32 bits) and wide data (64 bits)</h3>
<pre># ip ioam namespace add 1 data 0xdeadbeef wide 0xcafec0caf00dc0de</pre> <h3>Link an existing IOAM schema (ID = 7) to an existing IOAM namespace (ID = 1)</h3>
<pre># ip ioam namespace set 1 schema 7</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ip-route/">ip-route</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Justin Iurman &lt;justin.iurman@uliege.be&gt;</p>
