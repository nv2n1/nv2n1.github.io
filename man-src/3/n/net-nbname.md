---
title: "Net::NBName(3)"
name: "net-nbname"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-nbname/"
description: "Net::NBName – NetBIOS Name Service Requests"
---

<p>Net::NBName – NetBIOS Name Service Requests</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::NBName;
  my $nb = Net::NBName-&gt;new;
  # a unicast node status request
  my $ns = $nb-&gt;node_status("10.0.0.1");
  if ($ns) {
      print $ns-&gt;as_string;
  }
  # a unicast name query request
  my $nq = $nb-&gt;name_query("10.0.1.80", "SPARK", 0x00);
  if ($nq) {
      print $nq-&gt;as_string;
  }
  # a broadcast name query request
  my $nq = $nb-&gt;name_query(undef, "SPARK", 0x00);
  if ($nq) {
      print $nq-&gt;as_string;
  }</code></pre><h2>DESCRIPTION</h2>
<p>Net::NBName is a class that allows you to perform simple NetBIOS Name Service Requests in your Perl code. It performs these NetBIOS operations over TCP/IP using Perl's built-in socket support.</p>
<p>I've currently implemented two NBNS requests: the node status request and the name query request.</p>
<dl> 
<dt>NetBIOS Node Status Request</dt> 
<dd>This allows you to determine the registered NetBIOS names for a specified remote host. <p>The decoded response is returned as a &quot;Net::NBName::NodeStatus&quot; object.</p>  <pre>    querying 192.168.0.10 for node status...
    SPARK          &lt;20&gt; UNIQUE M-node Registered Active
    SPARK          &lt;00&gt; UNIQUE M-node Registered Active
    PLAYGROUND     &lt;00&gt; GROUP  M-node Registered Active
    PLAYGROUND     &lt;1C&gt; GROUP  M-node Registered Active
    PLAYGROUND     &lt;1B&gt; UNIQUE M-node Registered Active
    PLAYGROUND     &lt;1E&gt; GROUP  M-node Registered Active
    SPARK          &lt;03&gt; UNIQUE M-node Registered Active
    PLAYGROUND     &lt;1D&gt; UNIQUE M-node Registered Active
    ..__MSBROWSE__.&lt;01&gt; GROUP  M-node Registered Active
    MAC Address = 00-1C-2B-3A-49-58
    </pre> </dd> 
<dt>NetBIOS Name Query Request</dt> 
<dd>This allows you to resolve a name to an IP address using NetBIOS Name Resolution. These requests can either be unicast (e.g. if you are querying an NBNS server) or broadcast on the local subnet. <p>In either case, the decoded response is returned as an &quot;Net::NBName::NameQuery&quot; object.</p>  <pre>    querying 192.168.0.10 for playground&lt;00&gt;...
    255.255.255.255 GROUP  B-node
    ttl = 0 (default is 300000)
    RA set, this was an NBNS server
    broadcasting for playground&lt;1C&gt;...
    192.168.0.10    GROUP  B-node
    ttl = 0 (default is 300000)
    RA set, this was an NBNS server
    broadcasting for spark&lt;20&gt;...
    192.168.0.10    UNIQUE H-node
    ttl = 0 (default is 300000)
    RA set, this was an NBNS server
    </pre> </dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>$nb = Net::NBName-&gt;new</dt> 
<dd>Creates a new &quot;Net::NBName&quot; object. This can be used to perform NetBIOS Name Service requests.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ns = $nb-&gt;node_status( $host [, $timeout] )</dt> 
<dd>This will query the host for its node status. The response will be returned as a &quot;Net::NBName::NodeStatus&quot; object. <p>If no response is received from the host, the method will return undef.</p> <p>You can also optionally specify the timeout in seconds for the node status request. The timeout defaults to .25 seconds.</p> </dd> 
<dt>$nq = $nb-&gt;name_query( $host, $name, $suffix [, $flags [, $timeout] ] )</dt> 
<dd>This will query the host for the specified name. The response will be returned as a &quot;Net::NBName::NameQuery&quot; object. <p>If $host is undef, then a broadcast name query will be performed; otherwise, a unicast name query will be performed.</p> <p>Broadcast name queries can sometimes receive multiple responses. Only the first positive response will be decoded and returned as a &quot;Net::NBName::NameQuery&quot; object.</p> <p>If no response is received or a negative name query response is received, the method will return undef.</p> <p>You can override the flags in the NetBIOS name request, if you *really* want to. See the notes on Hacking Name Query Flags.</p> <p>You can also optionally specify the timeout in seconds for the name query request. It defaults to .25 seconds for unicast name queries and 1 second for broadcast name queries.</p> </dd>
</dl> <h2>EXAMPLES</h2> <h3>Querying NetBIOS Names</h3>
<p>You can use this example to query for a NetBIOS name. If you specify a host, it will perform a unicast query; if you don't specify a host, it will perform a broadcast query. I've used the shorthand of specifying the name as &lt;name&gt;#&lt;suffix&gt; where the suffix should be in hex.</p>
<p>&quot;namequery.pl spark#0&quot;</p>
<p>&quot;namequery.pl spark#20 192.168.0.10&quot;</p>

<pre>    use strict;
    use Net::NBName;
    my $nb = Net::NBName-&gt;new;
    my $param = shift;
    my $host = shift;
    if ($param =~ /^([\w-]+)\#(\w{1,2})$/) {
        my $name = $1;
        my $suffix = hex $2;
        my $nq;
        if (defined($host) &amp;&amp; $host =~ /\d+\.\d+\.\d+\.\d+/) {
            printf &quot;querying %s for %s&lt;%02X&gt;...\n&quot;, $host, $name, $suffix;
            $nq = $nb-&gt;name_query($host, $name, $suffix);
        } else {
            printf &quot;broadcasting for %s&lt;%02X&gt;...\n&quot;, $name, $suffix;
            $nq = $nb-&gt;name_query(undef, $name, $suffix);
        }
        if ($nq) {
            print $nq-&gt;as_string;
        }
    } else {
        die &quot;expected: &lt;name&gt;#&lt;suffix&gt; [&lt;host&gt;]\n&quot;;
    }
</pre> <h3>Querying Remote Name Table</h3>
<p>This example emulates the windows nbtstat -A command. By specifying the ip address of the remote host, you can check its NetBIOS Name Table.</p>
<p>&quot;nodestat.pl 192.168.0.10&quot;</p>

<pre>    use Net::NBName;
    my $nb = Net::NBName-&gt;new;
    my $host = shift;
    if (defined($host) &amp;&amp; $host =~ /\d+\.\d+\.\d+\.\d+/) {
        my $ns = $nb-&gt;node_status($host);
        if ($ns) {
            print $ns-&gt;as_string;
        } else {
            print &quot;no response\n&quot;;
        }
    } else {
        die &quot;expected: &lt;host&gt;\n&quot;;
    }
</pre> <h3>Scanning for NetBIOS hosts</h3>
<p>This example can be used to scan for NetBIOS hosts on a subnet. It uses Net::Netmask to parse the subnet parameter and enumerate the hosts in that subnet.</p>
<p>&quot;nodescan.pl 192.168.0.0/24&quot;</p>

<pre>    use Net::NBName;
    use Net::Netmask;
    $mask = shift or die &quot;expected: &lt;subnet&gt;\n&quot;;
    $nb = Net::NBName-&gt;new;
    $subnet = Net::Netmask-&gt;new2($mask);
    for $ip ($subnet-&gt;enumerate) {
        print &quot;$ip &quot;;
        $ns = $nb-&gt;node_status($ip);
        if ($ns) {
            for my $rr ($ns-&gt;names) {
                if ($rr-&gt;suffix == 0 &amp;&amp; $rr-&gt;G eq &quot;GROUP&quot;) {
                    $domain = $rr-&gt;name;
                }
                if ($rr-&gt;suffix == 3 &amp;&amp; $rr-&gt;G eq &quot;UNIQUE&quot;) {
                    $user = $rr-&gt;name;
                }
                if ($rr-&gt;suffix == 0 &amp;&amp; $rr-&gt;G eq &quot;UNIQUE&quot;) {
                    $machine = $rr-&gt;name unless $rr-&gt;name =~ /^IS~/;
                }
            }
            $mac_address = $ns-&gt;mac_address;
            print &quot;$mac_address $domain\\$machine $user&quot;;
        }
        print &quot;\n&quot;;
    }
</pre> <h2>NOTES</h2> <h3>Microsoft's WINS Server Implementation</h3>
<p>When performing name queries, you should note that when Microsoft implemented their NBNS Name Server (Microsoft WINS Server) they mapped group names to the single IP address 255.255.255.255 (the limited broadcast address). In order to support <i>real</i> group names, Microsoft modified WINS to provide support for special groups. These groups appear differently in WINS. For example, the Domain Controllers (0x1C) group appears as &quot;Domain Name&quot; instead of &quot;Group&quot;.</p>
<p>The complete set of WINS mapping types is:</p>

<pre>    Unique
    Group
    Domain Name
    Internet group
    Multihomed
</pre>
<p>Unique and Group map to a single IP address. Domain Name, Internet group, and Multihomed are special groups that can include up to 25 IP addresses.</p> <h3>Hacking Name Query Flags</h3>
<p>NetBIOS Name Service Requests have a number of flags associated with them. These are set to sensible defaults by the code when sending node status and name query requests.</p>
<p>However, it is possible to override these settings by calling the name_query method of a &quot;Net::NBName&quot; object with a fourth parameter:</p>

<pre>    $nb-&gt;name_query( $host, $name, $suffix, $flags );
</pre>
<p>For a unicast name query, the flags default to 0x0100 which sets the RD (recursion desired) flag. For a broadcast name query, the flags default to 0x0010 which sets the B (broadcast) flag.</p>
<p>Experimentation gave the following results:</p>
<ul> <li>If B is set, the remote name table will be used. There will be no response if the queried name is not present.</li> <li>If B is not set and the host is an NBNS server, the NBNS server will be used before the remote name table and you will get a negative response if the name is not present; if the host is not an NBNS server, you will get no response if the name is not present.</li>
</ul> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2003, 2004 James Macfarlane. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
