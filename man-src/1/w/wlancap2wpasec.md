---
title: "wlancap2wpasec(1)"
name: "wlancap2wpasec"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wlancap2wpasec/"
description: "wlancap2wpasec – hcx tools set"
---

<p>wlancap2wpasec – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>wlancap2wpasec 7.1.2 (C) 2026 ZeroBeat usage: wlancap2wpasec &lt;options&gt; [input.pcapng] [input.pcap] [input.cap] [input.pcapng.gz]...</p>
<dl> 
 
<dd>wlancap2wpasec &lt;options&gt; *.pcapng wlancap2wpasec &lt;options&gt; *.gz wlancap2wpasec &lt;options&gt; *.*</dd>
</dl>
<p>options: <b>-k</b> &lt;key&gt; : wpa-sec user key <b>-u</b> &lt;url&gt; : set user defined URL</p>
<dl> 
 
<dd>default = https://wpa-sec.stanev.org</dd>
</dl>
<p><b>-t</b> &lt;seconds&gt; : set connection timeout</p>
<dl> 
 
<dd>default = 30 seconds</dd>
</dl>
<p><b>-e</b> &lt;email address&gt; : set email address, if required <b>-R</b> : remove cap if upload was successful <b>-h</b> : this help <b>-v</b> : show version</p>
<p>Do not merge different cap files to a single cap file. This will lead to unexpected behaviour on ESSID changes or different link layer types. To remove unnecessary packets, run tshark: tshark <b>-r</b> input.cap <b>-R</b> &quot;(wlan.fc.type_subtype == 0x00 || wlan.fc.type_subtype == 0x02 || wlan.fc.type_subtype == 0x04 || wlan.fc.type_subtype == 0x05 || wlan.fc.type_subtype == 0x08 || eapol)&quot; <b>-2</b> <b>-F</b> pcapng <b>-w</b> output.pcapng To reduce the size of the cap file, compress it with gzip: gzip capture.pcapng</p>
<p>usage: wlancap2wpasec &lt;options&gt; [input.pcapng] [input.pcap] [input.cap] [input.pcapng.gz]...</p>
<dl> 
 
<dd>wlancap2wpasec &lt;options&gt; *.pcapng wlancap2wpasec &lt;options&gt; *.gz wlancap2wpasec &lt;options&gt; *.*</dd>
</dl>
<p>options: <b>-k</b> &lt;key&gt; : wpa-sec user key <b>-u</b> &lt;url&gt; : set user defined URL</p>
<dl> 
 
<dd>default = https://wpa-sec.stanev.org</dd>
</dl>
<p><b>-t</b> &lt;seconds&gt; : set connection timeout</p>
<dl> 
 
<dd>default = 30 seconds</dd>
</dl>
<p><b>-e</b> &lt;email address&gt; : set email address, if required <b>-R</b> : remove cap if upload was successful <b>-h</b> : this help <b>-v</b> : show version</p>
<p>Do not merge different cap files to a single cap file. This will lead to unexpected behaviour on ESSID changes or different link layer types. To remove unnecessary packets, run tshark: tshark <b>-r</b> input.cap <b>-R</b> &quot;(wlan.fc.type_subtype == 0x00 || wlan.fc.type_subtype == 0x02 || wlan.fc.type_subtype == 0x04 || wlan.fc.type_subtype == 0x05 || wlan.fc.type_subtype == 0x08 || eapol)&quot; <b>-2</b> <b>-F</b> pcapng <b>-w</b> output.pcapng To reduce the size of the cap file, compress it with gzip: gzip capture.pcapng</p>
