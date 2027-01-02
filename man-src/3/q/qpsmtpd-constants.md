---
title: "Qpsmtpd::Constants(3)"
name: "qpsmtpd-constants"
section: "3"
letter: "q"
url: "/docs/linux/man/3-qpsmtpd-constants/"
description: "Qpsmtpd::Constants – Constants for plugins to use"
---

<p>Qpsmtpd::Constants – Constants for plugins to use</p> <h2>CONSTANTS</h2>
<p>See README.plugins for hook specific information on applicable constants.</p>
<p>Constants available:</p>
<dl> 
<dt>&quot;OK&quot;</dt> 
<dd>Return this only from the queue phase to indicate the mail was queued successfully.</dd> 
<dt>&quot;DENY&quot;</dt> 
<dd>Returning this from a hook causes a 5xx error (hard failure) to be returned to the connecting client.</dd> 
<dt>&quot;DENYSOFT&quot;</dt> 
<dd>Returning this from a hook causes a 4xx error (temporary failure - try again later) to be returned to the connecting client.</dd> 
<dt>&quot;DECLINED&quot;</dt> 
<dd>Returning this from a hook implies success, but tells qpsmtpd to go on to the next plugin.</dd> 
<dt>&quot;DONE&quot;</dt> 
<dd>Returning this from a hook implies success, but tells qpsmtpd to skip any remaining plugins for this phase.</dd>
</dl>
