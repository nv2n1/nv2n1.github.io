---
title: "BER(3)"
name: "ber"
section: "3"
letter: "b"
url: "/docs/linux/man/3-ber/"
description: "BER – Basic Encoding Rules (BER) of Abstract Syntax Notation One (ASN.1)"
---

<p>BER – Basic Encoding Rules (BER) of Abstract Syntax Notation One (ASN.1)</p> <h2>SYNOPSIS</h2>
<pre><code>    use BER;
    $encoded = encode_sequence (encode_int (123), encode_string ("foo"));
    ($i, $s) = decode_by_template ($encoded, "%{%i%s");
    # $i will now be 123, $s the string "foo".</code></pre><h2>DESCRIPTION</h2>
<p>This is a simple library to encode and decode data using the Basic Encoding Rules (BER) of Abstract Syntax Notation One (ASN.1). It does not claim to be a complete implementation of the standard, but implements enough of the BER standard to encode and decode SNMP messages.</p> <h2>VARIABLES</h2> <h3>$pretty_print_timeticks (default: 1)</h3>
<p>If non-zero (the default), &quot;pretty_print&quot; will convert TimeTicks to &quot;human readable&quot; strings containing days, hours, minutes and seconds.</p>
<p>If the variable is zero, &quot;pretty_print&quot; will simply return an unsigned integer representing hundredths of seconds. If you prefer this, bind $pretty_print_timeticks to zero.</p> <h3>$errmsg - error message from last failed operation.</h3>
<p>When they encounter errors, the routines in this module will generally return &quot;undef&quot;) and leave an informative error message in $errmsg).</p> <h2>METHODS</h2> <h3><b>encode_int_0()</b> - encode the integer 0.</h3>
<p>This is functionally identical to encode_int(0).</p> <h3><b>encode_int()</b> - encode an integer using the generic &quot;integer&quot; type tag.</h3> <h3><b>encode_uinteger32()</b> - encode an integer using the SNMP UInteger32 tag.</h3> <h3><b>encode_counter32()</b> - encode an integer using the SNMP Counter32 tag.</h3> <h3><b>encode_counter64()</b> - encode an integer using the SNMP Counter64 tag.</h3> <h3><b>encode_gauge32()</b> - encode an integer using the SNMP Gauge32 tag.</h3> <h3><b>encode_oid()</b> - encode an object ID, passed as a list of sub-IDs.</h3>
<pre>    $encoded = encode_oid (1,3,6,1,...);
</pre> <h3><b>encode_null()</b> - encode a null object.</h3>
<p>This is used e.g. in binding lists for variables that don't have a value (yet)</p> <h3><b>encode_sequence()</b></h3> <h3><b>encode_tagged_sequence()</b></h3>
<pre>    $encoded = encode_sequence (encoded1, encoded2, ...);
    $encoded = encode_tagged_sequence (tag, encoded1, encoded2, ...);
</pre>
<p>Take already encoded values, and extend them to an encoded sequence. &quot;encoded_sequence&quot; uses the generic sequence tag, while with &quot;encode_tagged_sequence&quot; you can specify your own tag.</p> <h3><b>encode_string()</b> - encode a Perl string as an OCTET STRING.</h3> <h3><b>encode_ip_address()</b> - encode an IPv4 address.</h3>
<p>This can either be passed as a four-octet sequence in <b>network byte</b> <b>order</b>, or as a text string in dotted-quad notation, e.g. &quot;192.0.2.234&quot;.</p> <h3><b>encode_timeticks()</b> - encode an integer as a &quot;TimeTicks&quot; object.</h3>
<p>The integer should count hundredths of a second since the epoch defined by &quot;sysUpTime.0&quot;.</p> <h3><b>pretty_print()</b> - convert an encoded byte sequence into human-readable form.</h3>
<p>This function can be extended by registering pretty-printing methods for specific type codes. Most BER type codes used in SNMP already have such methods pre-registered by default. See &quot;register_pretty_printer&quot; for how new methods can be added.</p> <h3><b>hex_string()</b> - convert OCTET STRING to hexadecimal notation.</h3> <h3><b>hex_string_of_type()</b> - convert octet string to hex, and check type against given tag.</h3> <h3><b>decode_by_template()</b> - decode complex object according to a template.</h3>
<pre>    ($var1, ...) = decode_by_template ($pdu, $template, ...);
</pre>
<p>The template can contain various %X directives. Some directives consume additional arguments following the template itself. Most directives will cause values to be returned. The values are returned as a sequence in the order of the directives that generated them.</p>
<dl> 
<dt>%{ - decode sequence.</dt> 
<dd>This doesn't assign any return value, just checks and skips the tag/length fields of the sequence. By default, the tag should be the generic sequence tag, but a tag can also be specified in the directive. The directive can either specify the tag as a prefix, e.g. &quot;%99{&quot; will require a sequence tag of 99, or if the directive is given as &quot;%*{&quot;, the tag will be taken from the next argument.</dd> 
<dt>%s - decode string</dt> 
 
<dt>%i - decode integer</dt> 
 
<dt>%u - decode unsigned integer</dt> 
 
<dt>%O - decode Object ID (OID)</dt> 
 
<dt>%A - decode IPv4 address</dt> 
 
<dt>%@ - assigns the remaining undecoded part of the PDU to the next return value.</dt> 

</dl> <h3><b>decode_sequence()</b> - Split sequence into components.</h3>
<pre>    ($first, $rest) = decode_sequence ($pdu);
</pre>
<p>Checks whether the PDU has a sequence type tag and a plausible length field. Splits the initial element off the list, and returns both this and the remainder of the PDU.</p> <h3><b>register_pretty_printer()</b> - register pretty-printing methods for typecodes.</h3>
<p>This function takes a hashref that specifies functions to call when the specified value type is being printed. It returns the number of functions that were registered.</p> <h2>AUTHORS</h2>
<p>Created by: Simon Leinen &lt;simon.leinen@switch.ch&gt;</p>
<p>Contributions and fixes by:</p>
<dl> 
<dt>Andrzej Tobola &lt;san@iem.pw.edu.pl&gt;: Added long String decode</dt> 
 
<dt>Tobias Oetiker &lt;tobi@oetiker.ch&gt;: Added 5 Byte Integer decode ...</dt> 
 
<dt>Dave Rand &lt;dlr@Bungi.com&gt;: Added &quot;SysUpTime&quot; decode</dt> 
 
<dt>Philippe Simonet &lt;sip00@vg.swissptt.ch&gt;: Support larger subids</dt> 
 
<dt>Yufang HU &lt;yhu@casc.com&gt;: Support even larger subids</dt> 
 
<dt>Mike Mitchell &lt;Mike.Mitchell@sas.com&gt;: New generalized encode_int()</dt> 
 
<dt>Mike Diehn &lt;mdiehn@mindspring.net&gt;: encode_ip_address()</dt> 
 
<dt>Rik Hoorelbeke &lt;rik.hoorelbeke@pandora.be&gt;: encode_oid() fix</dt> 
 
<dt>Brett T Warden &lt;wardenb@eluminant.com&gt;: pretty &quot;UInteger32&quot;</dt> 
 
<dt>Bert Driehuis &lt;driehuis@playbeing.org&gt;: Handle SNMPv2 exception codes</dt> 
 
<dt>Jakob Ilves (/IlvJa) &lt;jakob.ilves@oracle.com&gt;: PDU decoding</dt> 
 
<dt>Jan Kasprzak &lt;kas@informatics.muni.cz&gt;: Fix for PDU syntax check</dt> 
 
<dt>Milen Pavlov &lt;milen@batmbg.com&gt;: Recognize variant length for ints</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995-2009, Simon Leinen.</p>
<p>This program is free software; you can redistribute it under the &quot;Artistic License 2.0&quot; included in this distribution (file &quot;Artistic&quot;).</p>
