---
title: "mac-vendor(5)"
name: "mac-vendor"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mac-vendor/"
description: "mac-vendor – Ethernet vendor file for arp-scan"
---

<p>mac-vendor – Ethernet vendor file for arp-scan</p> <h2>SYNOPSIS</h2>
<pre><code>mac-vendor.txt</code></pre><h2>DESCRIPTION</h2>
<p>The <i>mac-vendor.txt</i> contains Ethernet MAC to vendor string mappings for <b>arp-scan</b>. It is used in addition to the IEEE OUI listings in <i>ieee-oui.txt</i>. It is for MAC-vendor mappings that are not covered by the IEEE manufacturer listings.</p>
<p>Each line in the <i>mac-vendor.txt</i> file contains a MAC-vendor mapping in the form:</p>

<pre>&lt;MAC-Prefix&gt;&lt;TAB&gt;&lt;Vendor&gt;</pre>
<p>Where &lt;MAC-Prefix&gt; is the prefix of the MAC address in hex, and &lt;Vendor&gt; is the name of the vendor. The prefix can be of any length from two hex digits (one octet) to twelve hex digits (six octets, the entire Ethernet hardware address).</p>
<p>Alphabetic hex characters [A-F] may use either upper or lower case, and seperator symbols such as &quot;:&quot;, &quot;-&quot; and &quot;.&quot; are ignored. This permits the use of standard format MAC addresses in this file.</p>
<p>For example:</p>
<table> <tr> <td>01:23:45 matches 01:23:45:xx:xx:xx, where xx represents any value;</td> </tr> <tr> <td>01:23:45:6 matches 01:23:45:6x:xx:xx; and</td> </tr> <tr> <td>01:23:45:67 matches 01:23:45:67:xx:xx.</td> </tr>
</table>
<p>Do not include entries from the IEEE OUI listings, as these are already in the file ieee-oui.txt, which is automatically used by arp-scan. See <a href="/docs/linux/man/1-get-oui/">get-oui</a>(1) for details of how to update the OUI listings.</p>
<p>The order of entries in the file is not important.</p>
<p>Blank lines and lines beginning with &quot;#&quot; are ignored. <b>arp-scan</b> will attempt to match larger prefixes before trying to match smaller ones, and will stop at the first match.</p> <h2>FILES</h2>
<p><i>/usr/local/share/arp-scan/mac-vendor.txt</i></p> <h2>EXAMPLE</h2>
<pre># From nmap Debian bug report #369681 dated 31 May 2006
52:54:00        QEMU
b0:c4:20        Bochs
# From RFC 2338: 00-00-5E-00-01-{VRID}
00:00:5e:00:01  VRRP (last octet is VRID)
# Microsoft WLBS (Windows NT Load Balancing Service)
# http://www.microsoft.com/technet/prodtechnol/acs/reskit/acrkappb.mspx
02:bf   Microsoft WLBS (last four octets are IP address)
# Cisco HSRP (Hot Standby Routing Protocol)
# 00-00-0c-07-ac-XX, where XX is the HSRP group number (0 to 255)
00:00:0c:07:ac  HSRP (last octet is group number)</pre> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-arp-scan/">arp-scan</a></b>(1)</dt> 
 
<dt><b><a href="/docs/linux/man/1-get-oui/">get-oui</a></b>(1)</dt> 
 
<dt><b><a href="/docs/linux/man/1-arp-fingerprint/">arp-fingerprint</a></b>(1)</dt> 

</dl>
