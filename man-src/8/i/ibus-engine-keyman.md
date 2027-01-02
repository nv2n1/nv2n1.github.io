---
title: "ibus-engine-keyman(8)"
name: "ibus-engine-keyman"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ibus-engine-keyman/"
description: "ibus-engine-keyman – multiple language input engine based on ibus"
---

<p>ibus-engine-keyman – multiple language input engine based on ibus</p> <h2>DESCRIPTION</h2>
<p>ibus-engine-keyman [options]</p>
<dl> 
<dt>this command should run from ibus, don't run it directly.</dt> 
 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this message.</dd> 
<dt><b>-x</b>, <b>--xml</b></dt> 
<dd>generate XML listing all keyboards. This is used by ibus.</dd> 
<dt><b>-i</b>, <b>--ibus</b></dt> 
<dd>Component is executed by ibus</dd> 
<dt><b>--testing</b></dt> 
<dd>Component is executed by integration tests.</dd>
</dl> <h3>example:</h3>
<dl> 
 
<dd>./ibus-engine-keyman --ibus  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ibus/">ibus</a>(1)</b></p>
