---

title: "get-oui(1)"
name: "get-oui"
section: "1"
letter: "g"
url: "/docs/linux/man/1-get-oui/"
description: "get-oui – Fetch the arp-scan OUI file from the ieee-data package"
---

<p>get-oui – Fetch the arp-scan OUI file from the ieee-data package</p> <h2>SYNOPSIS</h2>
<pre><code>get-oui [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>get-oui</b> fetches the MAC/Vendor registry data from the ieee-data package and converts it to the format used by arp-scan. The contents of the following registries are processed:</p>

<table> <tr> <td>MA-L</td> <td>24-bit</td> <td>The original OUI registry</td> </tr> <tr> <td>MA-M</td> <td>28-bit</td> <td>Medium address block registry</td> </tr> <tr> <td>MA-S</td> <td>36-bit</td> <td>Small address block registry (OUI-36)</td> </tr> <tr> <td>IAB</td> <td>36-bit</td> <td>The IAB registry (closed for new applications)</td> </tr>
</table>
<p>This script creates <i>/usr/share/arp-scan/ieee-oui.txt</i> from the latest data on the ieee-data package. You can run <b># update-ieee-data &amp;&amp; get-oui</b> occasionally to keep the OUI file up to date.</p>

<p>The OUI data is fetched from ieee-data package files defined in the <b>get-oui</b> script and the output file is saved to the file <i>/usr/share/arp-scan/ieee-oui.txt</i> The output file name can be changed with the <b>-f</b> option.</p>
<p>The <i>/usr/share/arp-scan/ieee-oui.txt</i> file that is produced and updated by this script is used by <b>arp-scan</b> to determine the Ethernet card vendor from its hardware address.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display a brief usage message and exit.</dd> 
<dt><b>-f </b><i>&lt;fn&gt;</i></dt> 
<dd>Write the output to the specified file instead of the default <i>/usr/share/arp-scan/ieee-oui.txt.</i></dd> 
<dt><b>-v</b></dt> 
<dd>Display verbose progress messages.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/arp-scan/ieee-oui.txt</i></dt> 
<dd>The default output file.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>$ ./get-oui -v
Renaming ieee-oui.txt to ieee-oui.txt.bak
Opening ieee-oui.txt for output
Processing IEEE IAB registry data from file:///var/lib/ieee-data/iab.csv
        Downloaded 381454 bytes
        4575 IAB entries written to ieee-oui.txt
Processing IEEE MAM registry data from file:///var/lib/ieee-data/mam.csv
        Downloaded 492756 bytes
        4477 MAM entries written to ieee-oui.txt
Processing IEEE OUI registry data from file:///var/lib/ieee-data/oui.csv
        Downloaded 3051812 bytes
        32845 OUI entries written to ieee-oui.txt
Processing IEEE OUI36 registry data from file:///var/lib/ieee-data/oui36.csv
        Downloaded 466151 bytes
        5131 OUI36 entries written to ieee-oui.txt
Total of 47028 MAC/Vendor mappings written to ieee-oui.txt</pre> <h2>NOTES</h2>
<p><b>get-oui</b> is implemented in Perl, so you need to have the Perl interpreter installed on your system to use it.</p>
<p><b>get-oui</b> uses the <i>LWP::UserAgent</i> and <i>Text::CSV</i> Perl modules to fetch and process the IEEE registry data. You must have these modules installed on your system for it to work. These modules are available on most distributions, often called <i>libwww-perl</i> and <i>libtext-csv-perl</i>. They are also available in source form from CPAN.</p>
<p>You can use a proxy server by defining the <i>http_proxy</i> environment variable.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-arp-scan/">arp-scan</a></b>(1)</dt> 
 
<dt><b><a href="/docs/linux/man/1-arp-fingerprint/">arp-fingerprint</a></b>(1)</dt> 

</dl>
