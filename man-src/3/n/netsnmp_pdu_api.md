---
title: "netsnmp_pdu_api(3)"
name: "netsnmp_pdu_api"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsnmp_pdu_api/"
description: "snmp_pdu_create, snmp_clone_pdu, snmp_fix_pdu, snmp_free_pdu – netsnmp_pdu_api functions"
---

<p>snmp_pdu_create, snmp_clone_pdu, snmp_fix_pdu, snmp_free_pdu – netsnmp_pdu_api functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;net-snmp/pdu_api.h&gt;
netsnmp_pdu *snmp_pdu_create( inttype);
netsnmp_pdu *snmp_clone_pdu( netsnmp_pdu*pdu);
netsnmp_pdu *snmp_fix_pdu( netsnmp_pdu*pdu, int idx);
netsnmp_pdu *snmp_free_pdu( netsnmp_pdu*pdu);</code></pre><h2>DESCRIPTION</h2>
<p>These functions deal with SNMP request structures.</p>
<p><b>snmp_pdu_create</b></p>
<p><b>snmp_clone_pdu</b></p>
<p><b>snmp_fix_pdu</b></p>
<p><b>snmp_free_pdu</b></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-netsnmp_varbind_api/">netsnmp_varbind_api</a>(3), <a href="/docs/linux/man/3-netsnmp_session_api/">netsnmp_session_api</a>(3)</p>
