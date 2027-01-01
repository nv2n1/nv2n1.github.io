---

title: "fusioninventory-netinventory(1)"
name: "fusioninventory-netinventory"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fusioninventory-netinventory/"
description: "fusioninventory-netinventory – Standalone network inventory"
---

<p>fusioninventory-netinventory – Standalone network inventory</p> <h2>SYNOPSIS</h2>
<p>fusioninventory-netinventory [options] [--host &lt;host&gt;|--file &lt;file&gt;]</p><pre><code>  Options:
    --host &lt;HOST&gt;          target host
    --port &lt;PORT[,PORT2]&gt;  SNMP port (161)
    --protocol &lt;PROT[,P2]&gt; SNMP protocol/domain (udp/ipv4)
    --file &lt;FILE&gt;          snmpwalk output file
    --community &lt;STRING&gt;   community string (public)
    --credentials &lt;STRING&gt; SNMP credentials (version:1,community:public)
    --timeout &lt;TIME&gt;       SNMP timeout, in seconds (15)
    --type &lt;TYPE&gt;          force device type
    --threads &lt;COUNT&gt;      number of inventory threads (1)
    --control              output control messages
    --debug                debug output
    -h --help              print this message and exit
    --version              print the task version and exit</code></pre><h2>DESCRIPTION</h2>
<p><i>fusioninventory-netinventory</i> can be used to run a network inventory task without a GLPI server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--host</b> <i>HOST</i></dt> 
<dd>Run an online inventory against given host. Multiple usage allowed, for multiple hosts.</dd> 
<dt><b>--port</b> <i>PORT[,PORT2]</i></dt> 
<dd>List of ports to try, defaults to: 161 <p>Set it to 161,16100 to first try on default port and then on 16100.</p> </dd> 
<dt><b>--protocol</b> <i>PROTOCOL[,PROTOCOL2]</i></dt> 
<dd>List of protocols to try, defaults to: udp/ipv4 <p>Possible values are: udp/ipv4,udp/ipv6,tcp/ipv4,tcp/ipv6</p> </dd> 
<dt><b>--file</b> <i>FILE</i></dt> 
<dd>Run an offline inventory against snmpwalk output, stored in given file. Multiple usage allowed, for multiple files.</dd> 
<dt><b>--communty</b> <i>STRING</i></dt> 
<dd>Use given string as SNMP community (assume SNMPv1)</dd> 
<dt><b>--credentials</b> <i>STRING</i></dt> 
<dd>Use given string as SNMP credentials specification. This specification is a comma-separated list of key:value authentication parameters, such as:</dd>
</dl> <ul> <li>version:2c,community:public</li> <li>version:3,username:admin,authprotocol:sha,authpassword:s3cr3t</li> <li>etc.</li>
</ul> 
<dl> 
<dt><b>--timeout</b> <i>TIME</i></dt> 
<dd>Set SNMP timeout, in seconds.</dd> 
<dt><b>--type</b> <i>TYPE</i></dt> 
<dd>Force device type, instead of relying on automatic identification. Currently allowed types:</dd>
</dl> <ul> <li>COMPUTER</li> <li>NETWORKING</li> <li>PRINTER</li> <li>STORAGE</li> <li>POWER</li> <li>PHONE</li>
</ul> 
<dl> 
<dt><b>--threads</b> <i>count</i></dt> 
<dd>Use given number of inventory threads.</dd> 
<dt><b>--control</b></dt> 
<dd>Output server-agent control messages, in addition to inventory result itself.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn the debug mode on. Multiple usage allowed, for additional verbosity.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run an inventory against a network device, using SNMP version 2c authentication:</p>

<pre>    $&gt; fusioninventory-netinventory --host 192.168.0.1 \
    --credentials version:2c,community:public
</pre>
<p>Run an inventory against a network device, using SNMP version 3 authentication and forcing its type:</p>

<pre>    $&gt; fusioninventory-netinventory --host my.device --type NETWORKING \
    --credentials version:3,username:admin,authprotocol:sha,authpassword:s3cr3t
</pre>
