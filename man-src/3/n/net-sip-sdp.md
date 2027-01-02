---
title: "Net::SIP::SDP(3)"
name: "net-sip-sdp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip-sdp/"
description: "Net::SIP::SDP – Parsing and manipulation of SDP data for SIP"
---

<p>Net::SIP::SDP – Parsing and manipulation of SDP data for SIP</p> <h2>SYNOPSIS</h2>
<pre><code>  my $sdp = Net::SIP::SDP-&gt;new( sdp_string );
  my @media = $sdp-&gt;get_media;</code></pre><h2>DESCRIPTION</h2>
<p>Net::SIP::SDP can parse and manipulate SDP data.</p>
<p>It's not a general purpose SDP class (like Net::SDP) but designed to work with SDP data contained in SIP packets and for easy extraction and manipulation (for NAT etc) of media information contained in the SDP.</p>
<p>The class is also designed for easy creation of SDP bodies in the context of the rest of Net::SIP::*.</p> <h2>EXAMPLES</h2>
<pre>  # creation based on media data
  my $sdp = Net::SIP::SDP-&gt;new(
        { addr =&gt; '192.168.0.1' },
        { port =&gt; 2012, proto =&gt; 'RTP/AVP', media =&gt; 'audio', fmt =&gt; 0 },
        { port =&gt; 2014, proto =&gt; 'RTP/AVP', media =&gt; 'video', fmt =&gt; 0 },
  );
  # parse from string
  my $sdp = Net::SIP::SDP-&gt;new( sdp_string );
  # extract all media data
  my @media = $sdp-&gt;get_media;
  # and replace them with new addr + port (for NAT)
  my @new_media,;
  foreach (@media) {
        my ($port,@socks) = create_rtp_sockets( '192.168.178.1', $_-&gt;{range} );
        push @new_media, [ '192.168.178.1', $port ];
        ...
  }
  $sdp-&gt;replace_media_listen( @new_media );
</pre> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>Default constructor. Depending on kind of arguments branches into <b>new_from_string</b> or <b>new_from_parts</b>. See there.</dd> 
<dt>new_from_string ( STRING )</dt> 
<dd>Creates object from STRING containing the SDP data. Raises an exception (e.g. <b>die()</b>) if SDP is invalid.</dd> 
<dt>new_from_parts ( \%GLOBAL, @MEDIA )</dt> 
<dd>Creates object from specification. %GLOBAL describes the global keys, usually only a common &quot;addr&quot; for all media but any of the keys defined in RFC2327 can be used. <p>@MEDIA is a list of hash references, one hash for each media part. These hashes can contain as keys the one-letter keys specified in RFC2327 and/or special keys for constructing the 'c' and 'm' line:</p> </dd>
</dl> <dl> 
<dt>addr - The address, used in the 'c' line.</dt> 
 
<dt>port - The port number</dt> 
 
<dt>range - Range of ports, for RTP/AVP defaults to 2, else 1</dt> 
 
<dt>media - The media typ, e.g. 'audio','video',...</dt> 
 
<dt>proto - Transport protocol, usually 'RTP/AVP' or 'udp'</dt> 

</dl> <p>If the SDP should contain multiple values for the same key in the same media section on can specify the value for the key as a \@list instead of a string (this is often the case for 'a' lines).</p> <h2>METHODS</h2>
<dl> 
<dt>as_string</dt> 
<dd>Returns string representation for object.</dd> 
<dt>content_type</dt> 
<dd>Returns 'application/sdp'</dd> 
<dt>get_media</dt> 
<dd>Returns list of all media described in the SDP. If the caller expects an array the result will be a list, otherwise a reference to a list. <p>Each element of the list is a hash with the following keys:</p> </dd>
</dl> <dl> 
<dt>addr - IP4/IP6 address for media</dt> 
 
<dt>port - Start port</dt> 
 
<dt>range - Range for ports</dt> 
 
<dt>proto - Media proto, usually 'RTP/AVP' or 'udp'</dt> 
 
<dt>media - Media typ, usually 'audio', 'video' or 'data'</dt> 
 
<dt>fmt - Format info from media line as \@list, e.g &quot;[ 0,10,5 ]&quot;.</dt> 
 
<dt>lines - All lines from media description as \@list of [ key,value ].</dt> 

</dl> <p><b>WARNING!</b> You should never manipulate the values you got from this function, because this might affect the objects internals.</p> <dl> 
<dt>replace_media_listen ( NEW_MEDIA )</dt> 
<dd>Replaces the exisisting media in the object with new media. Useful for NAT. <p>NEW_MEDIA is ether an array or a reference to an array. Each element in the list consists of the new [ addr,port ] mapping for the matching media entry.</p> <p>The number of entries in the list should be the same as the number of media entries in the object ( see <b>get_media</b> ). If this is not the case it will die().</p> </dd> 
<dt>name2int ( NAME, INDEX )</dt> 
<dd>Returns the RTP payload id for NAME (e.g. &quot;telephone-event/8000&quot;). INDEX is the index into the list of media information, matching the list returned from get_media. INDEX can also be 'audio','video'.., which will then lookup at the first matching entry in the media list.</dd>
</dl>
