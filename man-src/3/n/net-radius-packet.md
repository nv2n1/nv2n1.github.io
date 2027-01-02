---
title: "Net::Radius::Packet(3)"
name: "net-radius-packet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-radius-packet/"
description: "Net::Radius::Packet – Object-oriented Perl interface to RADIUS packets"
---

<p>Net::Radius::Packet – Object-oriented Perl interface to RADIUS packets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::Radius::Packet;
  use Net::Radius::Dictionary;
  my $d = new Net::Radius::Dictionary "/etc/radius/dictionary";
  my $p = new Net::Radius::Packet $d, $data;
  $p-&gt;dump;
  if ($p-&gt;attr('User-Name' eq "lwall") {
    my $resp = new Net::Radius::Packet $d;
    $resp-&gt;set_code('Access-Accept');
    $resp-&gt;set_identifier($p-&gt;identifier);
    $resp-&gt;set_authenticator($p-&gt;authenticator);
    $resp-&gt;set_attr('Reply-Message' =&gt; "Welcome, Larry!\r\n");
    my $respdat = auth_resp($resp-&gt;pack, "mysecret");
    ...
  die "Packet is a fake response\n" if ($p-&gt;code eq 'Access-Accept'
    and not auth_req_verify($data, $secret, $req-&gt;authenticator))
  die "Packet is a fake\n" if ($p-&gt;code eq 'Accounting-Request'
    and not auth_acct_verify($data, $secret))</code></pre><h2>DESCRIPTION</h2>
<p>RADIUS (RFC2138) specifies a binary packet format which contains various values and attributes. Net::Radius::Packet provides an interface to turn RADIUS packets into Perl data structures and vice-versa.</p>
<p>Net::Radius::Packet does not provide functions for obtaining RADIUS packets from the network. A simple network RADIUS server is provided as an example at the end of this document.</p> <h3>PACKAGE METHODS</h3>
<dl> 
<dt><b>new Net::Radius::Packet </b><b>$dictionary</b><b>, </b><b>$data</b></dt> 
<dd>Returns a new Net::Radius::Packet object. $dictionary is an optional reference to a Net::Radius::Dictionary object. If not supplied, you must call <b>set_dict</b>. <p>If $data is supplied, <b>unpack</b> will be called for you to initialize the object.</p> </dd>
</dl> <h3>Proxy-State, RFC specification</h3>
<p>From RFC-2865:</p>

<pre>  2. Operation
  
  If any Proxy-State attributes were present in the Access-Request,
  they MUST be copied unmodified and in order into the response packet.
  Other Attributes can be placed before, after, or even between the
  Proxy-State attributes.
  
  2.3 Proxy
  
  The forwarding server MUST treat any Proxy-State attributes already
  in the packet as opaque data.  Its operation MUST NOT depend on the
  content of Proxy-State attributes added by previous servers.
  
  If there are any Proxy-State attributes in the request received from
  the client, the forwarding server MUST include those Proxy-State
  attributes in its reply to the client.  The forwarding server MAY
  include the Proxy-State attributes in the access-request when it
  forwards the request, or MAY omit them in the forwarded request.  If
  the forwarding server omits the Proxy-State attributes in the
  forwarded access-request, it MUST attach them to the response before
  sending it to the client.
</pre> <h3>Proxy-State, Implementation</h3>
<p>&quot;-&gt;pack()&quot; and &quot;-&gt;dump()&quot; now work properly with multiple atributes, in particular the Proxy-State attribute - This means that the packet will be encoded with the multiple attributes present. This change makes Net::Radius::PacketOrdered likely redundant.</p>
<p>&quot;-&gt;attr()&quot; method always return the last attribute inserted.</p>
<p>&quot;-&gt;set_attr()&quot; and &quot;-&gt;set_vsattr()&quot; methods push either the attribute or the vendor-specific attribute, onto the Attributes stack, or overwrites it in specific circumnstances, as described in method documentation. The &quot;-&gt;unset_attr()&quot; and &quot;-&gt;unset_vsattr()&quot; perform the opposite function.</p> <h3>OBJECT METHODS</h3>
<p>There are actually two families of object methods. The ones described below deal with standard RADIUS attributes. An additional set of methods handle the Vendor-Specific attributes as defined in the RADIUS protocol. Those methods behave in much the same way as the ones below with the exception that the prefix <b>vs</b> must be applied before the <b>attr</b> in most of the names. The vendor code must also be included as the first parameter of the call.</p>
<p>The <b>vsattr</b> and <b>set_vsattr</b> methods, used to query and set Vendor-Specific attributes return an array reference with the values of each instance of the particular attribute in the packet. This difference is required to support multiple VSAs with different parameters in the same packet.</p>
<dl> 
<dt><b>-&gt;set_dict($dictionary)</b></dt> 
<dd>Net::Radius::Packet needs access to a Net::Radius::Dictionary object to do packing and unpacking. set_dict must be called with an appropriate dictionary reference (see Net::Radius::Dictionary) before you can use -&gt;<b>pack</b> or -&gt;<b>unpack</b>.</dd> 
<dt><b>-&gt;unpack($data)</b></dt> 
<dd>Given a raw RADIUS packet $data, unpacks its contents so that they can be retrieved with the other methods (<b>code</b>, <b>attr</b>, etc.).</dd> 
<dt><b>-&gt;pack</b></dt> 
<dd>Returns a raw RADIUS packet suitable for sending to a RADIUS client or server.</dd> 
<dt><b>-&gt;code</b></dt> 
<dd>Returns the Code field as a string. As of this writing, the following codes are defined:  <pre>    Access-Request
    Access-Accept
    Access-Reject
    Accounting-Request
    Accounting-Response
    Accounting-Status
    Interim-Accounting
    Password-Request
    Password-Ack
    Password-Reject
    Accounting-Message
    Access-Challenge
    Status-Server
    Status-Client
    Resource-Free-Request
    Resource-Free-Response
    Resource-Query-Request
    Resource-Query-Response
    Alternate-Resource-Reclaim-Request
    NAS-Reboot-Request
    NAS-Reboot-Response
    Next-Passcode
    New-Pin
    Terminate-Session
    Password-Expired
    Event-Request
    Event-Response
    Disconnect-Request
    Disconnect-ACK
    Disconnect-NAK
    CoA-Request
    CoA-ACK
    CoA-NAK
    IP-Address-Allocate
    IP-Address-Release
    </pre> </dd> 
<dt><b>-&gt;set_code($code)</b></dt> 
<dd>Sets the Code field to the string supplied.</dd> 
<dt><b>-&gt;identifier()</b></dt> 
<dd>Returns the one-byte Identifier used to match requests with responses, as a character value.</dd> 
<dt><b>-&gt;set_identifier($id)</b></dt> 
<dd>Sets the Identifier byte to the character supplied.</dd> 
<dt><b>-&gt;authenticator()</b></dt> 
<dd>Returns the 16-byte Authenticator field as a character string.</dd> 
<dt><b>-&gt;set_authenticator($authenticator)</b></dt> 
<dd>Sets the Authenticator field to the character string supplied.</dd> 
<dt><b>-&gt;attr($name)</b></dt> 
<dd>Retrieves the value of the named Attribute. Attributes will be converted automatically based on their dictionary type:  <pre>        STRING     Returned as a string.
        INTEGER    Returned as a Perl integer.
        IPADDR     Returned as a string (a.b.c.d)
        TIME       Returned as an integer
    </pre> <p>The following types are simply mapped to other types until correct encoding is implemented:</p> </dd>
</dl> <dl> 
<dt><b>ipv6addr</b></dt> 
<dd>Treated as a string</dd> 
<dt><b>date</b></dt> 
<dd>Treated as a string</dd> 
<dt><b>ifid</b></dt> 
<dd>Treated as a string</dd>
</dl> <p>When multiple attributes are inserted in the packet, the last one is returned.</p> <dl> 
<dt><b>-&gt;set_attr($name, </b><b>$val</b><b>, </b><b>$rewrite_flag</b><b>)</b></dt> 
<dd>Sets the named Attributes to the given value. Values should be supplied as they would be returned from the <b>attr</b> method. If rewrite_flag is set, and a single attribute with such name already exists on the Attributes stack, its value will be overwriten with the supplied one. In all other cases (if there are more than one attributes with such name already on the stack, there are no attributes with such name, rewrite_flag is omitted) name/pair array will be pushed onto the stack.</dd> 
<dt><b>-&gt;set_vsattr($vendor, </b><b>$name</b><b>, </b><b>$val</b><b>, </b><b>$rewrite_flag</b><b>)</b></dt> 
<dd>Analogous to &quot;-&gt;set_attr()&quot;, but operates on vendor-specific attributes for vendor $vendor.</dd> 
<dt><b>-&gt;unset_attr($name)</b></dt> 
<dd>Sets the named Attribute to the given value. Values should be supplied as they would be returned from the <b>attr</b> method.</dd> 
<dt><b>-&gt;unset_vsattr($vendor, </b><b>$name</b><b>)</b></dt> 
<dd>Analogous to &quot;-&gt;unset_attr()&quot;, but operates on vendor-specific attributes for vendor $vendor.</dd> 
<dt><b>-&gt;attr_slot($integer)</b></dt> 
<dd>Deprecated synonym for &quot;-&gt;attr_slot_val()&quot;.</dd> 
<dt><b>-&gt;attr_slots()</b></dt> 
<dd>Return the number of attribute slots in the packet.</dd> 
<dt><b>-&gt;attr_slot_name($integer)</b></dt> 
<dd>Retrieves the attribute name of the given slot number from the Attributes stack. Returns undef when the slot is vacant.</dd> 
<dt><b>-&gt;attr_slot_val($integer)</b></dt> 
<dd>Retrieves the attribute value of the given slot number from the Attributes stack. Returns undef when the slot is vacant.</dd> 
<dt><b>-&gt;</b><b><i>unset_attr_slot</i></b><b>($integer)</b></dt> 
<dd>Removes given stack position from the Attributes stack.</dd> 
<dt><b>-&gt;password($secret, [$attr])</b></dt> 
<dd>The RADIUS User-Password attribute is encoded with a shared secret. Use this method to return the decoded version. By default, the password will be looked for in the User-Password attribute. You can specify an alternate RADIUS attribute, by using the second argument.</dd> 
<dt><b>-&gt;set_password($passwd, </b><b>$secret</b><b>, [$attribute])</b></dt> 
<dd>The RADIUS User-Password attribute is encoded with a shared secret. Use this method to prepare the encoded version. The encoded password will be stored in the attribute $attribute, which defaults to 'User-Password'. <p>Some servers have been reported on insisting on this attribute to be 'Password' instead. You may have to tweak this call or the dictionary accordingly.</p> </dd> 
<dt><b>-&gt;dump()</b></dt> 
<dd>Prints the content of the packet to STDOUT.</dd> 
<dt><b>-&gt;show_unknown_entries($bool)</b></dt> 
<dd>Controls the generation of a warn() whenever an unknown tuple is seen.</dd>
</dl> <h3>EXPORTED SUBROUTINES</h3>
<dl> 
<dt><b>auth_resp($packed_packet, </b><b>$secret</b><b> [, accounting])</b></dt> 
<dd>Given a (packed) RADIUS packet and a shared secret, returns a new packet with the Authenticator field changed in accordace with RADIUS protocol requirements. <p>If the third optional parameter is true, the Authenticator is encoded for an accounting packet, using 16 0x0 octets as the placeholder for the authenticator.</p> </dd> 
<dt><b>auth_acct_verify($packet, </b><b>$secret</b><b>)</b></dt> 
<dd>Verifies the authenticator in an <b>Accounting-Request</b> packet as explained in RFC-2866. Returns 1 if the authenticator matches the packet and the secret, undef otherwise. <p>$packet is the packet data, as received. $secret is the corresponding shared secret.</p> </dd> 
<dt><b>auth_req_verify($packet, </b><b>$secret</b><b>, </b><b>$prev_auth</b><b>)</b></dt> 
<dd>Verifies the authenticator in <b>Access-Accept</b>, <b>Access-Reject</b>, and <b>Access-Challenge</b> packets as explained in RFC-2865. Returns 1 if the authenticator matches the packet and the secret, undef otherwise. <p>$packet is the packet data, as received. $secret is the corresponding shared secret. $prev_auth is the authenticator taken from the corresponding <b>Access-Accept</b> packet.</p> <p>It's the application's job to keep track of the authenticators in each request.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>See the examples included in the <b>examples/</b> directory of the distribution. Also see <b>Net::Radius::Server</b>(3) for a more complete implementation of a RADIUS server.</p> <h2>AUTHOR</h2>
<p>Christopher Masto, &lt;chris@netmonger.net&gt;. VSA support by Luis E. Muñoz, &lt;luismunoz@cpan.org&gt;. Fix for unpacking 3COM VSAs contributed by Ian Smith &lt;iansmith@ncinter.net&gt;. Information for packing of 3Com VSAs provided by Quan Choi &lt;Quan_Choi@3com.com&gt;. Some functions contributed by Tony Mountifield &lt;tony@mountifield.org&gt;. Attribute ordering provided by Toni Prug, &lt;toni@irational.org&gt;, idea by Bill Hulley.</p> <h2>SEE ALSO</h2>
<p>Perl, <b>Net::Radius::Server</b>(3), <b>Net::Radius::Dictionary</b>(3), RFCs 2865, 2866, 2882 and 3575.</p>
