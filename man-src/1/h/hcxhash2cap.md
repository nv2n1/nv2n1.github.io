---
title: "hcxhash2cap(1)"
name: "hcxhash2cap"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcxhash2cap/"
description: "hcxhash2cap – hcx tools set"
---

<p>hcxhash2cap – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>hcxhash2cap 7.1.2 (C) 2026 ZeroBeat usage: hcxhash2cap &lt;options&gt;</p>
<p>options: <b>-c</b> &lt;file&gt; : output cap file</p>
<dl> 
 
<dd>if no cap file is selected, output will be written to single cap files format: mac_sta.cap (mac_sta.cap_x)</dd>
</dl>
<p><b>-h</b> : show this help <b>-v</b> : show version</p>
<p><b>--pmkid-eapol=</b>&lt;file&gt; : input PMKID EAPOL (22000) combi hash file <b>--pmkid=</b>&lt;file&gt; : input deprecated PMKID (16800) hash file <b>--hccapx=</b>&lt;file&gt; : input deprecated hccapx (2500) hash file <b>--hccap=</b>&lt;file&gt; : input ancient hccap (2500) file <b>--john=</b>&lt;file&gt; : input John the Ripper WPAPSK hash file <b>--help</b> : show this help <b>--version</b> : show version</p>
<p>Important notice: Conversion from a dump file to a hash file is not loss less. Hash files that contain EAPOL M3 MESSAGEs can't be converted back to a cap file.</p>
