---
title: "Net::SIP::Packet(3)"
name: "net-sip-packet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-packet/"
description: "Net::SIP::Packet – handling of SIP packets"
---

<p>Net::SIP::Packet – handling of SIP packets</p> <h2>SYNOPSIS</h2>
<pre><code>  use Net::SIP::Packet;
  use Net::SIP::Request;
  use Net::SIP::Response;
  my $pkt = eval { Net::SIP::Packet-&gt;new( $sip_string ) }
    or die "invalid SIP packet";
  $pkt-&gt;get_header( 'call-id' ) || die "no call-id";
  $pkt-&gt;set_header( via =&gt; \@via );
  print $pkt-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the parsing, manipulation and creation of SIP packets according to RFC3261.</p>
<p>NET::SIP::Packet's objects can be created by parsing a string containing the SIP packet or by constructing it from parts, e.g. header keys and values, body, method+URI (requests) or code+text (responses).</p>
<p>All parts can be manipulated and finally the string representation of the manipulated packet can be (re)created.</p>
<p>For dealing with requests and responses directly usually the subclasses Net::SIP::Request or Net::SIP::Response will be used instead.</p> <h2>EXAMPLES</h2>
<pre>  # create packet from string
  my $invite = Net::SIP::Packet-&gt;new(  &lt;&lt;'EOS' );
  INVITE sip:you@example.com SIP/2.0
  From: &lt;sip:me@example.com&gt;
  To: &lt;sip:you@example.com&gt;
  ...
  EOS
  # show and manipulate some header
  print &quot;callid=&quot;.$invite-&gt;get_header( 'call-id' ).&quot;\n&quot;;
  print &quot;route=&quot;.join( &quot;,&quot;, $invite-&gt;get_header( 'route' )).&quot;\n&quot;;
  $invite-&gt;set_header( 'via' =&gt; [ $via1,$via2,.. ] );
  # get resulting string representation
  print $invite-&gt;as_string;
  # create packet from parts
  my $resp = Net::SIP::Packet-&gt;new(
        200, 'Ok',
        { to =&gt; '&lt;sip:you@example.com&gt;', from =&gt; '&lt;sip:me@example.com&gt;',.. }
        Net::SIP::SDP-&gt;new(...)
  );
  # and get the packet as string
  print $resp-&gt;as_string;
</pre> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( STRING | @PARTS | HASH )</dt> 
<dd>This is the default constructor. Depending on the number of arguments branches into <b>new_from_string</b> or <b>new_from_parts</b> or just creates the object directly from the given HASH.</dd> 
<dt>new_from_string ( STRING )</dt> 
<dd>Interprets STRING as a SIP request or response and creates Net::SIP::Request or Net::SIP::Response object accordingly (these classes must have been loaded already). Will <b>die()</b> if it cannot parse the string as a SIP packet.</dd> 
<dt>new_from_parts ( CODE|METHOD, TEXT|URI, \%HEADER|\@HEADER, [ BODY ] )</dt> 
<dd>If CODE|METHOD is numeric a Net::SIP::Response object will be created with the response code CODE and the text TEXT. Otherwise a Net::SIP::Request object will be created with the method METHOD and the uri URI. Note that the Request or Response class need to be loaded already. <p>Header data can be given as a hash %HEADER or array @HEADER reference. In case of a hash the key is the SIP field name and the value as either a string or a \@list of strings. The fields on the resulting SIP packet will be sorted by name of the fields and fields with multiple values will be created as seperat lines.</p> <p>If the header is given as an array the elements of the array are &quot;[ key =&gt; value ]&quot; pairs where the keys are the field names and the values are strings or \@list of strings. Each pair will result in a single line in the SIP header. If the value was a list reference the values in the list will be concatened by ','. The order of the fields in the resulting SIP packet will be the same as in the array.</p> <p>The BODY is optional and can be given either as a string or as an reference to an object which has a method <b>as_string</b>, like Net::SIP::SDP. If the BODY is an object which has a method <b>content_type</b> it will set the &quot;content-type&quot; header of the SIP object based on the result of &quot;BODY-&gt;content_type&quot; unless a &quot;content-type&quot; header was explicitly given.</p> </dd> 
<dt>_new_request | _new_response</dt> 
<dd>These work like &quot;new&quot; but assign the new object to the subclasses &quot;Net::SIP::Request&quot; resp. &quot;Net::SIP:.Response&quot;. They are not intended to be used directly but only for redefining for using different subclasses when subclassing &quot;Net::SIP::Packet&quot;.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>is_request</dt> 
<dd>Returns TRUE if the SIP packet is a request, otherwise FALSE.</dd> 
<dt>is_response</dt> 
<dd>Returns TRUE if the SIP packet is a response, otherwise FALSE.</dd> 
<dt>tid</dt> 
<dd>Returns a transaction ID created from the sequence number in the &quot;CSeq&quot; header and the &quot;Call-Id&quot; header. All packets with the same tid belong to the same transaction.</dd> 
<dt>cseq</dt> 
<dd>Returns &quot;CSeq&quot; header. Short for &quot;$self-&gt;get_header( 'cseq' )&quot;.</dd> 
<dt>callid</dt> 
<dd>Returns &quot;Call-Id&quot; header. Short for &quot;$self-&gt;get_header( 'call-id' )&quot;.</dd> 
<dt>get_header ( [ NAME ] )</dt> 
<dd>If NAME is given it returns the SIP header for NAME. If no header exists returns (). If there is only one value for the header returns this value. In case of multiple values it returns a @list of all values, but if &quot;wantarray&quot; says, that the caller expects only a single value it will croak(). <p>If no NAME is given it will return a reference to a hash which contains all fields and has the format described in <b>new_from_parts</b>.</p> </dd> 
<dt>add_header ( NAME, VAL )</dt> 
<dd>Adds the header at the end of the SIP header. VAL can be a string or a reference to a list of strings.</dd> 
<dt>insert_header ( NAME, VAL )</dt> 
<dd>Like <b>add_header</b>, but the lines will be added on top of the header.</dd> 
<dt>del_header ( NAME )</dt> 
<dd>Delete all lines from header where the field name is NAME.</dd> 
<dt>set_header ( NAME, VAL )</dt> 
<dd>Replaces an existing header, like <b>del_header</b> followed by <b>add_header</b>.</dd> 
<dt>set_body ( VAL )</dt> 
<dd>Sets body to VAL, which can be string or object. The handling for body objects see <b>new_from_parts</b>.</dd> 
<dt>as_string</dt> 
<dd>Returns string representation of SIP packet.</dd> 
<dt>dump ( [ LEVEL ] )</dt> 
<dd>Returns dump of packet as string for debugging. The higher LEVEL is the more details one gets. At the moment a LEVEL of 0 gets a one-line summary and the rest the result from <b>as_string</b>.</dd> 
<dt>as_parts</dt> 
<dd>Returns Array with CODE|METHOD, TEXT|URI, \@HEADER and BODY like used in <b>new_from_parts</b>.</dd> 
<dt>sdp_body( [ SDP ] )</dt> 
<dd>Returns body as Net::SIP::SDP object if there is a body and the content-type is 'application/sdp' or empty. Will also find 'application/sdp' inside a 'multipart/mixed' body. <p>If body contains invalid SDP it raises an exception (e.g. <b>die()</b>).</p> <p>If the optional SDP argument is given, it is expected to be a Net::SIP::SDP object. This will be converted into a string and will replace an existing body (also inside multipart/mixed, leaving the rest untouched) or set a new body if none existed before.</p> </dd>
</dl> <h3>UNDOCUMENTED METHODS</h3>
<dl> 
<dt>get_header_hashval ( [ NAME ] )</dt> 
 
<dt>scan_header ( @ARG )</dt> 
 
<dt>clone</dt> 

</dl>
