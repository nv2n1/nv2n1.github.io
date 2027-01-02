---
title: "Net::DHCP::Packet(3)"
name: "net-dhcp-packet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dhcp-packet/"
description: "Net::DHCP::Packet – Object methods to create a DHCP packet."
---

<p>Net::DHCP::Packet – Object methods to create a DHCP packet.</p> <h2>VERSION</h2>
<p>version 0.696</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::DHCP::Packet;
   my $p = Net::DHCP::Packet-&gt;new(
        'Chaddr' =&gt; '000BCDEF',
        'Xid' =&gt; 0x9F0FD,
        'Ciaddr' =&gt; '0.0.0.0',
        'Siaddr' =&gt; '0.0.0.0',
        'Hops' =&gt; 0);</code></pre><h2>DESCRIPTION</h2>
<p>Represents a DHCP packet as specified in RFC 1533, RFC 2132.</p> <h2>CONSTRUCTOR</h2>
<p>This module only provides basic constructor. For &quot;easy&quot; constructors, you can use the Net::DHCP::Session module.</p>
<dl> 
<dt>new( )</dt> 
 
<dt>new( BUFFER )</dt> 
 
<dt>new( ARG =&gt; VALUE, ARG =&gt; VALUE... )</dt> 
<dd>Creates an &quot;Net::DHCP::Packet&quot; object, which can be used to send or receive DHCP network packets. BOOTP is not supported. <p>Without argument, a default empty packet is created.</p>  <pre>  $packet = Net::DHCP::Packet();
    </pre> <p>A &quot;BUFFER&quot; argument is interpreted as a binary buffer like one provided by the socket &quot;recv()&quot; function. if the packet is malformed, a fatal error is issued.</p>  <pre>   use IO::Socket::INET;
   use Net::DHCP::Packet;
   $sock = IO::Socket::INET-&gt;new(LocalPort =&gt; 67, Proto =&gt; &quot;udp&quot;, Broadcast =&gt; 1)
           or die &quot;socket: $@&quot;;
   while ($sock-&gt;recv($newmsg, 1024)) {
       $packet = Net::DHCP::Packet-&gt;new($newmsg);
       print $packet-&gt;toString();
   }
    </pre> <p>To create a fresh new packet &quot;new()&quot; takes arguments as a key-value pairs :</p>  <pre>   ARGUMENT   FIELD      OCTETS       DESCRIPTION
   --------   -----      ------       -----------
   Op         op            1  Message op code / message type.
                               1 = BOOTREQUEST, 2 = BOOTREPLY
   Htype      htype         1  Hardware address type, see ARP section in &quot;Assigned
                               Numbers&quot; RFC; e.g., '1' = 10mb ethernet.
   Hlen       hlen          1  Hardware address length (e.g.  '6' for 10mb
                               ethernet).
   Hops       hops          1  Client sets to zero, optionally used by relay agents
                               when booting via a relay agent.
   Xid        xid           4  Transaction ID, a random number chosen by the
                               client, used by the client and server to associate
                               messages and responses between a client and a
                               server.
   Secs       secs          2  Filled in by client, seconds elapsed since client
                               began address acquisition or renewal process.
   Flags      flags         2  Flags (see figure 2).
   Ciaddr     ciaddr        4  Client IP address; only filled in if client is in
                               BOUND, RENEW or REBINDING state and can respond
                               to ARP requests.
   Yiaddr     yiaddr        4  'your' (client) IP address.
   Siaddr     siaddr        4  IP address of next server to use in bootstrap;
                               returned in DHCPOFFER, DHCPACK by server.
   Giaddr     giaddr        4  Relay agent IP address, used in booting via a
                               relay agent.
   Chaddr     chaddr       16  Client hardware address.
   Sname      sname        64  Optional server host name, null terminated string.
   File       file        128  Boot file name, null terminated string; &quot;generic&quot;
                               name or null in DHCPDISCOVER, fully qualified
                               directory-path name in DHCPOFFER.
   IsDhcp     isDhcp        4  Controls whether the packet is BOOTP or DHCP.
                               DHCP conatains the &quot;magic cookie&quot; of 4 bytes.
                               0x63 0x82 0x53 0x63.
   DHO_*code                   Optional parameters field.  See the options
                               documents for a list of defined options.
                               See Net::DHCP::Constants.
   Padding    padding       *  Optional padding at the end of the packet
    </pre> <p>See below methods for values and syntax description.</p> <p>Note: DHCP options are created in the same order as key-value pairs.</p> </dd>
</dl> <h2>METHODS</h2> <h3>ATTRIBUTE METHODS</h3>
<dl> 
<dt>comment( [STRING] )</dt> 
<dd>Sets or gets the comment attribute (object meta-data only)</dd> 
<dt>op( [BYTE] )</dt> 
<dd>Sets/gets the <i>BOOTP opcode</i>. <p>Normal values are:</p>  <pre>  BOOTREQUEST()
  BOOTREPLY()
    </pre> </dd> 
<dt>htype( [BYTE] )</dt> 
<dd>Sets/gets the <i>hardware address type</i>. <p>Common value is: &quot;HTYPE_ETHER()&quot; (1) = ethernet</p> </dd> 
<dt>hlen ( [BYTE] )</dt> 
<dd>Sets/gets the <i>hardware address length</i>. Value must be between 0 and 16. <p>For most NIC's, the MAC address has 6 bytes.</p> </dd> 
<dt>hops ( [BYTE] )</dt> 
<dd>Sets/gets the <i>number of hops</i>. <p>This field is incremented by each encountered DHCP relay agent.</p> </dd> 
<dt>xid ( [INTEGER] )</dt> 
<dd>Sets/gets the 32 bits <i>transaction id</i>. <p>This field should be a random value set by the DHCP client.</p> </dd> 
<dt>secs ( [SHORT] )</dt> 
<dd>Sets/gets the 16 bits <i>elapsed boot time</i> in seconds.</dd> 
<dt>flags ( [SHORT] )</dt> 
<dd>Sets/gets the 16 bits <i>flags</i>.  <pre>  0x8000 = Broadcast reply requested.
    </pre> </dd> 
<dt>ciaddr ( [STRING] )</dt> 
<dd>Sets/gets the <i>client IP address</i>. <p>IP address is only accepted as a string like '10.24.50.3'.</p> <p>Note: IP address is internally stored as a 4 bytes binary string. See &quot;Special methods&quot; below.</p> </dd> 
<dt>yiaddr ( [STRING] )</dt> 
<dd>Sets/gets the <i>your IP address</i>. <p>IP address is only accepted as a string like '10.24.50.3'.</p> <p>Note: IP address is internally stored as a 4 bytes binary string. See &quot;Special methods&quot; below.</p> </dd> 
<dt>siaddr ( [STRING] )</dt> 
<dd>Sets/gets the <i>next server IP address</i>. <p>IP address is only accepted as a string like '10.24.50.3'.</p> <p>Note: IP address is internally stored as a 4 bytes binary string. See &quot;Special methods&quot; below.</p> </dd> 
<dt>giaddr ( [STRING] )</dt> 
<dd>Sets/gets the <i>relay agent IP address</i>. <p>IP address is only accepted as a string like '10.24.50.3'.</p> <p>Note: IP address is internally stored as a 4 bytes binary string. See &quot;Special methods&quot; below.</p> </dd> 
<dt>chaddr ( [STRING] )</dt> 
<dd>Sets/gets the <i>client hardware address</i>. Its length is given by the &quot;hlen&quot; attribute. <p>Value is formatted as an Hexadecimal string representation.</p>  <pre>  Example: &quot;0010A706DFFF&quot; for 6 bytes mac address.
    </pre> <p>Note : internal format is packed bytes string. See &quot;Special methods&quot; below.</p> </dd> 
<dt>sname ( [STRING] )</dt> 
<dd>Sets/gets the &quot;server host name&quot;. Maximum size is 63 bytes. If greater a warning is issued.</dd> 
<dt>file ( [STRING] )</dt> 
<dd>Sets/gets the &quot;boot file name&quot;. Maximum size is 127 bytes. If greater a warning is issued.</dd> 
<dt>isDhcp ( [BOOLEAN] )</dt> 
<dd>Sets/gets the <i>DHCP cookie</i>. Returns whether the cookie is valid or not, hence whether the packet is DHCP or BOOTP. <p>Default value is 1, valid DHCP cookie.</p> </dd> 
<dt>padding ( [BYTES] )</dt> 
<dd>Sets/gets the optional padding at the end of the DHCP packet, i.e. after DHCP options.</dd>
</dl> <h3>DHCP OPTIONS METHODS</h3>
<p>This section describes how to read or set DHCP options. Methods are given in two flavours : (i) text format with automatic type conversion, (ii) raw binary format.</p>
<p>Standard way of accessing options is through automatic type conversion, described in the &quot;DHCP OPTION TYPES&quot; section. Only a subset of types is supported, mainly those defined in rfc 2132.</p>
<p>Raw binary functions are provided for pure performance optimization, and for unsupported types manipulation.</p>
<dl> 
<dt>addOptionValue ( CODE, VALUE )</dt> 
<dd>Adds a DHCP option field. Common code values are listed in &quot;Net::DHCP::Constants&quot; &quot;DHO_&quot;*. <p>Values are automatically converted according to their data types, depending on their format as defined by RFC 2132. Please see &quot;DHCP OPTION TYPES&quot; for supported options and corresponding formats.</p> <p>If you need access to the raw binary values, please use &quot;addOptionRaw()&quot;.</p>  <pre>   $pac = Net::DHCP::Packet-&gt;new();
   $pac-&gt;addOption(DHO_DHCP_MESSAGE_TYPE(), DHCPINFORM());
   $pac-&gt;addOption(DHO_NAME_SERVERS(), &quot;10.0.0.1&quot;, &quot;10.0.0.2&quot;));
    </pre> </dd> 
<dt>addSubOptionValue ( CODE, SUBCODE, VALUE )</dt> 
<dd>Adds a DHCP sub-option field. Common code values are listed in &quot;Net::DHCP::Constants&quot; &quot;SUBOPTION_&quot;*. <p>Values are automatically converted according to their data types, depending on their format as defined by RFC 2132. Please see &quot;DHCP OPTION TYPES&quot; for supported options and corresponding formats.</p> <p>If you need access to the raw binary values, please use &quot;addSubOptionRaw()&quot;.</p>  <pre>   $pac = Net::DHCP::Packet-&gt;new();
   # FIXME update exampls
   $pac-&gt;addSubOption(DHO_DHCP_MESSAGE_TYPE(), DHCPINFORM());
   $pac-&gt;addSubOption(DHO_NAME_SERVERS(), &quot;10.0.0.1&quot;, &quot;10.0.0.2&quot;));
    </pre> </dd> 
<dt>getOptionValue ( CODE )</dt> 
<dd>Returns the value of a DHCP option. <p>Automatic type conversion is done according to their data types, as defined in RFC 2132. Please see &quot;DHCP OPTION TYPES&quot; for supported options and corresponding formats.</p> <p>If you need access to the raw binary values, please use &quot;getOptionRaw()&quot;.</p> <p>Return value is either a string or an array, depending on the context.</p>  <pre>  $ip  = $pac-&gt;getOptionValue(DHO_SUBNET_MASK());
  $ips = $pac-&gt;getOptionValue(DHO_NAME_SERVERS());
    </pre> </dd> 
<dt>addOptionRaw ( CODE, VALUE )</dt> 
<dd>Adds a DHCP OPTION provided in packed binary format. Please see corresponding RFC for manual type conversion.</dd> 
<dt>addSubOptionRaw ( CODE, SUBCODE, VALUE )</dt> 
<dd>Adds a DHCP SUB-OPTION provided in packed binary format. Please see corresponding RFC for manual type conversion.</dd> 
<dt>getOptionRaw ( CODE )</dt> 
<dd>Gets a DHCP OPTION provided in packed binary format. Please see corresponding RFC for manual type conversion.</dd> 
<dt>getSubOptionRaw ( CODE, SUBCODE )</dt> 
<dd>Gets a DHCP SUB-OPTION provided in packed binary format. Please see corresponding RFC for manual type conversion.</dd> 
<dt>getSubOptionValue ()</dt> 
<dd>This is an empty stub for now</dd> 
<dt>removeSubOption ()</dt> 
<dd>This is an empty stub for now</dd> 
<dt>removeOption ( CODE )</dt> 
<dd>Remove option from option list.</dd> 
<dt>encodeRelayAgent ()</dt> 
<dd>These are half baked, but will encode the relay agent options in the future</dd> 
<dt>decodeRelayAgent ()</dt> 
<dd>These are half baked, but will decode the relay agent options in the future</dd> 
<dt>unpackRelayAgent ( HASH )</dt> 
<dd>returns a human readable 'relay agent options', not to be confused with &quot;decodeRelayAgent&quot;</dd> 
<dt>I packcsr( ARRAYREF )</dt> 
<dd>returns the packed Classless Static Route option built from a list of CIDR style address/mask combos</dd> 
<dt><i>unpackcsr</i></dt> 
<dd>Not implemented, currently croaks.</dd> 
<dt><i>addOption ( CODE, VALUE )</i></dt> 
<dd><i>Removed as of version 0.60. Please use </i><i>&quot;addOptionRaw()&quot;</i><i> instead.</i></dd> 
<dt><i>getOption ( CODE )</i></dt> 
<dd><i>Removed as of version 0.60. Please use </i><i>&quot;getOptionRaw()&quot;</i><i> instead.</i></dd>
</dl> <h3>DHCP OPTIONS TYPES</h3>
<p>This section describes supported option types (cf. RFC 2132).</p>
<p>For unsupported data types, please use &quot;getOptionRaw()&quot; and &quot;addOptionRaw&quot; to manipulate binary format directly.</p>
<dl> 
<dt>dhcp message type</dt> 
<dd>Only supported for DHO_DHCP_MESSAGE_TYPE (053) option. Converts a integer to a single byte. <p>Option code for 'dhcp message' format:</p>  <pre>  (053) DHO_DHCP_MESSAGE_TYPE
    </pre> <p>Example:</p>  <pre>  $pac-&gt;addOptionValue(DHO_DHCP_MESSAGE_TYPE(), DHCPINFORM());
    </pre> </dd> 
<dt>string</dt> 
<dd>Pure string attribute, no type conversion. <p>Option codes for 'string' format:</p>  <pre>  (012) DHO_HOST_NAME
  (014) DHO_MERIT_DUMP
  (015) DHO_DOMAIN_NAME
  (017) DHO_ROOT_PATH
  (018) DHO_EXTENSIONS_PATH
  (047) DHO_NETBIOS_SCOPE
  (056) DHO_DHCP_MESSAGE
  (060) DHO_VENDOR_CLASS_IDENTIFIER
  (062) DHO_NWIP_DOMAIN_NAME
  (064) DHO_NIS_DOMAIN
  (065) DHO_NIS_SERVER
  (066) DHO_TFTP_SERVER
  (067) DHO_BOOTFILE
  (086) DHO_NDS_TREE_NAME
  (098) DHO_USER_AUTHENTICATION_PROTOCOL
    </pre> <p>Example:</p>  <pre>  $pac-&gt;addOptionValue(DHO_TFTP_SERVER(), &quot;foobar&quot;);
    </pre> </dd> 
<dt>single ip address</dt> 
<dd>Exactly one IP address, in dotted numerical format '192.168.1.1'. <p>Option codes for 'single ip address' format:</p>  <pre>  (001) DHO_SUBNET_MASK
  (016) DHO_SWAP_SERVER
  (028) DHO_BROADCAST_ADDRESS
  (032) DHO_ROUTER_SOLICITATION_ADDRESS
  (050) DHO_DHCP_REQUESTED_ADDRESS
  (054) DHO_DHCP_SERVER_IDENTIFIER
  (118) DHO_SUBNET_SELECTION
    </pre> <p>Example:</p>  <pre>  $pac-&gt;addOptionValue(DHO_SUBNET_MASK(), &quot;255.255.255.0&quot;);
    </pre> </dd> 
<dt>multiple ip addresses</dt> 
<dd>Any number of IP address, in dotted numerical format '192.168.1.1'. Empty value allowed. <p>Option codes for 'multiple ip addresses' format:</p>  <pre>  (003) DHO_ROUTERS
  (004) DHO_TIME_SERVERS
  (005) DHO_NAME_SERVERS
  (006) DHO_DOMAIN_NAME_SERVERS
  (007) DHO_LOG_SERVERS
  (008) DHO_COOKIE_SERVERS
  (009) DHO_LPR_SERVERS
  (010) DHO_IMPRESS_SERVERS
  (011) DHO_RESOURCE_LOCATION_SERVERS
  (041) DHO_NIS_SERVERS
  (042) DHO_NTP_SERVERS
  (044) DHO_NETBIOS_NAME_SERVERS
  (045) DHO_NETBIOS_DD_SERVER
  (048) DHO_FONT_SERVERS
  (049) DHO_X_DISPLAY_MANAGER
  (068) DHO_MOBILE_IP_HOME_AGENT
  (069) DHO_SMTP_SERVER
  (070) DHO_POP3_SERVER
  (071) DHO_NNTP_SERVER
  (072) DHO_WWW_SERVER
  (073) DHO_FINGER_SERVER
  (074) DHO_IRC_SERVER
  (075) DHO_STREETTALK_SERVER
  (076) DHO_STDA_SERVER
  (085) DHO_NDS_SERVERS
    </pre> <p>Example:</p>  <pre>  $pac-&gt;addOptionValue(DHO_NAME_SERVERS(), &quot;10.0.0.11 192.168.1.10&quot;);
    </pre> </dd> 
<dt>pairs of ip addresses</dt> 
<dd>Even number of IP address, in dotted numerical format '192.168.1.1'. Empty value allowed. <p>Option codes for 'pairs of ip address' format:</p>  <pre>  (021) DHO_POLICY_FILTER
  (033) DHO_STATIC_ROUTES
    </pre> <p>Example:</p>  <pre>  $pac-&gt;addOptionValue(DHO_STATIC_ROUTES(), &quot;10.0.0.1 192.168.1.254&quot;);
    </pre> </dd> 
<dt>byte, short and integer</dt> 
<dd>Numerical value in byte (8 bits), short (16 bits) or integer (32 bits) format. <p>Option codes for 'byte (8)' format:</p>  <pre>  (019) DHO_IP_FORWARDING
  (020) DHO_NON_LOCAL_SOURCE_ROUTING
  (023) DHO_DEFAULT_IP_TTL
  (027) DHO_ALL_SUBNETS_LOCAL
  (029) DHO_PERFORM_MASK_DISCOVERY
  (030) DHO_MASK_SUPPLIER
  (031) DHO_ROUTER_DISCOVERY
  (034) DHO_TRAILER_ENCAPSULATION
  (036) DHO_IEEE802_3_ENCAPSULATION
  (037) DHO_DEFAULT_TCP_TTL
  (039) DHO_TCP_KEEPALIVE_GARBAGE
  (046) DHO_NETBIOS_NODE_TYPE
  (052) DHO_DHCP_OPTION_OVERLOAD
  (116) DHO_AUTO_CONFIGURE
    </pre> <p>Option codes for 'short (16)' format:</p>  <pre>  (013) DHO_BOOT_SIZE
  (022) DHO_MAX_DGRAM_REASSEMBLY
  (026) DHO_INTERFACE_MTU
  (057) DHO_DHCP_MAX_MESSAGE_SIZE
    </pre> <p>Option codes for 'integer (32)' format:</p>  <pre>  (002) DHO_TIME_OFFSET
  (024) DHO_PATH_MTU_AGING_TIMEOUT
  (035) DHO_ARP_CACHE_TIMEOUT
  (038) DHO_TCP_KEEPALIVE_INTERVAL
  (051) DHO_DHCP_LEASE_TIME
  (058) DHO_DHCP_RENEWAL_TIME
  (059) DHO_DHCP_REBINDING_TIME
    </pre> <p>Examples:</p>  <pre>  $pac-&gt;addOptionValue(DHO_DHCP_OPTION_OVERLOAD(), 3);
  $pac-&gt;addOptionValue(DHO_INTERFACE_MTU(), 1500);
  $pac-&gt;addOptionValue(DHO_DHCP_RENEWAL_TIME(), 24*60*60);
    </pre> </dd> 
<dt>multiple bytes, shorts</dt> 
<dd>A list a bytes or shorts. <p>Option codes for 'multiple bytes (8)' format:</p>  <pre>  (055) DHO_DHCP_PARAMETER_REQUEST_LIST
    </pre> <p>Option codes for 'multiple shorts (16)' format:</p>  <pre>  (025) DHO_PATH_MTU_PLATEAU_TABLE
  (117) DHO_NAME_SERVICE_SEARCH
    </pre> <p>Examples:</p>  <pre>  $pac-&gt;addOptionValue(DHO_DHCP_PARAMETER_REQUEST_LIST(),  &quot;1 3 6 12 15 28 42 72&quot;);
    </pre> </dd>
</dl> <h3>SERIALIZATION METHODS</h3>
<dl> 
<dt>serialize ()</dt> 
<dd>Converts a Net::DHCP::Packet to a string, ready to put on the network.</dd> 
<dt>marshall ( BYTES )</dt> 
<dd>The inverse of serialize. Converts a string, presumably a received UDP packet, into a Net::DHCP::Packet. <p>If the packet is malformed, a fatal error is produced.</p> </dd>
</dl> <h3>HELPER METHODS</h3>
<dl> 
<dt>toString ()</dt> 
<dd>Returns a textual representation of the packet, for debugging.</dd> 
<dt>packinet ( STRING )</dt> 
<dd>Transforms a IP address &quot;xx.xx.xx.xx&quot; into a packed 4 bytes string. <p>These are simple never failing versions of inet_ntoa and inet_aton.</p> </dd> 
<dt>packinets ( STRING )</dt> 
<dd>Transforms a list of space delimited IP addresses into a packed bytes string.</dd> 
<dt>packinets_array( LIST )</dt> 
<dd>Transforms an array (list) of IP addresses into a packed bytes string.</dd> 
<dt>unpackinet ( STRING )</dt> 
<dd>Transforms a packed bytes IP address into a &quot;xx.xx.xx.xx&quot; string.</dd> 
<dt>unpackinets ( STRING )</dt> 
<dd>Transforms a packed bytes list of IP addresses into a list of &quot;xx.xx.xx.xx&quot; space delimited string.</dd> 
<dt>unpackinets_array ( STRING )</dt> 
<dd>Transforms a packed bytes list of IP addresses into a array of &quot;xx.xx.xx.xx&quot; strings.</dd>
</dl> <h3>SPECIAL METHODS</h3>
<p>These methods are provided for performance tuning only. They give access to internal data representation , thus avoiding unnecessary type conversion.</p>
<dl> 
<dt>ciaddrRaw ( [STRING])</dt> 
<dd>Sets/gets the <i>client IP address</i> in packed 4 characters binary strings.</dd> 
<dt>yiaddrRaw ( [STRING] )</dt> 
<dd>Sets/gets the <i>your IP address</i> in packed 4 characters binary strings.</dd> 
<dt>siaddrRaw ( [STRING] )</dt> 
<dd>Sets/gets the <i>next server IP address</i> in packed 4 characters binary strings.</dd> 
<dt>giaddrRaw ( [STRING] )</dt> 
<dd>Sets/gets the <i>relay agent IP address</i> in packed 4 characters binary strings.</dd> 
<dt>chaddrRaw ( [STRING] )</dt> 
<dd>Sets/gets the <i>client hardware address</i> in packed binary string. Its length is given by the &quot;hlen&quot; attribute.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Sending a simple DHCP packet:</p>

<pre>  #!/usr/bin/perl
  # Simple DHCP client - sending a broadcasted DHCP Discover request
  use IO::Socket::INET;
  use Net::DHCP::Packet;
  use Net::DHCP::Constants;
  # creat DHCP Packet
  $discover = Net::DHCP::Packet-&gt;new(
                        xid =&gt; int(rand(0xFFFFFFFF)), # random xid
                        Flags =&gt; 0x8000,              # ask for broadcast answer
                        DHO_DHCP_MESSAGE_TYPE() =&gt; DHCPDISCOVER()
                        );
  # send packet
  $handle = IO::Socket::INET-&gt;new(Proto =&gt; 'udp',
                                  Broadcast =&gt; 1,
                                  PeerPort =&gt; '67',
                                  LocalPort =&gt; '68',
                                  PeerAddr =&gt; '255.255.255.255')
                or die &quot;socket: $@&quot;;     # yes, it uses $@ here
  $handle-&gt;send($discover-&gt;serialize())
                or die &quot;Error sending broadcast inform:$!\n&quot;;
</pre>
<p>Sniffing DHCP packets.</p>

<pre>  #!/usr/bin/perl
  # Simple DHCP server - listen to DHCP packets and print them
  use IO::Socket::INET;
  use Net::DHCP::Packet;
  $sock = IO::Socket::INET-&gt;new(LocalPort =&gt; 67, Proto =&gt; &quot;udp&quot;, Broadcast =&gt; 1)
          or die &quot;socket: $@&quot;;
  while ($sock-&gt;recv($newmsg, 1024)) {
          $packet = Net::DHCP::Packet-&gt;new($newmsg);
          print STDERR $packet-&gt;toString();
  }
</pre>
<p>Sending a LEASEQUERY (provided by John A. Murphy).</p>

<pre>  #!/usr/bin/perl
  # Simple DHCP client - send a LeaseQuery (by IP) and receive the response
  use IO::Socket::INET;
  use Net::DHCP::Packet;
  use Net::DHCP::Constants;
  $usage = &quot;usage: $0 DHCP_SERVER_IP DHCP_CLIENT_IP\n&quot;; $ARGV[1] || die $usage;
  # create a socket
  $handle = IO::Socket::INET-&gt;new(Proto =&gt; 'udp',
                                  Broadcast =&gt; 1,
                                  PeerPort =&gt; '67',
                                  LocalPort =&gt; '67',
                                  PeerAddr =&gt; $ARGV[0])
                or die &quot;socket: $@&quot;;     # yes, it uses $@ here
  # create DHCP Packet
  $inform = Net::DHCP::Packet-&gt;new(
                      op =&gt; BOOTREQUEST(),
                      Htype  =&gt; '0',
                      Hlen   =&gt; '0',
                      Ciaddr =&gt; $ARGV[1],
                      Giaddr =&gt; $handle-&gt;sockhost(),
                      Xid =&gt; int(rand(0xFFFFFFFF)),     # random xid
                      DHO_DHCP_MESSAGE_TYPE() =&gt; DHCPLEASEQUERY
                      );
  # send request
  $handle-&gt;send($inform-&gt;serialize()) or die &quot;Error sending LeaseQuery: $!\n&quot;;
  #receive response
  $handle-&gt;recv($newmsg, 1024) or die;
  $packet = Net::DHCP::Packet-&gt;new($newmsg);
  print $packet-&gt;toString();
</pre>
<p>A simple DHCP Server is provided in the &quot;examples&quot; directory. It is composed of &quot;dhcpd.pl&quot; a *very* simple server example, and &quot;dhcpd_test.pl&quot; a simple tester for this server.</p> <h2>AUTHOR</h2>
<p>Dean Hamstead &lt;djzort@cpan.org&gt; Previously Stephan Hadinger &lt;shadinger@cpan.org&gt;. Original version by F. van Dun.</p> <h2>BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Queue=Net-DHCP&gt;</p> <h2>GOT PATCHES?</h2>
<p>Many young people like to use Github, so by all means send me pull requests at</p>
<p>https://github.com/djzort/Net-DHCP</p> <h2>COPYRIGHT</h2>
<p>This is free software. It can be distributed and/or modified under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Net::DHCP::Options, Net::DHCP::Constants.</p>
