---
title: "collectd-snmp(5)"
name: "collectd-snmp"
section: "5"
letter: "c"
url: "/docs/linux/man/5-collectd-snmp/"
description: "collectd-snmp – Documentation of collectd's \"snmp plugin\""
---

<p>collectd-snmp – Documentation of collectd's &quot;snmp plugin&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  LoadPlugin snmp
  # ...
  &lt;Plugin snmp&gt;
    &lt;Data "powerplus_voltge_input"&gt;
      Table false
      Type "voltage"
      TypeInstance "input_line1"
      Scale 0.1
      Values "SNMPv2-SMI::enterprises.6050.5.4.1.1.2.1"
    &lt;/Data&gt;
    &lt;Data "hr_users"&gt;
      Table false
      Type "users"
      Shift -1
      Values "HOST-RESOURCES-MIB::hrSystemNumUsers.0"
    &lt;/Data&gt;
    &lt;Data "std_traffic"&gt;
      Table true
      Type "if_octets"
      TypeInstanceOID "IF-MIB::ifDescr"
      #FilterOID "IF-MIB::ifOperStatus"
      #FilterValues "1", "2"
      Values "IF-MIB::ifInOctets" "IF-MIB::ifOutOctets"
    &lt;/Data&gt;
    &lt;Data "lancom_stations_total"&gt;
        Type "counter"
        PluginInstance "stations_total"
        Table true
        Count true
        Values "SNMPv2-SMI::enterprises.2356.11.1.3.32.1.10" # SNMPv2-SMI::enterprises.lancom-systems.lcos.lcsStatus.lcsStatusWlan.lcsStatusWlanStationTableTable.lcsStatusWlanStationTableEntry.lcsStatusWlanStationTableEntryState
    &lt;/Data&gt;
    &lt;Data "lancom_stations_connected"&gt;
        Type "counter"
        PluginInstance "stations_connected"
        Table true
        Count true
        Values "SNMPv2-SMI::enterprises.2356.11.1.3.32.1.10" # SNMPv2-SMI::enterprises.lancom-systems.lcos.lcsStatus.lcsStatusWlan.lcsStatusWlanStationTableTable.lcsStatusWlanStationTableEntry.lcsStatusWlanStationTableEntryState
        FilterOID "SNMPv2-SMI::enterprises.2356.11.1.3.32.1.10"
        FilterValues "3" # eConnected
    &lt;/Data&gt;
    &lt;Host "some.switch.mydomain.org"&gt;
      Address "192.168.0.2"
      Version 1
      Community "community_string"
      Collect "std_traffic"
      Interval 120
      Timeout 10
      Retries 1
    &lt;/Host&gt;
    &lt;Host "some.server.mydomain.org"&gt;
      Address "192.168.0.42"
      Version 2
      Community "another_string"
      Collect "std_traffic" "hr_users"
    &lt;/Host&gt;
    &lt;Host "secure.router.mydomain.org"&gt;
      Address "192.168.0.7:165"
      Version 3
      SecurityLevel "authPriv"
      Username "cosmo"
      AuthProtocol "SHA"
      AuthPassphrase "setec_astronomy"
      PrivacyProtocol "AES"
      PrivacyPassphrase "too_many_secrets"
      Collect "std_traffic"
    &lt;/Host&gt;
    &lt;Host "some.ups.mydomain.org"&gt;
      Address "tcp:192.168.0.3"
      Version 1
      Community "more_communities"
      Collect "powerplus_voltge_input"
      Interval 300
      Timeout 5
      Retries 5
    &lt;/Host&gt;
  &lt;/Plugin&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;snmp plugin&quot; queries other hosts using SNMP, the simple network management protocol, and translates the value it receives to collectd's internal format and dispatches them. Depending on the write plugins you have loaded they may be written to disk or submitted to another instance or whatever you configured.</p>
<p>Because querying a host via SNMP may produce a timeout the &quot;complex reads&quot; polling method is used. The ReadThreads parameter in the main configuration influences the number of parallel polling jobs which can be undertaken. If you expect timeouts or some polling to take a long time, you should increase this parameter. Note that other plugins also use the same threads.</p> <h2>CONFIGURATION</h2>
<p>Since the aim of the &quot;snmp plugin&quot; is to provide a generic interface to SNMP, its configuration is not trivial and may take some time.</p>
<p>Since the &quot;Net-SNMP&quot; library is used you can use all the environment variables that are interpreted by that package. See <b><a href="/docs/linux/man/1-snmpcmd/">snmpcmd</a></b>(1) for more details.</p>
<p>There are two types of blocks that can be contained in the &quot;&lt;Plugin snmp&gt;&quot; block: <b>Data</b> and <b>Host</b>:</p> <h3>The <b>Data</b> block</h3>
<p>The <b>Data</b> block defines a list of values or a table of values that are to be queried. The following options can be set:</p>
<dl> 
<dt><b>Type</b> <i>type</i></dt> 
<dd>collectd's type that is to be used, e. g. &quot;if_octets&quot; for interface traffic or &quot;users&quot; for a user count. The types are read from the <b>TypesDB</b> (see <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5)), so you may want to check for which types are defined. See <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5) for a description of the format of this file.</dd> 
<dt><b>Table</b> <i>true|false</i></dt> 
<dd>Define if this is a single list of values or a table of values. The difference is the following: <p>When <b>Table</b> is set to <b>false</b>, the OIDs given to <b>Values</b> (see below) are queried using the &quot;GET&quot; SNMP command (see <b><a href="/docs/linux/man/1-snmpget/">snmpget</a></b>(1)) and transmitted to collectd. <b>One</b> value list is dispatched and, eventually, one file will be written.</p> <p>When <b>Table</b> is set to <b>true</b>, the OIDs given to <b>Values</b>, <b>TypeInstanceOID</b>, <b>PluginInstanceOID</b>, <b>HostOID</b> and <b>FilterOID</b> (see below) are queried using the &quot;GETNEXT&quot; SNMP command until the subtree is left. After all the lists (think: all columns of the table) have been read, either (<b>Count</b> set to <b>false</b>) <b>several</b> value sets will be dispatched and, eventually, several files will be written, or (<b>Count</b> set to <b>true</b>) one single value will be dispatched. If you configure a <b>Type</b> (see above) which needs more than one data source (for example &quot;if_octets&quot; which needs &quot;rx&quot; and &quot;tx&quot;) you will need to specify more than one (two, in the example case) OIDs with the <b>Values</b> option and can't use the <b>Count</b> option. This has nothing to do with the <b>Table</b> setting.</p> <p>For example, if you want to query the number of users on a system, you can use &quot;HOST-RESOURCES-MIB::hrSystemNumUsers.0&quot;. This is one value and belongs to one value list, therefore <b>Table</b> must be set to <b>false</b>. Please note that, in this case, you have to include the sequence number (zero in this case) in the OID.</p> <p>Counter example: If you want to query the interface table provided by the &quot;IF-MIB&quot;, e. g. the bytes transmitted. There are potentially many interfaces, so you will want to set <b>Table</b> to <b>true</b>. Because the &quot;if_octets&quot; type needs two values, received and transmitted bytes, you need to specify two OIDs in the <b>Values</b> setting, in this case likely &quot;IF-MIB::ifHCInOctets&quot; and &quot;IF-MIB::ifHCOutOctets&quot;. But, this is because of the <b>Type</b> setting, not the <b>Table</b> setting.</p> <p>Since the semantic of <b>Instance</b> and <b>Values</b> depends on this setting you need to set it before setting them. Doing vice versa will result in undefined behavior.</p> </dd> 
<dt><b>Plugin</b> <i>Plugin</i></dt> 
<dd>Use <i>Plugin</i> as the plugin name of the values that are dispatched. Defaults to &quot;snmp&quot;.</dd> 
<dt><b>PluginInstance</b> <i>Instance</i></dt> 
<dd>Sets the plugin-instance of the values that are dispatched to <i>Instance</i> value. <p>When <b>Table</b> is set to <i>true</i> and <b>PluginInstanceOID</b> is set then this option has no effect.</p> <p>Defaults to an empty string.</p> </dd> 
<dt><b>TypeInstance</b> <i>Instance</i></dt> 
<dd>Sets the type-instance of the values that are dispatched to <i>Instance</i> value. <p>When <b>Table</b> is set to <i>true</i> and <b>TypeInstanceOID</b> is set then this option has no effect.</p> <p>Defaults to an empty string.</p> </dd> 
<dt><b>TypeInstanceOID</b> <i>OID</i></dt> 
 
<dt><b>PluginInstanceOID</b> <i>OID</i></dt> 
 
<dt><b>HostOID</b> <i>OID</i></dt> 
<dd>If <b>Table</b> is set to <i>true</i>, <i>OID</i> is interpreted as an SNMP-prefix that will return a list of values. Those values are then used as the actual type-instance, plugin-instance or host of dispatched metrics. An example would be the &quot;IF-MIB::ifDescr&quot; subtree. <b><a href="/docs/linux/man/5-variables/">variables</a></b>(5) from the SNMP distribution describes the format of OIDs. When option is set to empty string, then &quot;SUBID&quot; will be used as the value. <p>Prefix may be set for values with use of appropriate <b>TypeInstancePrefix</b>, <b>PluginInstancePrefix</b> and <b>HostPrefix</b> options.</p> <p>When <b>Table</b> is set to <i>false</i> or <b>Count</b> is set to <i>true</i>, these options have no effect.</p> <p>Defaults: When no one of these options is configured explicitly, <b>TypeInstanceOID</b> defaults to an empty string.</p> </dd> 
<dt><b>TypeInstancePrefix</b></dt> 
 
<dt><b>PluginInstancePrefix</b></dt> 
 
<dt><b>HostPrefix</b></dt> 
<dd>These options are intented to be used together with <b>TypeInstanceOID</b>, <b>PluginInstanceOID</b> and <b>HostOID</b> respectively. <p>If set, <i>String</i> is preprended to values received by querying the agent.</p> <p>When <b>Table</b> is set to <i>false</i> or <b>Count</b> is set to <i>true</i>, these options have no effect.</p> <p>The &quot;UPS-MIB&quot; is an example where you need this setting: It has voltages of the inlets, outlets and the battery of an UPS. However, it doesn't provide a descriptive column for these voltages. In this case having 1, 2, ... as instances is not enough, because the inlet voltages and outlet voltages may both have the subids 1, 2, ... You can use this setting to distinguish between the different voltages.</p> </dd> 
<dt><b>Instance</b> <i>Instance</i></dt> 
<dd>Attention: this option exists for backwards compatibility only and will be removed in next major release. Please use <b>TypeInstance</b> / <b>TypeInstanceOID</b> instead. <p>The meaning of this setting depends on whether <b>Table</b> is set to <i>true</i> or <i>false</i>.</p> <p>If <b>Table</b> is set to <i>true</i>, option behaves as <b>TypeInstanceOID</b>. If <b>Table</b> is set to <i>false</i>, option behaves as <b>TypeInstance</b>.</p> <p>Note what <b>Table</b> option must be set before setting <b>Instance</b>.</p> </dd> 
<dt><b>InstancePrefix</b> <i>String</i></dt> 
<dd>Attention: this option exists for backwards compatibility only and will be removed in next major release. Please use <b>TypeInstancePrefix</b> instead.</dd> 
<dt><b>Values</b> <i>OID</i> [<i>OID</i> ...]</dt> 
<dd>Configures the values to be queried from the SNMP host. The meaning slightly changes with the <b>Table</b> setting. <b><a href="/docs/linux/man/5-variables/">variables</a></b>(5) from the SNMP distribution describes the format of OIDs. <p>If <b>Table</b> is set to <i>true</i>, each <i>OID</i> must be the prefix of all the values to query, e. g. &quot;IF-MIB::ifInOctets&quot; for all the counters of incoming traffic. This subtree is walked (using &quot;GETNEXT&quot;) until a value from outside the subtree is returned.</p> <p>If <b>Table</b> is set to <i>false</i>, each <i>OID</i> must be the OID of exactly one value, e. g. &quot;IF-MIB::ifInOctets.3&quot; for the third counter of incoming traffic.</p> </dd> 
<dt><b>Count</b> <i>true|false</i></dt> 
<dd>Instead of dispatching one or multiple values per Table entry containing the <i>OID</i>(s) given in the <b>Values</b> option, just dispatch a single count giving the number of entries that would have been dispatched. This is especially useful when combined with the filtering options (see below) to count the number of entries in a Table matching certain criteria. <p>When <b>Table</b> is set to <i>false</i>, this option has no effect.</p> </dd> 
<dt><b>Scale</b> <i>Value</i></dt> 
<dd>The gauge-values returned by the SNMP-agent are multiplied by <i>Value</i>. This is useful when values are transferred as a fixed point real number. For example, thermometers may transfer <b>243</b> but actually mean <b>24.3</b>, so you can specify a scale value of <b>0.1</b> to correct this. The default value is, of course, <b>1.0</b>. <p>This value is not applied to counter-values.</p> </dd> 
<dt><b>Shift</b> <i>Value</i></dt> 
<dd><i>Value</i> is added to gauge-values returned by the SNMP-agent after they have been multiplied by any <b>Scale</b> value. If, for example, a thermometer returns degrees Kelvin you could specify a shift of <b>273.15</b> here to store values in degrees Celsius. The default value is, of course, <b>0.0</b>. <p>This value is not applied to counter-values.</p> </dd> 
<dt><b>Ignore</b> <i>Value</i> [, <i>Value</i> ...]</dt> 
<dd>The ignore values allows one to ignore TypeInstances based on their name and the patterns specified by the various values you've entered. The match is a glob-type shell matching. <p>When <b>Table</b> is set to <i>false</i> then this option has no effect.</p> </dd> 
<dt><b>InvertMatch</b> <i>true|false(default)</i></dt> 
<dd>The invertmatch value should be use in combination of the Ignore option. It changes the behaviour of the Ignore option, from a blacklist behaviour when InvertMatch is set to false, to a whitelist when specified to true.</dd> 
<dt><b>FilterOID</b> <i>OID</i></dt> 
 
<dt><b>FilterValues</b> <i>Value</i> [, <i>Value</i> ...]</dt> 
 
<dt><b>FilterIgnoreSelected</b> <i>true|false(default)</i></dt> 
<dd>When <b>Table</b> is set to <i>true</i>, these options allow to configure filtering based on MIB values. <p>The <b>FilterOID</b> declares <i>OID</i> to fill table column with values. The <b>FilterValues</b> declares values list to do match. Whether table row will be collected or ignored depends on the <b>FilterIgnoreSelected</b> setting. As with other plugins that use the daemon's ignorelist functionality, a string that starts and ends with a slash is interpreted as a regular expression.</p> <p>If no selection is configured at all, <b>all</b> table rows are selected.</p> <p>When <b>Table</b> is set to <i>false</i> then these options has no effect.</p> <p>See <b>Table</b> and <i>/&quot;IGNORELISTS&quot;</i> for details.</p> </dd>
</dl> <h3>The Host block</h3>
<p>The <b>Host</b> block defines which hosts to query, which SNMP community and version to use and which of the defined <b>Data</b> to query.</p>
<p>The argument passed to the <b>Host</b> block is used as the hostname in the data stored by collectd.</p>
<dl> 
<dt><b>Address</b> <i>IP-Address</i>|<i>Hostname</i></dt> 
<dd>Set the address to connect to. Address may include transport specifier and/or port number.</dd> 
<dt><b>Version</b> <b>1</b>|<b>2</b>|<b>3</b></dt> 
<dd>Set the SNMP version to use. When giving <b>2</b> version &quot;2c&quot; is actually used.</dd> 
<dt><b>Community</b> <i>Community</i></dt> 
<dd>Pass <i>Community</i> to the host. (Ignored for SNMPv3).</dd> 
<dt><b>Username</b> <i>Username</i></dt> 
<dd>Sets the <i>Username</i> to use for SNMPv3 security.</dd> 
<dt><b>SecurityLevel</b> <i>authPriv</i>|<i>authNoPriv</i>|<i>noAuthNoPriv</i></dt> 
<dd>Selects the security level for SNMPv3 security.</dd> 
<dt><b>Context</b> <i>Context</i></dt> 
<dd>Sets the <i>Context</i> for SNMPv3 security.</dd> 
<dt><b>AuthProtocol</b> <i>MD5</i>|<i>SHA</i></dt> 
<dd>Selects the authentication protocol for SNMPv3 security.</dd> 
<dt><b>AuthPassphrase</b> <i>Passphrase</i></dt> 
<dd>Sets the authentication passphrase for SNMPv3 security.</dd> 
<dt><b>PrivacyProtocol</b> <i>AES</i>|<i>DES</i></dt> 
<dd>Selects the privacy (encryption) protocol for SNMPv3 security.</dd> 
<dt><b>PrivacyPassphrase</b> <i>Passphrase</i></dt> 
<dd>Sets the privacy (encryption) passphrase for SNMPv3 security.</dd> 
<dt><b>Collect</b> <i>Data</i> [<i>Data</i> ...]</dt> 
<dd>Defines which values to collect. <i>Data</i> refers to one of the <b>Data</b> block above. Since the config file is read top-down you need to define the data before using it here.</dd> 
<dt><b>Interval</b> <i>Seconds</i></dt> 
<dd>Collect data from this host every <i>Seconds</i> seconds. This option is meant for devices with not much CPU power, e. g. network equipment such as switches, embedded devices, rack monitoring systems and so on. Since the <b>Step</b> of generated RRD files depends on this setting it's wise to select a reasonable value once and never change it.</dd> 
<dt><b>Timeout</b> <i>Seconds</i></dt> 
<dd>How long to wait for a response. The &quot;Net-SNMP&quot; library default is 1 second.</dd> 
<dt><b>Retries</b> <i>Integer</i></dt> 
<dd>The number of times that a query should be retried after the Timeout expires. The &quot;Net-SNMP&quot; library default is 5.</dd> 
<dt><b>BulkSize</b> <i>Integer</i></dt> 
<dd>Configures the size of SNMP bulk transfers. The default is 0, which disables bulk transfers altogether.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/1-snmpget/">snmpget</a></b>(1), <b><a href="/docs/linux/man/1-snmpgetnext/">snmpgetnext</a></b>(1), <b><a href="/docs/linux/man/5-variables/">variables</a></b>(5), <b><a href="/docs/linux/man/7-unix/">unix</a></b>(7)</p> <h2>AUTHORS</h2>
<p>Florian Forster &lt;octo@collectd.org&gt; Michael Pilat &lt;mike@mikepilat.com&gt;</p>
