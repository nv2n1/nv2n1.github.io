---

title: "sdptool(1)"
name: "sdptool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdptool/"
description: "sdptool – control and interrogate SDP servers"
---

<p>sdptool - control and interrogate SDP servers</p> <h2>SYNOPSIS</h2>
<pre><code>sdptool [OPTIONS] [COMMAND
    [PARAMETERS]]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-sdptool/">sdptool</a>(1)</b> provides the interface for performing SDP queries on Bluetooth devices, and administering a local SDP database.</p> <h2>COMMANDS</h2>
<p>The following commands are available. In all cases <b>bdaddr</b> specifies the device to search or browse. If <i>local</i> is used for <b>bdaddr</b>, then the local SDP database is searched.</p>
<p>Services are identified and manipulated with a 4-byte <b>record_handle</b> (NOT the service name). To find a service's <b>record_handle</b>, look for the &quot;Service RecHandle&quot; line in the <b>search</b> or <b>browse</b> results</p> <dl> 
<dt><b>search [--bdaddr bdaddr] [--tree] [--raw] [--xml] service_name</b></dt> 
<dd>Search for services.. <p>Known service names are <b>DID</b>, <b>SP</b>, <b>DUN</b>, <b>LAN</b>, <b>FAX</b>, <b>OPUSH</b>, <b>FTP</b>, <b>HS</b>, <b>HF</b>, <b>HFAG</b>, <b>SAP</b>, <b>NAP</b>, <b>GN</b>, <b>PANU</b>, <b>HCRP</b>, <b>HID</b>, <b>CIP</b>, <b>A2SRC</b>, <b>A2SNK</b>, <b>AVRCT</b>, <b>AVRTG</b>, <b>UDIUE</b>, <b>UDITE</b> and <b>SYNCML</b>.</p> </dd> 
<dt><b>browse [--tree] [--raw] [--xml] [bdaddr]</b></dt> 
<dd>Browse all available services on the device specified by a Bluetooth address as a parameter.</dd> 
<dt><b>records [--tree] [--raw] [--xml] bdaddr</b></dt> 
<dd>Retrieve all possible service records.</dd> 
<dt><b>add [ --handle=N --channel=N ]</b></dt> 
<dd>Add a service to the local SDP database. <p>You can specify a handle for this record using the <b>--handle</b> option.</p> <p>You can specify a channel to add the service on using the <b>--channel</b> option.</p> <p>NOTE: Local adapters configuration will not be updated and this command should be used only for SDP testing.</p> </dd> 
<dt><b>del record_handle</b></dt> 
<dd>Remove a service from the local SDP database. <p>NOTE: Local adapters configuration will not be updated and this command should be used only for SDP testing.</p> </dd> 
<dt><b>get [--tree] [--raw] [--xml] [--bdaddr bdaddr] record_handle</b></dt> 
<dd>Retrieve a service from the local SDP database.</dd> 
<dt><b>setattr record_handle attrib_id attrib_value</b></dt> 
<dd>Set or add an attribute to an SDP record.</dd> 
<dt><b>setseq record_handle attrib_id attrib_values</b></dt> 
<dd>Set or add an attribute sequence to an SDP record.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Displays help on using sdptool.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>$ sdptool browse 00:80:98:24:15:6D
$ sdptool browse local
$ sdptool add DUN
$ sdptool del 0x10000
</pre>
<h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Maxim Krasnyansky &lt;maxk@qualcomm.com&gt;, Edd Dumbill &lt;ejad@debian.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
