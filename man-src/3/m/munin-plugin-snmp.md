---
title: "Munin::Plugin::SNMP(3)"
name: "munin-plugin-snmp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-munin-plugin-snmp/"
description: "Munin::Plugin::SNMP – Net::SNMP subclass for Munin plugins"
---

<p>Munin::Plugin::SNMP – Net::SNMP subclass for Munin plugins</p> <h2>SYNOPSIS</h2>
<pre><code>The Munin::Plugin::SNMP module extends Net::SNMP with methods useful for Munin plugins.</code></pre><h2>SNMP CONFIGURATION</h2>
<p>SNMP plugins (that use this module) share a common configuration interface implemented in the function <b>session()</b>. Please see the documentation for that function for complete instructions and examples on how to configure SNMP. The documentation is located there to ensure that it is up to date and matches the code.</p> <h2>DEBUGGING</h2>
<p>Additional debugging messages can be enabled by setting $Munin::Plugin::SNMP::DEBUG, $Munin::Plugin::DEBUG, or by exporting the &quot;MUNIN_DEBUG&quot; environment variable before running the plugin (by passing the &quot;--pidebug&quot; option to &quot;munin-run&quot;, for instance).</p> <h2>METHODS</h2> <h3><b>config_session()</b> - Decode environment to get the needed plugin configuration parameters</h3>
<pre>  ($host, $port, $version, $tail) = Munin::Plugin::SNMP-&gt;config_session();
</pre>
<p>This is a convenience function for the &quot;config&quot; part of the plugin - it decodes the environment/plugin name to retrieve the information needed in the configuration phase. It returns a 4 tuple consisting of:</p>
<dl> 
<dt>1) the host name</dt> 
 
<dt>2) the UDP port to use</dt> 
 
<dt>3) the SNMP version to use (3 for version 3, 2 for version 1 or 2c)</dt> 
 
<dt>4) the tail of the plugin name: whatever is left of the plugin name after &quot;snmp_&lt;host&gt;_&quot;.</dt> 

</dl>
<p>The tail can be interesting for the &quot;fetch&quot; part of the plugin as well.</p> <h3>session([optional Net::SNMP options]) - create new Munin::Plugin::SNMP object</h3>
<pre>  $session = Munin::Plugin::SNMP-&gt;session();
</pre>
<p>This method overrides the Net::SNMP constructor to get the connection information from the plugin name and/or environment. Please note that no error string is returned. The function handles errors internally - giving a error message and calling die. Calling die is the right thing to do.</p>
<p>The host name is taken from the plugin symlink, which must be on the form &quot;snmp[v3]_&lt;hostname&gt;_&lt;plugin_name&gt;[_args]&quot;.</p>
<p>The &quot;v3&quot; form is taken to mean that SNMPv3 is to be used. It is also a name trick providing a separate &quot;namespace&quot; for devices that use SNMPv3 so it can be configured separately in munin/plugin-conf.d/ files. E.g.:</p>

<pre>  [snmp_*]
     env.version 2
     env.community public
  [snmpv3_*]
     env.v3username snmpoperator
     env.v3authpassword s3cr1tpa55w0rd
</pre>
<p>See below for how to configure for each different case. The first case above shows Munin's default configuration.</p>
<p>NOTE: munin-node-configure does not yet utilize the &quot;v3&quot; thing.</p>
<p>The following environment variables are consulted:</p>
<dl> 
<dt>&quot;env.host&quot;</dt> 
<dd>If the plugin name (symlink) does not contain the host name this is used as the host name to connect to. <p>The host name must be specified, but is usually specified in the plugin name. If the hostname somehow does not resolve in DNS (or the hosts file) it is possible to do this:</p>  <pre>  [snmp_*]
     env.version 2c
     env.community floppa
  [snmp_switch1.langfeldt.net]
     env.host 192.168.2.45
  [snmp_switch2.langfeldt.net]
     env.host 192.168.2.46
    </pre> </dd> 
<dt>&quot;env.port&quot;</dt> 
<dd>The port to connect to. Default 161.</dd> 
<dt>&quot;env.timeout&quot;</dt> 
<dd>The timeout in seconds to use. Default 5.</dd> 
<dt>&quot;env.domain&quot;</dt> 
<dd>The Transport Domain to use for exchanging SNMP messages. The default is UDP/IPv4. Possible values: 'udp', 'udp4', 'udp/ipv4'; 'udp6', 'udp/ipv6'; 'tcp', 'tcp4', 'tcp/ipv4'; 'tcp6', 'tcp/ipv6'.</dd> 
<dt>&quot;env.version&quot;</dt> 
<dd>The SNMP version to use for the connection. One of 1, 2, 3, snmpv1, snmpv2c or snmpv3. SNMP v2 is better as it supports bulk operations. Therefore 2 is the default in &quot;Munin::Plugin::SNMP&quot;. If your device supports v3 that may be even better as it supports proper security - but the encryption may slow things down. <p>Security is handled differently for versions 1/2c and 3. See below.</p> </dd> 
<dt>SNMP 1/2c authentication</dt> 
 
<dt>&quot;env.community&quot;</dt> 
<dd>The community name for version 1 and 2c agents. The default is 'public'. If this works your device is probably very insecure and needs a security checkup.</dd> 
<dt>SNMP 3 authentication</dt> 
<dd>SNMP v3 has three security levels. Lowest is &quot;noAuthNoPriv&quot;, which provides neither authentication nor encryption. If a username and &quot;authpassword&quot; are given it goes up to &quot;authNoPriv&quot;, and the connection is authenticated. If &quot;privpassword&quot; is given the security level becomes &quot;authPriv&quot; - the connection is authenticated and encrypted. <p><b>Note</b>: Encryption can slow down slow or heavily loaded network devices. For most uses &quot;authNoPriv&quot; will be secure enough -- the password is sent over the network encrypted in any case.</p> <p>&quot;Munin::Plugin::SNMP&quot; does not support ContextEngineIDs and such for authentication/privacy. If you see the need and know how it should be done please send patches!</p> <p>For further reading on SNMP v3 security models please consult RFC3414 and the documentation for Net::SNMP.</p> <p>If version is set to 3 or snmpv3 the following variables are used to define authentication:</p> </dd>
</dl> <dl> 
<dt>&quot;env.v3username&quot;</dt> 
<dd>Username. There is no default.</dd> 
<dt>&quot;env.v3authpassword&quot;</dt> 
<dd>Authentication password. Optional when encryption is also enabled, in which case defaults to the privacy password (&quot;env.v3privpassword&quot;). The password is sent encrypted (one way hash) over the network.</dd> 
<dt>&quot;env.v3authprotocol&quot;</dt> 
<dd>Authentication protocol. One of 'md5' or 'sha' (HMAC-MD5-96, RFC1321 and SHA-1/HMAC-SHA-96, NIST FIPS PIB 180, RFC2264). The default is 'md5'.</dd> 
<dt>&quot;env.v3privpassword&quot;</dt> 
<dd>Privacy password to enable encryption. An empty ('') password is considered as no password and will not enable encryption. <p>Privacy requires a v3privprotocol as well as a v3authprotocol and a v3authpassword, but all of these are defaulted (to 'des', 'md5', and the v3privpassword value, respectively) and may therefore be left unspecified.</p> </dd> 
<dt>&quot;env.v3privprotocol&quot;</dt> 
<dd>If the v3privpassword is set this setting controls what kind of encryption is used to achieve privacy in the session. Only the very weak 'des' encryption method is supported officially. The default is 'des'. <p>The implementing perl module (Net::SNMP) also supports '3des' (CBC-3DES-EDE aka Triple-DES, NIST FIPS 46-3) as specified in IETF draft-reeder-snmpv3-usm-3desede. Whether or not this works with any particular device, we do not know.</p> </dd>
</dl>  <h3><b>get_hash()</b> - retrieve a table as a hash of hashes</h3>
<pre>  $result = $session-&gt;get_hash(
                         [-callback        =&gt; sub {},]     # non-blocking
                         [-delay           =&gt; $seconds,]   # non-blocking
                         [-contextengineid =&gt; $engine_id,] # v3
                         [-contextname     =&gt; $name,]      # v3
                         -baseoid          =&gt; $oid,
                         -cols             =&gt; \%columns
                     );
</pre>
<p>This method transforms the -baseoid and -cols to a array of -columns and calls get_entries() with all the other arguments. It then transforms the data into a hash of hashes in the following manner:</p>
<p>The keys of the main hash are the last element(s) of the OIDs, after $oid and the matching keys from %columns are removed. The values are hashes with keys corresponding to the values of %columns hash and values from the subtables corresponding to the keys of %columns.</p>
<p>For this to work, all the keys of &quot;-cols&quot; must have the same number of elements. Also, don't try to specify a next-to-next-to-leaf-node baseoid, the principle it breaks both &quot;get_entries&quot; and the logic in &quot;get_hash&quot;.</p>
<p>If (all) the OIDs are unavailable a defined but empty hashref is returned.</p>
<p>Example:</p>

<pre>  $session-&gt;get_hash(
               -baseoid =&gt; '1.3.6.1.2.1.2.2.1', # IF-MIB
               -cols    =&gt; {
                            1 =&gt; 'index',
                            2 =&gt; 'descr',
                            4 =&gt; 'mtu',
                           }
            );
</pre>
<p>given the following SNMP table:</p>

<pre>  IF-MIB::ifIndex.1 = INTEGER: 1
  IF-MIB::ifIndex.2 = INTEGER: 2
  IF-MIB::ifDescr.1 = STRING: lo0
  IF-MIB::ifDescr.2 = STRING: lna0
  IF-MIB::ifType.1 = INTEGER: softwareLoopback(24)
  IF-MIB::ifType.2 = INTEGER: ethernetCsmacd(6)
  IF-MIB::ifMtu.1 = INTEGER: 32768
  IF-MIB::ifMtu.2 = INTEGER: 1500
  ...
</pre>
<p>will return a hash like this:</p>

<pre>  '1' =&gt; {
          'index' =&gt; '1',
          'mtu' =&gt; '32768',
          'descr' =&gt; 'lo0'
         },
  '2' =&gt; {
          'index' =&gt; '2',
          'descr' =&gt; 'lna0',
          'mtu' =&gt; '1500'
         }
</pre> <h3><b>get_single()</b> - Retrieve a single value by OID</h3>
<pre>  $uptime = $session-&gt;get_single(&quot;1.3.6.1.2.1.1.3.0&quot;) || 'U';
</pre>
<p>If the call fails to get a value the above call sets $uptime to 'U' which Munin interprets as &quot;Undefined&quot; and handles accordingly.</p>
<p>If you stop to think about it you should probably use get_hash() (it gets too much, but is good for arrays) or get_entries() - it gets exactly what you want, so you mus</p> <h3><b>get_by_regex()</b> - Retrieve table of values filtered by regex applied to the value</h3>
<p>This example shows the usage for a netstat plugin.</p>

<pre>  my $tcpConnState = &quot;1.3.6.1.2.1.6.13.1.1.&quot;;
  my $connections = $session-&gt;get_by_regex($tcpConnState, &quot;[1-9]&quot;);
</pre>
<p>It gets all OIDs based at $tcpConnState and only returns the ones that contain a number in the value.</p> <h2>TODO</h2>
<p>Lots.</p> <h2>BUGS</h2>
<p>Ilmari wrote: get_hash() doesn't handle tables with sparse indices.</p>
<p>Nicolai Langfeldt: Actually I think it does.</p> <h2>SEE ALSO</h2>
<p>Net::SNMP</p> <h2>AUTHOR</h2>
<p>Dagfinn Ilmari Mannsåker, Nicolai Langfeldt Rune Nordbøe Skillingstad added timeout support.</p> <h2>COPYRIGHT/License.</h2>
<p>Copyright (c) 2004-2009 Dagfinn Ilmari Mannsåker and Nicolai Langfeldt.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 dated June, 1991.</p>
