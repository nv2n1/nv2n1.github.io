---
title: "hcxhashtool(1)"
name: "hcxhashtool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcxhashtool/"
description: "hcxhashtool – hcx tools set"
---

<p>hcxhashtool – hcx tools set</p> <h2>DESCRIPTION</h2>
<p>hcxhashtool 7.1.2 (C) 2026 ZeroBeat usage: hcxhashtool &lt;options&gt;</p>
<p>options: <b>-i</b> &lt;file&gt; : input PMKID/EAPOL hash file <b>-o</b> &lt;file&gt; : output PMKID/EAPOL hash file <b>-E</b> &lt;file&gt; : output ESSID list (autohex enabled) <b>-E</b> stdout : output ESSID list to stdout (autohex enabled) <b>-L</b> &lt;file&gt; : output ESSID list (unfiltered and unsorted)</p>
<dl> 
 
<dd>useful in combination with hashcat <b>-a9</b> option</dd>
</dl>
<p><b>-d</b> : download https://standards-oui.ieee.org/oui.txt</p>
<dl> 
 
<dd>and save to ~/.hcxtools/oui.txt internet connection required</dd>
</dl>
<p><b>-h</b> : show this help <b>-v</b> : show version</p>
<p><b>--essid-group</b> : convert to ESSID groups in working directory</p>
<dl> 
<dt>full advantage of reuse of PBKDF2</dt> 
<dd>not on old hash formats</dd>
</dl>
<p><b>--oui-group</b> : convert to OUI groups in working directory</p>
<dl> 
 
<dd>not on old hash formats</dd>
</dl>
<p><b>--mac-group-ap</b> : convert APs to MAC groups in working directory</p>
<dl> 
 
<dd>not on old hash formats</dd>
</dl>
<p><b>--mac-group-client</b> : convert CLIENTs to MAC groups in working directory</p>
<dl> 
 
<dd>not on old hash formats</dd>
</dl>
<p><b>--type=</b>&lt;digit&gt; : filter by hash type</p>
<dl> 
<dt>bitmask:</dt> 
<dd>1 = PMKID 2 = EAPOL</dd>
<dd>default PMKID and EAPOL (1+2=3)</dd></dl>
<p><b>--hcx-min=</b>&lt;digit&gt; : disregard hashes with occurrence lower than hcx-min/ESSID <b>--hcx-max=</b>&lt;digit&gt; : disregard hashes with occurrence higher than hcx-max/ESSID <b>--essid-len</b> : filter by ESSID length</p>
<dl> 
 
<dd>default ESSID length: 0...32</dd>
</dl>
<p><b>--essid-min</b> : filter by ESSID minimum length</p>
<dl> 
 
<dd>default ESSID minimum length: 0</dd>
</dl>
<p><b>--essid-max</b> : filter by ESSID maximum length</p>
<dl> 
 
<dd>default ESSID maximum length: 32</dd>
</dl>
<p><b>--essid=</b>&lt;ESSID&gt; : filter by ESSID <b>--essid-part=</b>&lt;part of ESSID&gt; : filter by part of ESSID (case sensitive) <b>--essid-partx=</b>&lt;part of ESSID&gt;: filter by part of ESSID (case insensitive)</p>
<dl> 
 
<dd>locale and wide characters are ignored</dd>
</dl>
<p><b>--essid-list=</b>&lt;file&gt; : filter by ESSID file <b>--essid-regex=</b>&lt;regex&gt; : filter ESSID by regular expression <b>--mac-ap=</b>&lt;MAC&gt; : filter AP by MAC</p>
<dl> 
 
<dd>format: 001122334455, 00:11:22:33:44:55, 00-11-22-33-44-55 (hex)</dd>
</dl>
<p><b>--mac-client=</b>&lt;MAC&gt; : filter CLIENT by MAC</p>
<dl> 
 
<dd>format: 001122334455, 00:11:22:33:44:55, 00-11-22-33-44-55 (hex)</dd>
</dl>
<p><b>--mac-list=</b>&lt;file&gt; : filter by MAC file</p>
<dl> 
 
<dd>format: 001122334455, 00:11:22:33:44:55, 00-11-22-33-44-55 (hex)</dd>
</dl>
<p><b>--mac-skiplist=</b>&lt;file&gt; : exclude MAC from file</p>
<dl> 
 
<dd>format: 001122334455, 00:11:22:33:44:55, 00-11-22-33-44-55 (hex)</dd>
</dl>
<p><b>--oui-ap=</b>&lt;OUI&gt; : filter AP by OUI</p>
<dl> 
 
<dd>format: 001122, 00:11:22, 00-11-22 (hex)</dd>
</dl>
<p><b>--oui-client=</b>&lt;OUI&gt; : filter CLIENT by OUI</p>
<dl> 
 
<dd>format: 001122, 00:11:22, 00-11-22 (hex)</dd>
</dl>
<p><b>--vendor=</b>&lt;VENDOR&gt; : filter AP or CLIENT by (part of) VENDOR name <b>--vendor-ap=</b>&lt;VENDOR&gt; : filter AP by (part of) VENDOR name <b>--vendor-client=</b>&lt;VENDOR&gt; : filter CLIENT by (part of) VENDOR name <b>--authorized</b> : filter EAPOL pairs by status authorized (M2M3, M3M4, M1M4) <b>--challenge</b> : filter EAPOL pairs by status CHALLENGE (M1M2, M1M2ROGUE) <b>--rc</b> : filter EAPOL pairs by replaycount status checked <b>--rc-not</b> : filter EAPOL pairs by replaycount status not checked <b>--apless</b> : filter EAPOL pairs by status M1M2ROGUE (M2 requested from CLIENT) <b>--info=</b>&lt;file&gt; : output detailed information about content of hash file</p>
<dl> 
 
<dd>no filter options available</dd>
</dl>
<p><b>--info</b>=<i>stdout</i> : stdout output detailed information about content of hash file</p>
<dl> 
 
<dd>no filter options available</dd>
</dl>
<p><b>--info-vendor=</b>&lt;file&gt; : output detailed information about ACCESS POINT and CLIENT VENDORs</p>
<dl> 
 
<dd>no filter options available</dd>
</dl>
<p><b>--info-vendor-ap=</b>&lt;file&gt; : output detailed information about ACCESS POINT VENDORs</p>
<dl> 
 
<dd>no filter options available</dd>
</dl>
<p><b>--info-vendor-client=</b>&lt;file&gt; : output detailed information about CLIENT VENDORs</p>
<dl> 
 
<dd>no filter options available</dd>
</dl>
<p><b>--info-vendor</b>=<i>stdout</i> : stdout output detailed information about ACCESS POINT and CLIENT VENDORs</p>
<dl> 
 
<dd>no filter options available</dd>
</dl>
<p><b>--info-vendor-ap</b>=<i>stdout</i> : stdout output detailed information about ACCESS POINT VENDORs</p>
<dl> 
 
<dd>no filter options available</dd>
</dl>
<p><b>--info-vendor-client</b>=<i>stdout</i> : stdout output detailed information about CLIENT VENDORs</p>
<dl> 
 
<dd>no filter options available</dd>
</dl>
<p><b>--psk=</b>&lt;PSK&gt; : pre-shared key to test</p>
<dl> 
<dt>due to PBKDF2 calculation this is a very slow process</dt> 
<dd>no nonce error corrections</dd>
</dl>
<p><b>--pmk=</b>&lt;PMK&gt; : plain master key to test</p>
<dl> 
 
<dd>no nonce error corrections</dd>
</dl>
<p><b>--hccapx-in=</b>&lt;file&gt; : input deprecated hccapx file</p>
<dl> 
 
<dd>MESSSAGEPAIR is taken from the hccapx source</dd>
</dl>
<p><b>--hccapx-out=</b>&lt;file&gt; : output to deprecated hccapx file <b>--hccap-in=</b>&lt;file&gt; : input ancient hccap file <b>--hccap-out=</b>&lt;file&gt; : output to ancient hccap file</p>
<dl> 
<dt>MESSSAGEPAIR is calculated from the EAPOL MESSAGE</dt> 
<dd>due to missing information, the worst case value is calculated</dd>
</dl>
<p><b>--hccap-single</b> : output to ancient hccap single files (MAC + count) <b>--john=</b>&lt;file&gt; : output to deprecated john file <b>--vendorlist</b> : stdout output complete OUI list sorted by OUI <b>--help</b> : show this help <b>--version</b> : show version</p>
<p>Important notice: hcxhashtool does not do NONCE ERROR CORRECTIONS in case of a packet loss, you get a wrong PTK</p>
