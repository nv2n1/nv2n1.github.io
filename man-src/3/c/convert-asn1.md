---
title: "Convert::ASN1(3)"
name: "convert-asn1"
section: "3"
letter: "c"
url: "/docs/linux/man/3-convert-asn1/"
description: "Convert::ASN1 – ASN.1 Encode/Decode library"
---

<p>Convert::ASN1 – ASN.1 Encode/Decode library</p> <h2>VERSION</h2>
<p>version 0.34</p> <h2>SYNOPSIS</h2>
<pre><code>  use Convert::ASN1;
  $asn = Convert::ASN1-&gt;new;
  $asn-&gt;prepare(q&lt;
    [APPLICATION 7] SEQUENCE {
      int INTEGER,
      str OCTET STRING
    }
  &gt;);
  $pdu = $asn-&gt;encode( int =&gt; 7, str =&gt; "string");
  $out = $asn-&gt;decode($pdu);
  print $out-&gt;{int}," ",$out-&gt;{str},"\n";
  use Convert::ASN1 qw(:io);
  $peer   = asn_recv($sock,$buffer,0);
  $nbytes = asn_read($fh, $buffer);
  $nbytes = asn_send($sock, $buffer, $peer);
  $nbytes = asn_send($sock, $buffer);
  $nbytes = asn_write($fh, $buffer);
  $buffer = asn_get($fh);
  $yes    = asn_ready($fh)</code></pre><h2>DESCRIPTION</h2>
<p>Convert::ASN1 encodes and decodes ASN.1 data structures using BER/DER rules.</p> <h2>METHODS</h2> <h3>new ( [OPTIONS] )</h3>
<p>Constructor, creates a new object.</p>
<p>If given, <b>OPTIONS</b> are the same ones as for &quot;configure ( OPTIONS )&quot; below.</p> <h3>error ()</h3>
<p>Returns the last error.</p> <h3>configure ( OPTIONS )</h3>
<p>Configure options to control how Convert::ASN1 will perform various tasks. Options are passed as name-value pairs.</p>
<dl> 
<dt>encode</dt> 
<dd>Reference to a hash which contains various encode options.</dd> 
<dt>decode</dt> 
<dd>Reference to a hash which contains various decode options.</dd> 
<dt>encoding</dt> 
<dd>One of 'BER' or 'DER'. The default is 'BER'</dd> 
<dt>tagdefault</dt> 
<dd>One of 'EXPLICIT' or 'IMPLICIT'. Default tagging conventions are normally given in the ASN.1 module definition (not supported by the parser). The ASN.1 spec states EXPLICIT tagging is the default, but this option has IMPLICIT tagging default for backward compatibility reasons.</dd>
</dl>
<p>Encode options</p>
<dl> 
<dt>real</dt> 
<dd>Which encoding to use for real's. One of 'binary', 'nr1', 'nr2', 'nr3'</dd> 
<dt>time</dt> 
<dd>This controls how UTCTime and GeneralizedTime elements are encoded. The default is &quot;withzone&quot;.</dd>
</dl> <dl> 
<dt>utctime</dt> 
<dd>The value passed will be encoded without a zone, ie a UTC value.</dd> 
<dt>withzone</dt> 
<dd>The value will be encoded with a zone. By default it will be encoded using the local time offset. The offset may be set using the &quot;timezone&quot; configure option.</dd> 
<dt>raw</dt> 
<dd>The value passed should already be in the correct format and will be copied into the PDU as-is.</dd>
</dl> 
<dl> 
<dt>timezone</dt> 
<dd>By default UTCTime and GeneralizedTime will be encoded using the local time offset from UTC. This will over-ride that. It is an offset from UTC in seconds. This option can be overridden by passing a reference to a list of two values as the time value. The list should contain the time value and the offset from UTC in seconds.</dd> 
<dt>bigint</dt> 
<dd>If during encoding an value greater than 32 bits is discovered and is not already a big integer object, then the value will first be converted into a big integer object. This option controls the big integer class into which the objects will be blessed. The default is to use Math::BigInt</dd>
</dl>
<p>Decode options</p>
<dl> 
<dt>time</dt> 
<dd>This controls how a UTCTime or a GeneralizedTime element will be decoded. The default is &quot;utctime&quot;.</dd>
</dl> <dl> 
<dt>utctime</dt> 
<dd>The value returned will be a time value as returned by the &quot;time&quot; function.</dd> 
<dt>withzone</dt> 
<dd>The value returned will be a reference to an array of two values. The first is the same as with &quot;utctime&quot;, the second is the timezone offset, in seconds, that was used in the encoding.</dd> 
<dt>raw</dt> 
<dd>The value returned will be the raw encoding as extracted from the PDU.</dd>
</dl> 
<dl> 
<dt>bigint</dt> 
<dd>If during decoding any big integers are discovered (integers greater than 32 bits), they will be decoded into big integer objects. This option controls the big integer class into which the objects will be blessed. The default is to use Math::BigInt.</dd> 
<dt>null</dt> 
<dd>The value to decode ASN.1 NULL types into. If not set, it defaults to 1.</dd>
</dl> <h3>prepare ( ASN )</h3>
<p>Compile the given ASN.1 description which can be passed as a string or as a filehandle. The syntax used is very close to ASN.1, but has a few differences. If the ASN describes only one macro then encode/decode can be called on this object. If ASN describes more than one ASN.1 macro then &quot;find&quot; must be called. The method returns undef on error.</p> <h3>prepare_file ( ASNPATH )</h3>
<p>Compile the ASN.1 description to be read from the specified pathname.</p> <h3>find ( MACRO )</h3>
<p>Find a macro from a prepared ASN.1 description. Returns an object which can be used for encode/decode.</p> <h3>encode ( VARIABLES )</h3>
<p>Encode a PDU. Top-level variable are passed as name-value pairs, or as a reference to a hash containing them. Returns the encoded PDU, or undef on error.</p> <h3>decode ( PDU )</h3>
<p>Decode the PDU, returns a reference to a hash containing the values for the PDU. Returns undef if there was an error.</p> <h3>registeroid ( OID, HANDLER )</h3>
<p>Register a handler for all ASN.1 elements that are &quot;DEFINED BY&quot; the given OID.</p>
<p><b>HANDLER</b> must be a Convert::ASN1 object, e.g. as returned by &quot;find ( MACRO )&quot;.</p> <h3>registertype ( NAME, OID, HANDLER )</h3>
<p>Register a handler for all ASN.1 elements named &quot;NAME&quot;, that are &quot;DEFINED BY&quot; the given OID.</p>
<p><b>HANDLER</b> must be a Convert::ASN1 object, e.g. as returned by &quot;find ( MACRO )&quot;.</p> <h2>EXPORTS</h2>
<p>As well as providing an object interface for encoding/decoding PDUs Convert::ASN1 also provides the following functions.</p> <h3>IO Functions</h3>
<dl> 
<dt>asn_recv ( SOCK, BUFFER, FLAGS )</dt> 
<dd>Will read a single element from the socket SOCK into BUFFER. FLAGS may be MSG_PEEK as exported by &quot;Socket&quot;. Returns the address of the sender, or undef if there was an error. Some systems do not support the return of the peer address when the socket is a connected socket, in these cases the empty string will be returned. This is the same behaviour as the &quot;recv&quot; function in perl itself. <p>It is recommended that if the socket is of type SOCK_DGRAM then &quot;recv&quot; be called directly instead of calling &quot;asn_recv&quot;.</p> </dd> 
<dt>asn_read ( FH, BUFFER, OFFSET )</dt> 
 
<dt>asn_read ( FH, BUFFER )</dt> 
<dd>Will read a single element from the filehandle FH into BUFFER. Returns the number of bytes read if a complete element was read, -1 if an incomplete element was read or undef if there was an error. If OFFSET is specified then it is assumed that BUFFER already contains an incomplete element and new data will be appended starting at OFFSET. <p>If FH is a socket the asn_recv is used to read the element, so the same restriction applies if FH is a socket of type SOCK_DGRAM.</p> </dd> 
<dt>asn_send ( SOCK, BUFFER, FLAGS, TO )</dt> 
 
<dt>asn_send ( SOCK, BUFFER, FLAGS )</dt> 
<dd>Identical to calling &quot;send&quot;, see perlfunc</dd> 
<dt>asn_write ( FH, BUFFER )</dt> 
<dd>Identical to calling &quot;syswrite&quot; with 2 arguments, see perlfunc</dd> 
<dt>asn_get ( FH )</dt> 
<dd>&quot;asn_get&quot; provides buffered IO. Because it needs a buffer FH must be a GLOB or a reference to a GLOB. &quot;asn_get&quot; will use two entries in the hash element of the GLOB to use as its buffer:  <pre>  asn_buffer - input buffer
  asn_need   - number of bytes needed for the next element, if known
    </pre> <p>Returns an element or undef if there was an error.</p> </dd> 
<dt>asn_ready ( FH )</dt> 
<dd>&quot;asn_ready&quot; works with &quot;asn_get&quot;. It will return true if &quot;asn_get&quot; has already read enough data into the buffer to return a complete element.</dd>
</dl> <h3>Encode/Decode Functions</h3>
<dl> 
<dt>asn_tag ( CLASS, VALUE )</dt> 
<dd>Given <b>CLASS</b> and a <b>VALUE</b>, calculate an integer which when encoded will become the tag.</dd> 
<dt>asn_decode_tag ( TAG )</dt> 
<dd>Decode the given ASN.1 encoded &quot;TAG&quot;.</dd> 
<dt>asn_encode_tag ( TAG )</dt> 
<dd>Encode <b>TAG</b> value for encoding. We assume that the tag has been correctly generated with &quot;asn_tag ( CLASS, VALUE )&quot;.</dd> 
<dt>asn_decode_length ( LEN )</dt> 
<dd>Decode the given ASN.1 decoded &quot;LEN&quot;.</dd> 
<dt>asn_encode_length ( LEN )</dt> 
<dd>Encode the given &quot;LEN&quot; to its ASN.1 encoding.</dd>
</dl> <h3>Constants</h3>
<dl> 
<dt>ASN_BIT_STR</dt> 
 
<dt>ASN_BOOLEAN</dt> 
 
<dt>ASN_ENUMERATED</dt> 
 
<dt>ASN_GENERAL_TIME</dt> 
 
<dt>ASN_IA5_STR</dt> 
 
<dt>ASN_INTEGER</dt> 
 
<dt>ASN_NULL</dt> 
 
<dt>ASN_OBJECT_ID</dt> 
 
<dt>ASN_OCTET_STR</dt> 
 
<dt>ASN_PRINT_STR</dt> 
 
<dt>ASN_REAL</dt> 
 
<dt>ASN_SEQUENCE</dt> 
 
<dt>ASN_SET</dt> 
 
<dt>ASN_UTC_TIME</dt> 
 
<dt>ASN_APPLICATION</dt> 
 
<dt>ASN_CONTEXT</dt> 
 
<dt>ASN_PRIVATE</dt> 
 
<dt>ASN_UNIVERSAL</dt> 
 
<dt>ASN_PRIMITIVE</dt> 
 
<dt>ASN_CONSTRUCTOR</dt> 
 
<dt>ASN_LONG_LEN</dt> 
 
<dt>ASN_EXTENSION_ID</dt> 
 
<dt>ASN_BIT</dt> 

</dl> <h3>Debug Functions</h3>
<dl> 
<dt>asn_dump ( [FH,] BUFFER )</dt> 
<dd>Try to decode the given buffer as ASN.1 structure and dump it to the given file handle, or &quot;STDERR&quot; if the handle is not given.</dd> 
<dt>asn_hexdump ( FH, BUFFER )</dt> 

</dl> <h2>EXPORT TAGS</h2>
<dl> 
<dt>:all</dt> 
<dd>All exported functions</dd> 
<dt>:const</dt> 
<dd>ASN_BOOLEAN, ASN_INTEGER, ASN_BIT_STR, ASN_OCTET_STR, ASN_NULL, ASN_OBJECT_ID, ASN_REAL, ASN_ENUMERATED, ASN_SEQUENCE, ASN_SET, ASN_PRINT_STR, ASN_IA5_STR, ASN_UTC_TIME, ASN_GENERAL_TIME, ASN_UNIVERSAL, ASN_APPLICATION, ASN_CONTEXT, ASN_PRIVATE, ASN_PRIMITIVE, ASN_CONSTRUCTOR, ASN_LONG_LEN, ASN_EXTENSION_ID, ASN_BIT</dd> 
<dt>:debug</dt> 
<dd>asn_dump, asn_hexdump</dd> 
<dt>:io</dt> 
<dd>asn_recv, asn_send, asn_read, asn_write, asn_get, asn_ready</dd> 
<dt>:tag</dt> 
<dd>asn_tag, asn_decode_tag, asn_encode_tag, asn_decode_length, asn_encode_length</dd>
</dl> <h2>MAPPING ASN.1 TO PERL</h2>
<p>Every element in the ASN.1 definition has a name, in perl a hash is used with these names as an index and the element value as the hash value.</p>

<pre>  # ASN.1
  int INTEGER,
  str OCTET STRING
  # Perl
  { int =&gt; 5, str =&gt; &quot;text&quot; }
</pre>
<p>In the case of a SEQUENCE, SET or CHOICE then the value in the namespace will be a hash reference which will be the namespace for the elements with that element.</p>

<pre>  # ASN.1
  int INTEGER,
  seq SEQUENCE {
    str OCTET STRING,
    bool BOOLEAN
  }
  # Perl
  { int =&gt; 5, seq =&gt; { str =&gt; &quot;text&quot;, bool =&gt; 1}}
</pre>
<p>If the element is a SEQUENCE OF, or SET OF, then the value in the namespace will be an array reference. The elements in the array will be of the type expected by the type following the OF. For example with &quot;SEQUENCE OF STRING&quot; the array would contain strings. With &quot;SEQUENCE OF SEQUENCE { ... }&quot; the array will contain hash references which will be used as namespaces</p>

<pre>  # ASN.1
  int INTEGER,
  str SEQUENCE OF OCTET STRING
  # Perl
  { int =&gt; 5, str =&gt; [ &quot;text1&quot;, &quot;text2&quot;]}
  # ASN.1
  int INTEGER,
  str SEQUENCE OF SEQUENCE {
    type OCTET STRING,
    value INTEGER
  }
  # Perl
  { int =&gt; 5, str =&gt; [
    { type =&gt; &quot;abc&quot;, value =&gt; 4 },
    { type =&gt; &quot;def&quot;, value =&gt; -1 },
  ]}
</pre>
<p>Finally, if you wish to pre-parse ASN.1 and hold it to include inline in your PDU, you can coerce it into the ASN.1 spec by defining the value as ANY in the schema, and then pass the pre encoded value inline.</p>

<pre>  # ASN.1
  int INTEGER,
  str OCTET STRING,
  pre ANY
  # Perl
  { int =&gt; 5, str =&gt; &quot;text&quot;, pre=&gt;&quot;\x03\x03\x00\x0a\x05&quot; }
</pre>
<p>passes a pre-encoded BIT STRING instance as hex text. -But it could be a previous run of $obj-&gt;<b>encode()</b> from another run held in some variable.</p> <h3>Exceptions</h3>
<p>There are some exceptions where Convert::ASN1 does not require an element to be named. These are SEQUENCE {...}, SET {...} and CHOICE. In each case if the element is not given a name then the elements inside the {...} will share the same namespace as the elements outside of the {...}.</p> <h2>TODO</h2>
<ul> <li>XS implementation.</li> <li>More documentation.</li> <li>More tests.</li>
</ul> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@cpan.org&gt;</p> <h2>SUPPORT</h2>
<p>Report issues via github at https://github.com/gbarr/perl-Convert-ASN1/issues</p>
<p>To contribute I encourage you to create a git fork of the repository at https://github.com/gbarr/perl-Convert-ASN1 do you work on a fresh branch created from master and submit a pull request</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2012 Graham Barr &lt;gbarr@cpan.org&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
