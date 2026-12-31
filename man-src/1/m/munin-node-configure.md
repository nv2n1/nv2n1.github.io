---

title: "munin-node-configure(1)"
name: "munin-node-configure"
section: "1"
letter: "m"
url: "/docs/linux/man/1-munin-node-configure/"
description: "munin-node-configure – View and modify which plugins are enabled."
---

<p>munin-node-configure – View and modify which plugins are enabled.</p> <h2>SYNOPSIS</h2>
<pre><code>  munin-node-configure [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>munin-node-configure</b> reports which plugins are enabled on the current node, and suggest changes to this list.</p>
<p>By default this program shows which plugins are activated on the system.</p>
<p>If you specify &quot;--suggest&quot;, it will present a table of plugins that will probably work (according to the plugins' autoconf command).</p>
<p>If you specify &quot;--snmp&quot;, followed by a list of hosts, it will present a table of SNMP plugins that they support.</p>
<p>If you additionally specify &quot;--shell&quot;, shell commands to install those same plugins will be printed. These can be reviewed or piped directly into a shell to install the plugins.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show this help page.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version information.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debug information on the operations of &quot;munin-node-configure&quot;. This can be very verbose. <p>All debugging output is printed to STDOUT, and each line is prefixed with '#'. Only errors are printed to STDERR.</p> </dd> 
<dt><b>--pidebug</b></dt> 
<dd>Plugin debug. Sets the environment variable MUNIN_DEBUG to 1 so that plugins may enable debugging.</dd> 
<dt><b>--config &lt;file&gt;</b></dt> 
<dd>Override configuration file [/etc/munin/munin-node.conf]</dd> 
<dt><b>--servicedir &lt;dir&gt;</b></dt> 
<dd>Override plugin directory [/etc/munin/plugins/]</dd> 
<dt><b>--sconfdir &lt;dir&gt;</b></dt> 
<dd>Override plugin configuration directory [/etc/munin/plugin-conf.d/]</dd> 
<dt><b>--libdir &lt;dir&gt;</b></dt> 
<dd>Override plugin library [/usr/share/munin/plugins/]</dd> 
<dt><b>--suggest</b></dt> 
<dd>Suggest plugins that might be added or removed, instead of those that are currently enabled.</dd>
</dl> <h3>OUTPUT OPTIONS</h3>
<p>By default, &quot;munin-node-configure&quot; will print out a table summarising the results.</p>
<dl> 
<dt><b>--shell</b></dt> 
<dd>Instead of a table, print shell commands to install the new plugin suggestions. <p>This implies &quot;--suggest&quot;, unless &quot;--snmp&quot; was also enabled. By default, it will not attempt to remove any plugins.</p> </dd> 
<dt><b>--remove-also</b></dt> 
<dd>When &quot;--shell&quot; is enabled, also provide commands to remove plugins that are no longer applicable from the service directory.</dd>
</dl> <h3>PLUGIN SELECTION OPTIONS</h3>
<dl> 
<dt><b>--families &lt;family,...&gt;</b></dt> 
<dd>Override the list of families that will be used (auto, manual, contrib, snmpauto). Multiple families can be specified as a comma-separated list, by repeating the &quot;--families&quot; option, or as a combination of the two. <p>When listing installed plugins, the default families are 'auto', 'manual' and 'contrib'. Only 'auto' plugins are checked for suggestions. SNMP probing is only performed on 'snmpauto' plugins.</p> </dd> 
<dt><b>--newer &lt;version&gt;</b></dt> 
<dd>Only consider plugins added to the Munin core since &lt;version&gt;. This option is useful when upgrading, since it can prevent plugins that have been manually removed from being reinstalled. This only applies to plugins in the 'auto' family.</dd>
</dl> <h3>SNMP Options</h3>
<dl> 
<dt><b>--snmp &lt;host|cidr,...&gt;</b></dt> 
<dd>Probe the SNMP agents on the host or CIDR network (e.g. &quot;192.168.1.0/24&quot;), to see what plugins they support. This may take some time, especially if the many hosts are specified. <p>This option can be specified multiple times, or as a comma-separated list, to include more than one host/CIDR.</p> </dd> 
<dt><b>--snmpversion &lt;ver&gt;</b></dt> 
<dd>The SNMP version (1, 2c or 3) to use. ['2c']</dd> 
<dt><b>--snmpport &lt;port&gt;</b></dt> 
<dd>The SNMP port to use [161]</dd> 
<dt><b>--snmpdomain &lt;domain&gt;</b></dt> 
<dd>The Transport Domain to use for exchanging SNMP messages. The default is UDP/IPv4. Possible values: 'udp', 'udp4', 'udp/ipv4'; 'udp6', 'udp/ipv6'; 'tcp', 'tcp4', 'tcp/ipv4'; 'tcp6', 'tcp/ipv6'.</dd> 
<dt><b>SNMP 1/2c authentication</b></dt> 
<dd>SNMP versions 1 and 2c use a &quot;community string&quot; for authentication. This is a shared password, sent in plaintext over the network.</dd> 
<dt><b>--snmpcommunity &lt;string&gt;</b></dt> 
<dd>The community string for version 1 and 2c agents. ['public'] (If this works your device is probably very insecure and needs a security checkup).</dd> 
<dt><b>SNMP 3 authentication</b></dt> 
<dd>SNMP v3 has three security levels. Lowest is &quot;noAuthNoPriv&quot;, which provides neither authentication nor encryption. If a username and &quot;authpassword&quot; are given it goes up to &quot;authNoPriv&quot;, and the connection is authenticated. If &quot;privpassword&quot; is also given the security level becomes &quot;authPriv&quot;, and the connection is authenticated and encrypted. <p><b>Note</b>: Encryption can slow down slow or heavily loaded network devices. For most uses &quot;authNoPriv&quot; will be secure enough -- the password is sent over the network encrypted in any case.</p> <p>ContextEngineIDs are not (yet) supported.</p> <p>For further reading on SNMP v3 security models please consult RFC3414 and the documentation for Net::SNMP.</p> </dd> 
<dt><b>--snmpusername &lt;name&gt;</b></dt> 
<dd>Username. There is no default.</dd> 
<dt><b>--snmpauthpass &lt;password&gt;</b></dt> 
<dd>Authentication password. Optional when encryption is also enabled, in which case defaults to the privacy password (&quot;--snmpprivpass&quot;).</dd> 
<dt><b>--snmpauthproto &lt;protocol&gt;</b></dt> 
<dd>Authentication protocol. One of 'md5' or 'sha' (HMAC-MD5-96, RFC1321 and SHA-1/HMAC-SHA-96, NIST FIPS PIB 180, RFC2264). ['md5']</dd> 
<dt><b>--snmpprivpass &lt;password&gt;</b></dt> 
<dd>Privacy password to enable encryption. There is no default. An empty ('') password is considered as no password and will not enable encryption. <p>Privacy requires a privprotocol as well as an authprotocol and a authpassword, but all of these are defaulted (to 'des', 'md5', and the privpassword value, respectively) and may therefore be left unspecified.</p> </dd> 
<dt><b>--snmpprivproto &lt;protocol&gt;</b></dt> 
<dd>If the privpassword is set this setting controls what kind of encryption is used to achieve privacy in the session. Only the very weak 'des' encryption method is supported officially. ['des'] <p>munin-node-configure also supports '3des' (CBC-3DES-EDE, aka Triple-DES, NIST FIPS 46-3) as specified in IETF draft-reeder-snmpv3-usm-3desede. Whether or not this works with any particular device, we do not know.</p> </dd>
</dl> <h2>FILES</h2>
<pre>    /etc/munin/munin-node.conf
    /etc/munin/plugin-conf.d/*
    /etc/munin/plugins/*
    /usr/share/munin/plugins/plugins.history
    /usr/share/munin/plugins/*
</pre> <h2>VERSION</h2>
<p>This is munin-node-configure (munin-node) v2.0.76.</p> <h2>AUTHORS</h2>
<p>Jimmy Olsen, Nicolai Langfeldt, Matthew Boyle</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2006 Jimmy Olsen, Nicolai Langfeldt.</p>
<p>Copyright (C) 2009-2010 Matthew Boyle</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>This program is released under the GNU General Public License</p>
