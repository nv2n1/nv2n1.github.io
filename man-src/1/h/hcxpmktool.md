---
title: "hcxpmktool(1)"
name: "hcxpmktool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcxpmktool/"
description: "hcxpmktool – hcx tools set"
---

<p>hcxpmktool – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>hcxpmktool 7.1.2 (C) 2026 ZeroBeat usage : hcxpmktool &lt;options&gt;</p>
<p>short options: <b>-l</b> &lt;hash line&gt; : input hashcat hash line (<b>-m</b> 22000) <b>-e</b> &lt;ESSID&gt; : input Network Name (ESSID) <b>-p</b> &lt;PSK&gt; : input Pre Shared Key (PSK) or Plain Master Key (PMK) <b>-p</b> - : read Pre Shared Key (PSK) from stdin</p>
<dl> 
 
<dd>: small lists only</dd>
</dl>
<p>long options: <b>--help</b> : show this help <b>--version</b> : show version</p>
<p>exit codes: 0 = PSK/PMK confirmed 1 = ERROR occurred 2 = PSK/PMK unconfirmed</p>
<p>Important notice: hcxpmktool does not do NONCE ERROR CORRECTIONS in case of a packet loss, you get a wrong PTK</p>
