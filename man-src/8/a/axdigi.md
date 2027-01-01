---
title: "axdigi(8)"
name: "axdigi"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axdigi/"
description: "axdigi – axdigi file."
---

<p>axdigi – axdigi file.</p> <h2>DESCRIPTION</h2>
<p><b>axdigi</b> This executable should be loaded in your startup script with the command: /usr/local/sbin/axdigi (or path to where you installed it). This file enables cross-port digipeating within your linux's ax25 stack.</p>
<p>Special Conditions: <b>axdigi</b> In order to digipeat, you or the user *must* know your SSID associated with the ifconfig &lt;interface&gt; that is the direct link to the outbound path they wish to digi to. axdigi will handle the appropriate digipeat accordingly. If you have multiple ax25 interfaces, you should somehow list them for the users in the axports description so they will see them when doing an &quot;Interface&quot; command while on URONode. If the user wishes to log off URONode and digi through, then they must use the interface's SSID associated with the OUTBOUND path to their destination.</p>
<p>commands are:</p>
<dl> 
<dt><b>C &lt;destination&gt; via &lt;your interface-SSID&gt;</b></dt> 
<dd>If the user heard station A1BCD-7 on your ax0 interface, and that interface's SSID is: W1XYZ-9 (NOT the FlexID of URONode!) then the user would enter: c a1bcd-7 via w1xyz-9 even if their inbound interface might be ax1 and it's ifconfig shows your SSID as w1xyz-10!</dd> 
<dt><b>Detailed information</b></dt> 
<dd>If you have 3 ax25 interfaces ifconfigured as: ax0 - w1xyz-9 ax1 - w1xyz-10 ax2 - w1xyz-11 <p>User k2lmn would enter your node via ax2 and they wish to digi to a1bcd-7 which is heard on ax0 they would simply enter: c a1bcd-7 via w1xyz-9 to connect. Axdigi handles the crossport functions. If they tried: c a1bcd-7 via w1xyz-11 the connect would fail because it would attempt to digi OUT on your ax2 interface. This may get tricky so expect a need to educate your users on this. Unfortunately, linux lacks native cross-port digipeating at this time so this is a work-around.</p> </dd>
</dl> <h2>FILES</h2>
<p>/usr/local/sbin/axdigi</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4).</p>
