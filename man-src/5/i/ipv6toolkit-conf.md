---
title: "ipv6toolkit.conf(5)"
name: "ipv6toolkit-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ipv6toolkit-conf/"
description: "ipv6toolkit.conf – Configuration file for the SI6 Networks' IPv6 address monitoring daemon (ipv6mon)"
---

<p>ipv6toolkit.conf – Configuration file for the SI6 Networks' IPv6 address monitoring daemon (ipv6mon)</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ipv6toolkit.conf</code></pre><h2>DESCRIPTION</h2>
<p>This file controls the operation of the <b>SI6 Networks' IPv6 Toolkit</b> . It allows the system administrator to configure parameters such as:</p>
<table> <tr> <td></td> <td>+ Location of the IEEE OUI database</td> </tr>
</table>
<p>The configuration file follows the following general format:</p>
 <pre>  # Comments
  Variable1=Value1  # Comments
  Variable2=Value2
  </pre> <p>The following configuration options are currently supported:</p>
<dl> 
<dt><b>OUI-Database</b></dt> 
<dd>This variable specifies the location of the IEEE OUI database. If left unspecified, the IEEE OUI databased is expected to be found &quot;/usr/share/oui.txt&quot;. This is a stripped down version of the IEEE OUI list available at &lt;http://standards.ieee.org/develop/regauth/oui/oui.txt&gt;. The tool is able to process the raw file available from the IEEE site (hence the included oui.txt file can be overwritten with a freshly downloaded copy without any additional processing).  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following is a sample <i>ipv6toolkit.conf</i> file.</p>

<pre># SI6 Networks IPv6 Toolkit Configuration File
OUI-Database=/usr/share/ipv6toolkit/oui.txt</pre>
 <h2>SEE ALSO</h2>
<p><b>ipv6toolkit</b>(7)</p>
 <h2>AUTHOR</h2>
<p>The <b>SI6 Networks' IPv6 Toolkit</b> and the corresponding manual pages were produced by Fernando Gont &lt;fgont@si6networks.com&gt; for SI6 Networks &lt;http://www.si6networks.com&gt;.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
