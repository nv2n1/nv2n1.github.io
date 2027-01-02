---
title: "iscsi_session_tpgt_get(3)"
name: "iscsi_session_tpgt_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_tpgt_get/"
description: "iscsi_session_tpgt_get – Retrieve target portal group tag of specified session"
---

<p>iscsi_session_tpgt_get – Retrieve target portal group tag of specified session</p> <h2>SYNOPSIS</h2>
<pre><code>int32_t iscsi_session_tpgt_get (struct iscsi_session *se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>se</dt> 
<dd>Pointer of 'struct iscsi_session'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the target portal group tag of specified iSCSI session.</p>
<p>The target portal group tag is a value that uniquely identifies a portal group within an iSCSI target node. This key carries the value of the tag of the portal group that is servicing the Login request. The iSCSI target returns this key to the initiator in the Login Response PDU to the first Login Request PDU that has the C bit set to 0 when TargetName is given by the initiator.</p> <h2>RETURN</h2>
<p>int32_t. -1 if not supported.</p>
