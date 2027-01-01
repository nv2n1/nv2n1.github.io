---
title: "jnettop(8)"
name: "jnettop"
section: "8"
letter: "j"
url: "/docs/linux/man/8-jnettop/"
description: "jnettop – View hosts/ports taking up the most network traffic"
---

<p>jnettop – View hosts/ports taking up the most network traffic</p> <h2>SYNOPSIS</h2>
<pre><code>jnettop [options] [-i interface] [-d filename] [-f filename] [-x rule]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>jnettop</b> command. This manual page is OBSOLETE. Please use jnettop -h as a main source of information about usage.</p>
<p><b>jnettop</b> captures traffic coming across the host it is running on and displays streams sorted by bandwidth they use. Result is a nice listing of communication on network by host and port, how many bytes went through this transport and the bandwidth it is consuming.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>-c, --content-filter</b></dt> 
<dd>disable content filtering</dd> 
<dt><b>-d, --debug filename</b></dt> 
<dd>write debug information into file</dd> 
<dt><b>-f, --config-file filename</b></dt> 
<dd>reads configuration from filename. defaults to ~/.jnettop. an example can be found at /usr/share/doc/jnettop/dot.jnettop.</dd> 
<dt><b>-i, --interface name</b></dt> 
<dd>capture packets on specified interface</dd> 
<dt><b>--local-aggr [none|host|port|host+port]</b></dt> 
<dd>set local aggregation to specified value</dd> 
<dt><b>-n, --no-resolver</b></dt> 
<dd>disable resolving of ip addresses</dd> 
<dt><b>-p, --promiscuous</b></dt> 
<dd>enables promiscuous mode on the sniffed interface</dd> 
<dt><b>--remote-aggr [none|host|port|host+port]</b></dt> 
<dd>set remote aggregation to specified value</dd> 
<dt><b>-s, --select-rule name</b></dt> 
<dd>selects one of the rules defined in .jnettop configuration file (by it's name)</dd> 
<dt><b>-x, --filter rule</b></dt> 
<dd>allows for specification of custom filtering rule. this allows for <b>tcpdump(1)</b> style syntax. don't forget to enclose the filter into quotes when running from a shell.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>Program looks for settings in the file specified by parameter <b>-f</b>, which defaults to ~/.jnettop. Configuration file is an ordinary text file with keywords and their arguments. You HAVE to enclose arguments into double quotes. Available keywords are:</p>
<dl> 
<dt><b>interface &quot;&lt;interface_name&gt;&quot;</b></dt> 
<dd>The <b>interface</b> keyword specifies network interface on which to start listening. Example:</dd>
</dl> <p>interface &quot;eth0&quot;</p> <dl> 
<dt><b>local_aggregation [none|host|port|host+port]</b></dt> 
<dd>The <b>local_aggregation</b> keyword specifies initial active local aggregation. Valid values are <b>none</b>, <b>host</b>, <b>port</b>, and <b>host+port</b>. Example:</dd>
</dl> <p>local_aggregation host</p> <dl> 
<dt><b>promisc [on|off]</b></dt> 
<dd>The <b>promisc</b> keyword specifies, whether jnettop captures packets in promiscuous mode. Example:</dd>
</dl> <p>promisc on</p> <dl> 
<dt><b>remote_aggregation [none|host|port|host+port]</b></dt> 
<dd>The <b>remote_aggregation</b> keyword specifies initial active remote aggregation. Valid values are <b>none</b>, <b>host</b>, <b>port</b>, and <b>host+port</b>. Example:</dd>
</dl> <p>remote_aggregation port</p> <dl> 
<dt><b>resolve [on|off]</b></dt> 
<dd>The <b>resolve</b> keyword specifies, whether resolving is performed on the IP addresses or not.</dd>
</dl> <p>resolve off</p> <dl> 
<dt><b>resolve_rule &quot;&lt;network address&gt;&quot; &quot;&lt;network mask&gt;&quot; [normal|external] (&lt;arguments&gt; ...)</b></dt> 
<dd>The <b>resolve_rule</b> keyword adds one resolver into list of resolvers for specified address. When resolving, jnettop examines all the rules in the order how they were specified in configuration file. If the network address matches specified range, declared resolver is used. Resolver can be <b>normal</b>, which means the standard DNS lookup or <b>external</b>, which executes specified external program to perform resolving. This can be used with bundled jnettop-lookup-nmb script, which looks up IP addresses using <a href="/docs/linux/man/1-nmblookup/">nmblookup</a>(1) tool. If a tool returns empty string or DNS is not found, next rule is examined. If jnettop runs out of rules, than the standard DNS lookup is executed.</dd>
</dl> <p>resolve_rule &quot;192.168.0.0&quot; &quot;255.255.255.0&quot; normal <br/> resolve_rule &quot;192.168.0.0&quot; &quot;255.255.255.0&quot; external &quot;/usr/share/jnettop/jnettop-lookup-nbm&quot;</p> <dl> 
<dt><b>rule &quot;&lt;rule_name&gt;&quot; &quot;&lt;rule_definition&gt;&quot;</b></dt> 
<dd>The <b>rule</b> keyword defines a set of predefined tcpdump(1)-like filters to apply. You can specify various filters as &quot;show me what 192.168.1.32&quot; sends:</dd>
</dl> <p>rule &quot;show 192.168.1.32&quot; &quot;src 192.168.1.32&quot;</p> <dl> 
<dt><b>select_rule &quot;&lt;rule_name&gt;&quot;</b></dt> 
<dd>The <b>select_rule</b> keyword specifies initial active predefined rule. The rule must be defined before this keyword is used. Example:</dd>
</dl> <p>select_rule &quot;show 192.168.1.32&quot;</p> <dl> 
<dt><b>variable &quot;&lt;variable_name&gt;&quot; &quot;&lt;variable_contents&gt;&quot;</b></dt> 
<dd>The <b>variable</b> keyword introduces a string variable for use in future rule definitions. It can be used to shorten rule definitions. Example:</dd>
</dl> <p>variable &quot;intranet&quot; &quot;net 192.168.0.0/16 or 10.0.0.0/8 or 172.16.0.0/12&quot;</p> <dl> 
<dt>For more information, see README file or .jnettop example configuration file included in distribution.</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was originally written by Ari Pollak &lt;ari@debian.org&gt;, for the Debian GNU/Linux system. Small changes were introduced by Jakub Skopal &lt;j@kubs.cz&gt;</p>
