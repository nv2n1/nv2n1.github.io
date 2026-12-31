---
title: "ipv6loganon(8)"
name: "ipv6loganon"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipv6loganon/"
description: "ipv6loganon – HTTP server log file anonymizer"
---

<p>ipv6loganon – HTTP server log file anonymizer</p> <h2>SYNOPSIS</h2>
<pre><code>cat /var/log/httpd/access_log | ipv6loganon [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This program anonymizes IPv4/IPv6 addresses in HTTP server log files</p>
<p>Takes data from stdin, processes it to stdout.</p>
<p>Depending on the anonymization method, address parts (prefix/interface identifier) are</p>
<p>1. simply <b>zeroized</b> by given masks.</p>
<p>2. <b>anonymized</b> by zeroizing only required bits (partially depending on specified masks).</p>
<p>3. anonymized by trying to keep for IPv4 and IPv6 addresses (<b>keep-type-asn-cc</b>)</p>
<p>When zeroing only required bits (mode 2) the possibilities are</p>

<dl> 
<dt>IID:</dt> 

</dl> <dl> 
<dt>EUI-48/64:</dt> 
<dd>serial number would be zero'ed, keeping OID ISATAP: client IPv4 address would be anonymized by given IPv4 mask TEREDO: client IPv4 address would be anonymized by given IPv4 mask, client port would be zero'ed</dd> 
<dt>6to4(Microsoft):</dt> 
<dd>client IPv4 address would be anonymized by given IPv4 mask</dd> 
<dt>local:</dt> 
<dd>whole IID would be zero'ed (except if privacy extension was detected, then replaced by a special token)</dd>
</dl> <dl> 
<dt>Prefix:</dt> 
<dd>IPv6 addresses including IPv4 address of client will be anonymized by the given IPv4 mask  </dd>
</dl>
<p>When anonymizing with keep (mode 3) the relevant fields are: <b>type</b> of address, Autonomous System Number (<b>ASN</b>), and Country Code (<b>CC</b>)</p>
<p>This method requires an IPv4/IPv6 to Country Code and ASN resolution, provided by GeoIP</p>
<p>Big advantage: <a href="/docs/linux/man/8-ipv6logstats/">ipv6logstats</a>(8) result should be the same as with raw data</p>
<p>Anonymized IPv4 addresses are from experimental range <b>240.0.0.0/8</b></p>
<p>Anonymized IPv6 addresses are using (currently hijacked) prefix <b>a909::/16</b></p>
<p>Anonymized IPv6 IID is starting with <b>a9x9</b> (x = anonymized nibbles of SLA)</p> <h2>OPTIONS</h2>
<p>General options:</p>
<dl> 
<dt><b>[-d|--debug </b><i>DEBUGVALUE</i><b>]</b></dt> 
<dd>debug value (bitwise like) can also be set by IPV6CALC_DEBUG environment value</dd> 
<dt><b>[-v|--version [-v [-v]]]</b></dt> 
<dd>version information (2 optional detail levels)</dd> 
<dt><b>[-v|--version -h]</b></dt> 
<dd>explanation of feature tokens</dd> 
<dt><b>[-V|--verbose]</b></dt> 
<dd>be more verbose</dd> 
<dt><b>[-h|--help|-?]</b></dt> 
<dd>this online help</dd>
</dl>
<p>External database options (depending on compiled-in suppport):</p>
<dl> 
<dt><b>[--db-ip2location-disable]</b></dt> 
<dd>IP2Location support disabled</dd> 
<dt><b>[--db-ip2location-dir</b> <i>DIRECTORY</i><b>]</b></dt> 
<dd>IP2Location database directory (default: /usr/share/IP2Location)</dd> 
<dt><b>[--db-geoip-disable]</b></dt> 
<dd>GeoIP support disabled</dd> 
<dt><b>[--db-geoip-dir</b> <i>DIRECTORY</i><b>]</b></dt> 
<dd>GeoIP database directory (default: /usr/share/GeoIP)</dd>
</dl>
<p>Input/output options:</p>
<dl> 
<dt><b>[-w|--write]</b></dt> 
<dd>write output to file instead of stdout</dd> 
<dt><b>[-a|--append]</b></dt> 
<dd>append output to file instead of stdout</dd> 
<dt><b>[-f|--flush]</b></dt> 
<dd>flush output after each line</dd> 
<dt><b>[-V|--verbose]</b></dt> 
<dd>be verbose</dd>
</dl>
<p>Performance options:</p>
<dl> 
<dt><b>[-n|--nocache]</b></dt> 
<dd>disable caching</dd> 
<dt><b>[-c|--cachelimit </b><i>VALUE</i><b>]</b></dt> 
<dd>set cache limit. Default: <b>20</b>, maximum: <b>200</b>.</dd>
</dl>
<p>Processing options:</p>
<p>Shortcut for anonymization presets:</p> <dl> 
 
<dd><b>--anonymize-standard</b> (default)</dd> 
 
<dd><b>--anonymize-careful</b></dd> 
 
<dd><b>--anonymize-paranoid</b></dd>
</dl> <p>Supported methods <b>[--anonymize-method </b><i>METHOD</i><b>]</b>:</p>
<dl> 
<dt><b>anonymize</b></dt> 
<dd>reliable anonymization, keep as much type information as possible</dd> 
<dt><b>zeroize</b></dt> 
<dd>simple zeroizing according to given masks, probably loose type information</dd> 
<dt><b>keep-type-asn-cc</b> special reliable anonymization, keep type &amp;</dt> 
<dd>Autonomous System Number and CountryCode. LP Available presets (shortcut names) [--anonymize-preset <i>PRESET-NAME</i>]:</dd> 
<dt><b>anonymize-standard</b> (<b>as</b>):</dt> 
<dd>mask-ipv6= 56 mask-ipv4=24 mask-eui64=40 mask-mac=24 mask-autoadjust=yes method=anonymize</dd> 
<dt><b>anonymize-careful</b> (<b>ac</b>):</dt> 
<dd>mask-ipv6= 48 mask-ipv4=20 mask-eui64=24 mask-mac=24 mask-autoadjust=yes method=anonymize</dd> 
<dt><b>anonymize-paranoid</b> (<b>ap</b>):</dt> 
<dd>mask-ipv6= 40 mask-ipv4=16 mask-eui64= 0 mask-mac=24 mask-autoadjust=no method=anonymize</dd> 
<dt><b>zeroize-standard</b> (<b>zs</b>):</dt> 
<dd>mask-ipv6= 56 mask-ipv4=24 mask-eui64=40 mask-mac=24 mask-autoadjust=yes method=zeroize</dd> 
<dt><b>zeroize-careful</b> (<b>zc</b>):</dt> 
<dd>mask-ipv6= 48 mask-ipv4=20 mask-eui64=24 mask-mac=24 mask-autoadjust=yes method=zeroize</dd> 
<dt><b>zeroize-paranoid</b> (<b>zp</b>):</dt> 
<dd>mask-ipv6= 40 mask-ipv4=16 mask-eui64= 0 mask-mac=24 mask-autoadjust=no method=zeroize</dd> 
<dt><b>keep-type-asn-cc</b> (<b>kp</b>):</dt> 
<dd>mask-ipv6= 56 mask-ipv4=24 mask-eui64=40 mask-mac=24 mask-autoadjust=yes method=keep-type-asn-cc</dd>
</dl>
<p>Custom control:</p>
<dl> 
<dt><b>--mask-ipv4</b> <i>BITS</i></dt> 
<dd>mask IPv4 address [0-32] (even if occurs in IPv6 address)</dd> 
<dt><b>--mask-ipv6</b> <i>BITS</i></dt> 
<dd>mask IPv6 prefix [0-64] (only applied to related address types)</dd> 
<dt><b>--mask-eui64</b> <i>BITS</i></dt> 
<dd>mask EUI-64 address or IPv6 interface identifier [0-64]</dd> 
<dt><b>--mask-mac</b> <i>BITS</i></dt> 
<dd>mask MAC address [0-48]</dd> 
<dt><b>--mask-autoadjust yes|no</b></dt> 
<dd>autoadjust mask to keep type/vendor information regardless of less given mask</dd>
</dl> <h2>EXAMPLES</h2>
<p>Original lines (stdin):</p>
<p>207.46.98.53 - - [01/Jan/2007:00:01:15 +0100] &quot;GET /Linux+IPv6-HOWTO/x1112.html HTTP/1.0&quot; 200 6162 &quot;-&quot; &quot;msnbot/1.0 (+http://search.msn.com/msnbot.htm)&quot; 253 6334</p>
<p>2002:52b6:6b01:1:216:17ff:fe01:2345 - - [10/Jan/2007:15:04:28 +0100] &quot;GET /favicon.ico HTTP/1.1&quot; 200 4710 &quot;http://www.bieringer.de/linux/IPv6/&quot; &quot;Mozilla/5.0 (X11; U; Linux i686; en-US; rv:1.8.0.9) Gecko/20061219 Fedora/1.5.0.9-1.fc6 Firefox/1.5.0.9 pango-text&quot; 413 5005</p>
<p>Modified lines (stdout):</p>
<p>207.46.98.0 - - [01/Jan/2007:00:01:15 +0100] &quot;GET /Linux+IPv6-HOWTO/x1112.html HTTP/1.0&quot; 200 6162 &quot;-&quot; &quot;msnbot/1.0 (+http://search.msn.com/msnbot.htm)&quot; 253 6334</p>
<p>2002:52b6:6b00:0:216:17ff:fe00:0 - - [10/Jan/2007:15:04:28 +0100] &quot;GET /favicon.ico HTTP/1.1&quot; 200 4710 &quot;http://www.bieringer.de/linux/IPv6/&quot; &quot;Mozilla/5.0 (X11; U; Linux i686; en-US; rv:1.8.0.9) Gecko/20061219 Fedora/1.5.0.9-1.fc6 Firefox/1.5.0.9 pango-text&quot; 413 5005</p>

<p>Anonymization method: keep-type-asn-cc</p>
<p>echo &quot;1.2.3.4&quot; | ./ipv6loganon --anonymize-preset keep-type-asn-cc 246.24.59.65</p>
<p>echo &quot;2001:a60:1400:1201:221:70ff:fe01:2345&quot; | ./ipv6loganon --anonymize-preset keep-type-asn-cc a909:16fa:9092:23ff:a909:4291:4022:1708</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ipv6calc/">ipv6calc</a>(8), ipv6logstat(8)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs via GitHub: <a href="https://github.com/pbiering/ipv6calc/issues"> <br/> https://github.com/pbiering/ipv6calc/issues</a></p>
<p>Homepage: <a href="http://www.deepspace6.net/projects/ipv6calc.html">http://www.deepspace6.net/projects/ipv6calc.html</a></p> <h2>LICENSE</h2>
<p>GPLv2</p> <h2>AUTHORS</h2>
<p>Peter Bieringer &lt;pb@bieringer.de&gt;</p>
