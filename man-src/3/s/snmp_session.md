---
title: "SNMP_Session(3)"
name: "snmp_session"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp_session/"
description: "SNMP_Session – SNMPv1/v2 Protocol Handling"
---

<p>SNMP_Session – SNMPv1/v2 Protocol Handling</p> <h2>SYNOPSIS</h2>
<pre><code>    use SNMP_Session;
    $session = SNMP_Session-&gt;open ($host, $community, $port)
        or die "couldn't open SNMP session to $host";
    if ($session-&gt;get_request_response ($oid1, $oid2, ...)) {
        ($bindings) = $session-&gt;decode_get_response ($session-&gt;{pdu_buffer});
        while ($bindings ne '') {
            ($binding,$bindings) = decode_sequence ($bindings);
            ($oid,$value) = decode_by_template ($binding, "%O%@");
            print pretty_print ($oid)," =&gt; ", pretty_print ($value), "\n";
        }
    } else {
        die "No response from agent on $host";
    }</code></pre><h2>VARIABLES</h2>
<p>The &quot;default_...&quot; variables all specify default values that are used for &quot;SNMP_Session&quot; objects when no other value is specified. These values can be overridden on a per-session basis, for example by passing additional arguments to the constructor.</p> <h3>$default_max_repetitions - default value for &quot;maxRepetitions&quot;.</h3>
<p>This specifies how many table rows are requested in &quot;getBulk&quot; requests. Used when walking tables using &quot;getBulk&quot; (only available in SNMPv2(c) and later). If this is too small, then a table walk will need unnecessarily many request/response exchanges. If it is too big, the agent may compute many variables after the end of the table. It is recommended to set this explicitly for each table walk by using map_table_4().</p> <h3>$default_avoid_negative_request_ids - default value for &quot;avoid_negative_request_ids&quot;.</h3>
<p>Set this to non-zero if you have agents that have trouble with negative request IDs, and don't forget to complain to your agent vendor. According to the spec (RFC 1905), the request-id is an &quot;Integer32&quot;, i.e. its range is from -(2^31) to (2^31)-1. However, some agents erroneously encode the response ID as an unsigned, which prevents this code from matching such responses to requests.</p> <h3>$default_use_16bit_request_ids - default value for &quot;use_16bit_request_ids&quot;.</h3>
<p>Set this to non-zero if you have agents that use 16bit request IDs, and don't forget to complain to your agent vendor.</p> <h3>$errmsg - error message from last failed operation.</h3>
<p>When they encounter errors, the routines in this module will generally return &quot;undef&quot;) and leave an informative error message in $errmsg).</p> <h3>$suppress_warnings - whether warnings should be suppressed.</h3>
<p>If this variable is zero, as is the default, this code will output informative error messages whenever it encounters an error. Set this to a non-zero value if you want to suppress these messages. In any case, the last error message can be found in $errmsg.</p> <h2>METHODS in package SNMP_Session</h2>
<p>The abstract class &quot;SNMP_Session&quot; defines objects that can be used to communicate with SNMP entities. It has methods to send requests to and receive responses from an agent.</p>
<p>Two instantiable subclasses are defined: &quot;SNMPv1_Session&quot; implements SNMPv1 (RFC 1157) functionality &quot;SNMPv2c_Session&quot; implements community-based SNMPv2 (RFC 3410-3417).</p> <h3><b>open()</b> - create an SNMP session object</h3>
<pre>    $session = SNMP_Session-&gt;open
      ($host, $community, $port,
       $max_pdu_len, $local_port, $max_repetitions,
       $local_host, $ipv4only);
</pre>
<p>The calling and return conventions are identical to SNMPv1_Session::open().</p> <h3><b>timeout()</b> - return timeout value.</h3>
<p>Initial timeout, in seconds, to wait for a response PDU after a request is sent. Note that when a request is retried, the timeout is increased by <b>backoff</b> (see below). The standard value is 2.0 (seconds).</p> <h3><b>retries()</b> - number of attempts to get a reply.</h3>
<p>Maximum number of attempts to get a reply for an SNMP request. If no response is received after <b>timeout</b> seconds, the request is resent and a new response awaited with a longer timeout, see the documentation on <b>backoff</b> below. The <b>retries</b> value should be at least 1, because the first attempt counts, too (the name &quot;retries&quot; is confusing, sorry for that).</p> <h3><b>backoff()</b> - backoff factor.for timeout on successive retries.</h3>
<p>Default backoff factor for &quot;SNMP_Session&quot; objects. This factor is used to increase the TIMEOUT every time an SNMP request is retried. The standard value is 1.0, which means the same timeout is used for all attempts.</p> <h3><b>set_timeout()</b> - set initial timeout for session</h3> <h3><b>set_retries()</b> - set maximum number of attempts for session</h3> <h3><b>set_backoff()</b> - set backoff factor for session</h3>
<p>Example usage:</p>

<pre>    $session-&gt;set_backoff (1.5);
</pre> <h3>...<b>_request_response()</b> - Send some request and receive response.</h3>
<p>Encodes a specific SNMP request, sends it to the destination address of the session, and waits for a matching response. If such a response is received, this function will return the size of the response, which is necessarily greater than zero.</p>
<p>An undefined value is returned if some error happens during encoding or sending, or if no matching response is received after the wait/retry schedule is exhausted. See the documentation on the timeout(), retries(), and backoff() methods on how the wait/retry logic works.</p> <h3><b>get_request_response()</b> - Send &quot;get&quot; request and receive response.</h3> <h3><b>getnext_request_response()</b> - Send &quot;get-next&quot; request and receive response.</h3>
<pre>    $result = $session-&gt;get_request_response (@encoded_oids);
    $result = $session-&gt;getnext_request_response (@encoded_oids);
</pre> <h3><b>set_request_response()</b> - Send &quot;set&quot; request and receive response.</h3>
<pre>    $result = $session-&gt;set_request_response (@encoded_pair_list);
</pre>
<p>This method takes its arguments in a different form; they are a list of pairs - references to two-element arrays - which respresent the variables to be set and the intended values, e.g.</p>

<pre>    ([$encoded_oid_0, $encoded_value_0],
     [$encoded_oid_1, $encoded_value_1],
     [$encoded_oid_2, $encoded_value_2], ...)
</pre> <h3><b>trap_request_send()</b> - send SNMPv1 Trap.</h3>
<pre>    $result = $session-&gt;trap_request_send ($ent, $gent, $gen, $spec, $dt, @pairs);
</pre> <h3><b>v2_trap_request_send()</b> - send SNMPv2 Trap.</h3>
<pre>    $result = $session-&gt;v2_trap_request_send ($trap_oid, $dt, @pairs);
</pre> <h3><b>map_table()</b> - traverse an SNMP table.</h3>
<pre>    $result = $session-&gt;map_table ([$col0, $col1, ...], $mapfn);
</pre>
<p>This will call the provided function (&amp;$mapfn) once for each row of the table defined by the column OIDs $col0, $col1... If the session can handle SNMPv2 operations, &quot;get-bulk&quot; will be used to traverse the table. Otherwise, &quot;get-next&quot; will be used.</p>
<p>If the first argument is a list of <i>n</i> columns, the mapping function will be called with <i>n+1</i> arguments. The first argument will be the row index, i.e. the list of sub-IDs that was appended to the provided column OIDs for this row. Note that the row index will be represented as a string, using dot-separated numerical OID notation.</p>
<p>The remaining arguments to the mapping function will be the values of each column at the current index. It is possible that the table has &quot;holes&quot;, i.e. that for a given row index, not all columns have a value. For columns with no value at the current row index, &quot;undef&quot; will be passed to the mapping function.</p>
<p>If an error is encountered at any point during the table traversal, this method will return undef and leave an error message in $errmsg (which is also written out unless $suppress_warnings is non-zero).</p>
<p>Otherwise, the function will return the number of rows traversed, i.e. the number of times that the mapping function has been called.</p> <h3><b>map_table_4()</b> - traverse an SNMP table with more control.</h3> <h3><b>map_table_start_end()</b> - traverse an SNMP table with lower/upper index limits.</h3>
<pre>    $result = $session-&gt;map_table_start_end ($columns, $mapfn,
        $start, $end, $max_repetition);
</pre>
<p>Similar to map_table_4(), except that the start and end index can be specified.</p> <h3><b>receive_trap_1()</b> - receive message on trap socket.</h3>
<p>This method waits until a message is received on the trap socket. If successful, it returns two values: the message that was received, and the address of the sender as a &quot;sockaddr&quot; structure. This address can be passed to getnameinfo() to convert it to readable output.</p>
<p>This method doesn't check whether the message actually encodes a trap or anything else - the caller should use decode_trap_request() to find out.</p> <h3><b>receive_trap()</b> - receive message on trap socket (deprecated version).</h3>
<p>This function is identical to receive_trap_1(), except that it returns the sender address as three (formerly two) separate values: The host IP address, the port, and (since version 1.14) the address family. If you use this, please consider moving to receive_trap_1(), because it is easier to process the sender address in sockaddr format, in particular in a world where IPv4 and IPv6 coexist.</p> <h3><b>decode_trap_request()</b></h3>
<pre>    ($community, $ent, $agent, $gen, $spec, $dt, $bindings)
      = $session-&gt;decode_trap_request ($trap);
</pre>
<p>Given a message such as one returned as the first return value from receive_trap_1() or receive_trap(), try to decode it as some notification PDU. The code can handle SNMPv1 and SNMPv2 traps as well as SNMPv2 INFORMs, although it fails to distinguish traps from informs, which makes it hard to handle informs correctly (they should be acknowledged).</p>
<p>The $ent, $agent, $gen, $spec, and $dt values will only be defined for SNMPv1 traps. For SNMPv2 traps and informs, some of this information will be encoded as bindings.</p> <h2>METHODS in package SNMPv1_Session</h2> <h3><b>open()</b> - create an SNMPv1 session object</h3>
<pre>    $session = SNMPv1_Session-&gt;open
      ($host, $community, $port,
       $max_pdu_len, $local_port, $max_repetitions,
       $local_host, $ipv4only);
</pre>
<p>Note that all arguments except for $host are optional. The $host can be specified either as a hostname or as a numeric address. Numeric IPv6 addresses must be enclosed in square brackets []</p>
<p>$community defaults to &quot;public&quot;.</p>
<p>$port defaults to 161, the standard UDP port to send SNMP requests to.</p>
<p>$max_pdu_len defaults to 8000.</p>
<p>$local_port can be specified if a specific local port is desired, for example because of firewall rules for the response packets. If none is specified, the operating system will choose a random port.</p>
<p>$max_repetitions is the maximum number of repetitions requested in &quot;get-bulk&quot; requests. It is only relevant in SNMPv2(c) and later.</p>
<p>$local_host can be used to specify a specific address/interface. It is useful on hosts that have multiple addresses if a specific address should be used, for example because of firewall rules.</p>
<p>If $ipv4only is either not present or non-zero, then an IPv4-only socket will be used. This is also the case if the system only supports IPv4. Otherwise, an IPv6 socket is created. IPv6 sockets support both IPv6 and IPv4 requests and responses.</p> <h3><b>open_trap_session()</b> - create a session for receiving SNMP traps.</h3>
<pre>    $session = open_trap_session ($port, $ipv4only);
</pre>
<p>$port defaults to 162, the standard UDP port that SNMP notifications are sent to.</p>
<p>If $ipv4only is either not present or non-zero, then an IPv4-only socket will be used. This is also the case if the system only supports IPv4. Otherwise, an IPv6 socket is created. IPv6 sockets can receive messages over both IPv6 and IPv4.</p> <h2>METHODS in package SNMPv2c_Session</h2> <h3><b>open()</b> - create an SNMPv2(c) session object</h3>
<pre>    $session = SNMPv2c_Session-&gt;open
      ($host, $community, $port,
       $max_pdu_len, $local_port, $max_repetitions,
       $local_host, $ipv4only);
</pre>
<p>The calling and return conventions are identical to SNMPv1_Session::open(), except that this returns a session object that supports SNMPv2 operations.</p> <h2>EXAMPLES</h2>
<p>The basic usage of these routines works like this:</p>

<pre> use BER;
 use SNMP_Session;
 
 # Set $host to the name of the host whose SNMP agent you want
 # to talk to.  Set $community to the community name under
 # which you want to talk to the agent. Set port to the UDP
 # port on which the agent listens (usually 161).
 
 $session = SNMP_Session-&gt;open ($host, $community, $port)
     or die &quot;couldn't open SNMP session to $host&quot;;
 
 # Set $oid1, $oid2... to the BER-encoded OIDs of the MIB
 # variables you want to get.
 
 if ($session-&gt;get_request_response ($oid1, $oid2, ...)) {
     ($bindings) = $session-&gt;decode_get_response ($session-&gt;{pdu_buffer});
 
     while ($bindings ne '') {
        ($binding,$bindings) = decode_sequence ($bindings);
        ($oid,$value) = decode_by_template ($binding, &quot;%O%@&quot;);
        print pretty_print ($oid),&quot; =&gt; &quot;, pretty_print ($value), &quot;\n&quot;;
     }
 } else {
     die &quot;No response from agent on $host&quot;;
 }
</pre> <h3>Encoding OIDs</h3>
<p>In order to BER-encode OIDs, you can use the function <b>BER::encode_oid</b>. It takes (a vector of) numeric subids as an argument. For example,</p>

<pre> use BER;
 encode_oid (1, 3, 6, 1, 2, 1, 1, 1, 0)
</pre>
<p>will return the BER-encoded OID for the <b>sysDescr.0</b> (1.3.6.1.2.1.1.1.0) instance of MIB-2.</p> <h3>Decoding the results</h3>
<p>When get_request_response() returns success, you must decode the response PDU from the remote agent. The function decode_get_response() can be used to do this. It takes a &quot;get-response&quot; PDU, checks its syntax and returns the <i>bindings</i> part of the PDU. This is where the remote agent actually returns the values of the variables in your query.</p>
<p>You should iterate over the individual bindings in this <i>bindings</i> part and extract the value for each variable. In the example above, the returned bindings are simply printed using the BER::pretty_print() function.</p>
<p>For better readability of the OIDs, you can also use the following idiom, where the %pretty_oids hash maps BER-encoded numerical OIDs to symbolic OIDs. Note that this simple-minded mapping only works for response OIDs that exactly match known OIDs, so it's unsuitable for table walking (where the response OIDs include an additional row index).</p>

<pre> %ugly_oids = qw(sysDescr.0     1.3.6.1.2.1.1.1.0
                sysContact.0    1.3.6.1.2.1.1.4.0);
 foreach (keys %ugly_oids) {
     $ugly_oids{$_} = encode_oid (split (/\./, $ugly_oids{$_}));
     $pretty_oids{$ugly_oids{$_}} = $_;
 }
 ...
 if ($session-&gt;get_request_response ($ugly_oids{'sysDescr.0'},
                                    $ugly_oids{'sysContact.0'})) {
     ($bindings) = $session-&gt;decode_get_response ($session-&gt;{pdu_buffer});
     while ($bindings ne '') {
        ($binding,$bindings) = decode_sequence ($bindings);
        ($oid,$value) = decode_by_template ($binding, &quot;%O%@&quot;);
        print $pretty_oids{$oid},&quot; =&gt; &quot;,
              pretty_print ($value), &quot;\n&quot;;
     }
 } ...
</pre> <h3>Set Requests</h3>
<p>Set requests are generated much like &quot;get&quot; or &quot;getNext&quot; requests are, with the exception that you have to specify not just OIDs, but also the values the variables should be set to. Every binding is passed as a reference to a two-element array, the first element being the encoded OID and the second one the encoded value. See the &quot;test/set-test.pl&quot; script for an example, in particular the subroutine &quot;snmpset&quot;.</p> <h3>Walking Tables</h3>
<p>Beginning with version 0.57 of &quot;SNMP_Session.pm&quot;, there is API support for walking tables. The map_table() method can be used for this as follows:</p>

<pre> sub walk_function ($$$) {
   my ($index, $val1, $val3) = @_;
   ...
 }
 
 ...
 $columns = [$base_oid1, $base_oid3];
 $n_rows = $session-&gt;map_table ($columns, \&amp;walk_function);
</pre>
<p>The <i>columns</i> argument must be a reference to a list of OIDs for table columns sharing the same index. The method will traverse the table and call the <i>walk_function</i> for each row. The arguments for these calls will be:</p>
<dl> 
<dt>1. the <i>row index</i> as a partial OID in dotted notation, e.g. 1.3, or 10.0.1.34.</dt> 
 
<dt>2. the values of the requested table columns in that row, in BER-encoded form. If you want to use the standard pretty_print() subroutine to decode the values, you can use the following idiom:</dt> 
<dd> <pre>  grep (defined $_ &amp;&amp; ($_=pretty_print $_), ($val1, $val3));
    </pre> </dd>
</dl> <h3>Walking Tables With &quot;get-bulk&quot;</h3>
<p>Since version 0.67, &quot;SNMP_Session&quot; uses a different &quot;get_table&quot; implementation for &quot;SNMPv2c_Session&quot;s. This version uses the ``powerful &quot;get-bulk&quot; operator'' to retrieve many table rows with each request. In general, this will make table walking much faster under SNMPv2c, especially when round-trip times to the agent are long.</p>
<p>There is one difficulty, however: With &quot;get-bulk&quot;, a management application can specify the maximum number of rows to return in a single response. &quot;SNMP_Session.pm&quot; provides a new function, &quot;map_table_4&quot;, in which this &quot;maxRepetitions&quot; value can be specified explicitly.</p>
<p>For maximum efficiency, it should be set to a value that is one greater than the number of rows in the table. If it is smaller, then map_table() will use more request/response cycles than necessary; if it is bigger, the agent will have to compute variable bindings beyond the end of the table (which map_table() will throw away).</p>
<p>Of course it is usually impossible to know the size of the table in advance. If you don't specify &quot;maxRepetitions&quot; when walking a table, then map_table() will use a per-session default (&quot;$session-&gt;default_max_repetitions&quot;). The default value for this default is 12.</p>
<p>If you walk a table multiple times, and the size of the table is relatively stable, you should use the return value of map_table() (which is the number of rows it has encountered) to compute the next value of &quot;maxRepetitions&quot;. Remember to add one so that map_table() notices when the table is finished!</p>
<p>Note that for really big tables, this doesn't make a big difference, since the table won't fit in a single response packet anyway.</p> <h3>Sending Traps</h3>
<p>To send a trap, you have to open an SNMP session to the trap receiver. Usually this is a process listening to UDP port 162 on a network management station. Then you can use the trap_request_send() method to encode and send SNMPv1 traps. There is no way to find out whether the trap was actually received at the management station - SNMP traps are fundamentally unreliable.</p>
<p>When constructing an SNMPv1 trap, you must provide</p>
<ul> <li>the &quot;enterprise&quot; Object Identifier for the entity that generates the trap</li> <li>your IP address</li> <li>the generic trap type</li> <li>the specific trap type</li> <li>the &quot;sysUpTime&quot; at the time of trap generation</li> <li>a sequence (may be empty) of variable bindings further describing the trap.</li>
</ul>
<p>For SNMPv2 traps, you need:</p>
<ul> <li>the trap's OID</li> <li>the &quot;sysUpTime&quot; at the time of trap generation</li> <li>the bindings list as above</li>
</ul>
<p>For SNMPv2 traps, the uptime and trap OID are encoded as bindings which are added to the front of the other bindings you provide.</p>
<p>Here is a short example:</p>

<pre> my $trap_receiver = &quot;netman.noc&quot;;
 my $trap_community = &quot;SNMP_Traps&quot;;
 my $trap_session = $version eq '1'
     ? SNMP_Session-&gt;open ($trap_receiver, $trap_community, 162)
     : SNMPv2c_Session-&gt;open ($trap_receiver, $trap_community, 162);
 my $myIpAddress = ...;
 my $start_time = time;
 
 ...
 
 sub link_down_trap ($$) {
   my ($if_index, $version) = @_;
   my $genericTrap = 2;         # linkDown
   my $specificTrap = 0;
   my @ifIndexOID = ( 1,3,6,1,2,1,2,2,1,1 );
   my $upTime = int ((time - $start_time) * 100.0);
   my @myOID = ( 1,3,6,1,4,1,2946,0,8,15 );
 
   warn &quot;Sending trap failed&quot;
     unless ($version eq '1')
        ? $trap_session-&gt;trap_request_send (encode_oid (@myOID),
                                            encode_ip_address ($myIpAddress),
                                            encode_int ($genericTrap),
                                            encode_int ($specificTrap),
                                            encode_timeticks ($upTime),
                                            [encode_oid (@ifIndex_OID,$if_index),
                                             encode_int ($if_index)],
                                            [encode_oid (@ifDescr_OID,$if_index),
                                             encode_string (&quot;foo&quot;)])
            : $trap_session-&gt;v2_trap_request_send (\@linkDown_OID, $upTime,
                                                   [encode_oid (@ifIndex_OID,$if_index),
                                                    encode_int ($if_index)],
                                                   [encode_oid (@ifDescr_OID,$if_index),
                                                    encode_string (&quot;foo&quot;)]);
 }
</pre> <h3>Receiving Traps</h3>
<p>Since version 0.60, &quot;SNMP_Session.pm&quot; supports the receipt and decoding of SNMPv1 trap requests. Since version 0.75, SNMPv2 Trap PDUs are also recognized.</p>
<p>To receive traps, you have to create a special SNMP session that passively listens on the SNMP trap transport address, usually on UDP port 162. Then you can receive traps - actually, SNMPv1 traps, SNMPv2 traps, and SNMPv2 informs, using the receive_trap_1() method and decode them using decode_trap_request(). The <i>enterprise</i>, <i>agent</i>, <i>generic</i>, <i>specific</i> and <i>sysUptime</i> return values are only defined for SNMPv1 traps. In SNMPv2 traps and informs, the equivalent information is contained in the bindings.</p>

<pre> my $trap_session = SNMPv1_Session-&gt;open_trap_session (162, 0)
   or die &quot;cannot open trap session&quot;;
 my ($trap, $sender_sockaddr) = $trap_session-&gt;receive_trap_1 ()
   or die &quot;cannot receive trap&quot;;
 my ($community, $enterprise, $agent,
     $generic, $specific, $sysUptime, $bindings)
   = $trap_session-&gt;decode_trap_request ($trap)
     or die &quot;cannot decode trap received&quot;
 ...
 my ($binding, $oid, $value);
 while ($bindings ne '') {
     ($binding,$bindings) = decode_sequence ($bindings);
     ($oid, $value) = decode_by_template ($binding, &quot;%O%@&quot;);
     print BER::pretty_oid ($oid),&quot; =&gt; &quot;,pretty_print ($value),&quot;\n&quot;;
 }
</pre> <h2>AUTHORS</h2>
<p>Created by: Simon Leinen &lt;simon.leinen@switch.ch&gt;</p>
<p>Contributions and fixes by:</p>
<dl> 
<dt>Matthew Trunnell &lt;matter@media.mit.edu&gt;</dt> 
 
<dt>Tobias Oetiker &lt;tobi@oetiker.ch&gt;</dt> 
 
<dt>Heine Peters &lt;peters@dkrz.de&gt;</dt> 
 
<dt>Daniel L. Needles &lt;dan_needles@INS.COM&gt;</dt> 
 
<dt>Mike Mitchell &lt;mcm@unx.sas.com&gt;</dt> 
 
<dt>Clinton Wong &lt;clintdw@netcom.com&gt;</dt> 
 
<dt>Alan Nichols &lt;Alan.Nichols@Ebay.Sun.COM&gt;</dt> 
 
<dt>Mike McCauley &lt;mikem@open.com.au&gt;</dt> 
 
<dt>Andrew W. Elble &lt;elble@icculus.nsg.nwu.edu&gt;</dt> 
 
<dt>Brett T Warden &lt;wardenb@eluminant.com&gt;: pretty &quot;UInteger32&quot;</dt> 
 
<dt>Michael Deegan &lt;michael@cnspc18.murdoch.edu.au&gt;</dt> 
 
<dt>Sergio Macedo &lt;macedo@tmp.com.br&gt;</dt> 
 
<dt>Jakob Ilves (/IlvJa) &lt;jakob.ilves@oracle.com&gt;: PDU capture</dt> 
 
<dt>Valerio Bontempi &lt;v.bontempi@inwind.it&gt;: IPv6 support</dt> 
 
<dt>Lorenzo Colitti &lt;lorenzo@colitti.com&gt;: IPv6 support</dt> 
 
<dt>Philippe Simonet &lt;Philippe.Simonet@swisscom.com&gt;: Export &quot;avoid...&quot;</dt> 
 
<dt>Luc Pauwels &lt;Luc.Pauwels@xalasys.com&gt;: &quot;use_16bit_request_ids&quot;</dt> 
 
<dt>Andrew Cornford-Matheson &lt;andrew.matheson@corenetworks.com&gt;: inform</dt> 
 
<dt>Gerry Dalton &lt;gerry.dalton@consolidated.com&gt;: &quot;strict subs&quot; bug</dt> 
 
<dt>Mike Fischer &lt;mlf2@tampabay.rr.com&gt;: pass MSG_DONTWAIT to recv()</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995-2009, Simon Leinen.</p>
<p>This program is free software; you can redistribute it under the &quot;Artistic License 2.0&quot; included in this distribution (file &quot;Artistic&quot;).</p>
