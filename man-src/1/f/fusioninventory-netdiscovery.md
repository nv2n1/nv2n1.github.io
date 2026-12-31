---

title: "fusioninventory-netdiscovery(1)"
name: "fusioninventory-netdiscovery"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fusioninventory-netdiscovery/"
description: "fusioninventory-netdiscovery – Standalone network discovery"
---

<p>fusioninventory-netdiscovery – Standalone network discovery</p> <h2>SYNOPSIS</h2>
<p>fusioninventory-netdiscovery [options] --first &lt;address&gt; --last &lt;address&gt;</p><pre><code>  Options:
    --first &lt;ADDRESS&gt;      IP range first address
    --last &lt;ADDRESS&gt;       IP range last address
    --port &lt;PORT[,PORT2]&gt;  SNMP port (161)
    --protocol &lt;PROT[,P2]&gt; SNMP protocol/domain (udp/ipv4)
    --community &lt;STRING&gt;   SNMP community string (public)
    --credentials &lt;STRING&gt; SNMP credentials (version:1,community:public)
    --timeout &lt;TIME        SNMP timeout, in seconds (1)
    --entity &lt;ENTITY&gt;      GLPI entity
    --threads &lt;COUNT&gt;      number of discovery threads (1)
    --control              output control messages
    -i --inventory         chain with netinventory task for discovered devices
    -s --save &lt;FOLDER&gt;     base folder where to save discovery and inventory xmls
                            - netdiscovery xmls will go in &lt;FOLDER&gt;/netdiscovery
                            - netinventory xmls will go in &lt;FOLDER&gt;/netinventory
    --debug                debug output
    -h --help              print this message and exit
    --version              print the task version and exit</code></pre><h2>DESCRIPTION</h2>
<p><i>fusioninventory-netdiscovery</i> can be used to run a network discovery task without a GLPI server.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--first</b> <i>ADDRESS</i></dt> 
<dd>Set the first IP address of the network range to scan.</dd> 
<dt><b>--last</b> <i>ADDRESS</i></dt> 
<dd>Set the last IP address of the network range to scan.</dd> 
<dt><b>--port</b> <i>PORT[,PORT2]</i></dt> 
<dd>List of ports to try, defaults to: 161 <p>Set it to 161,16100 to first try on default port and then on 16100.</p> </dd> 
<dt><b>--protocol</b> <i>PROTOCOL[,PROTOCOL2]</i></dt> 
<dd>List of protocols to try, defaults to: udp/ipv4 <p>Possible values are: udp/ipv4,udp/ipv6,tcp/ipv4,tcp/ipv6</p> </dd> 
<dt><b>--community</b> <i>STRING</i></dt> 
<dd>Use given string as SNMP community (assume SNMPv1).</dd> 
<dt><b>--credentials</b> <i>STRING</i></dt> 
<dd>Use given string as SNMP credentials specification. This specification is a comma-separated list of key:value authentication parameters, such as:</dd>
</dl> <ul> <li>version:2c,community:public</li> <li>version:3,username:admin,authprotocol:sha,authpassword:s3cr3t</li> <li>etc.</li>
</ul> 
<dl> 
<dt><b>--timeout</b> <i>TIME</i></dt> 
<dd>Set SNMP timeout, in seconds.</dd> 
<dt><b>--entity</b> <i>ENTITY</i></dt> 
<dd>Set GLPI entity.</dd> 
<dt><b>--threads</b> <i>COUNT</i></dt> 
<dd>Use given number of inventory threads.</dd> 
<dt><b>--control</b></dt> 
<dd>Output server-agent control messages, in addition to inventory result itself.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn the debug mode on. Multiple usage allowed, for additional verbosity.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run a discovery against a network range, using SNMP version 1:</p>

<pre>    $&gt; fusioninventory-netdiscovery --first 192.168.0.1 --last 192.168.0.254 \
    --community public
</pre>
<p>Run a discovery against a network range, using multiple SNMP credentials:</p>

<pre>    $&gt; fusioninventory-netdiscovery --first 192.168.0.1 --last 192.168.0.254 \
    --credentials version:2c,community:public \
    --credentials version:3,username:admin,authprotocol:sha,authpassword:s3cr3t
</pre>
