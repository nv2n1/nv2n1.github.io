---
title: "Frontier::RPC2(3)"
name: "frontier-rpc2"
section: "3"
letter: "f"
url: "/docs/linux/man/3-frontier-rpc2/"
description: "Frontier::RPC2 – encode/decode RPC2 format XML"
---

<p>Frontier::RPC2 – encode/decode RPC2 format XML</p> <h2>SYNOPSIS</h2>
<pre><code> use Frontier::RPC2;
 $coder = Frontier::RPC2-&gt;new;
 $xml_string = $coder-&gt;encode_call($method, @args);
 $xml_string = $coder-&gt;encode_response($result);
 $xml_string = $coder-&gt;encode_fault($code, $message);
 $call = $coder-&gt;decode($xml_string);
 $response_xml = $coder-&gt;serve($request_xml, $methods);
 $boolean_object = $coder-&gt;boolean($boolean);
 $date_time_object = $coder-&gt;date_time($date_time);
 $base64_object = $coder-&gt;base64($base64);
 $int_object = $coder-&gt;int(42);
 $float_object = $coder-&gt;float(3.14159);
 $string_object = $coder-&gt;string("Foo");</code></pre><h2>DESCRIPTION</h2>
<p><i>Frontier::RPC2</i> encodes and decodes XML RPC calls.</p>
<dl> 
<dt>$coder = Frontier::RPC2-&gt;new( <i>OPTIONS</i> )</dt> 
<dd>Create a new encoder/decoder. The following option is supported:</dd>
</dl> <dl> 
<dt>encoding</dt> 
<dd>The XML encoding to be specified in the XML declaration of encoded RPC requests or responses. Decoded results may have a different encoding specified; XML::Parser will convert decoded data to UTF-8. The default encoding is none, which uses XML 1.0's default of UTF-8. For example:  <pre> $server = Frontier::RPC2-&gt;new( 'encoding' =&gt; 'ISO-8859-1' );
    </pre> </dd> 
<dt>use_objects</dt> 
<dd>If set to a non-zero value will convert incoming &lt;i4&gt;, &lt;float&gt;, and &lt;string&gt; values to objects instead of scalars. See <b>int()</b>, <b>float()</b>, and <b>string()</b> below for more details.</dd>
</dl> 
<dl> 
<dt>$xml_string = $coder-&gt;encode_call($method, @args)</dt> 
<dd>`&quot;encode_call&quot;' converts a method name and it's arguments into an RPC2 `&quot;methodCall&quot;' element, returning the XML fragment.</dd> 
<dt>$xml_string = $coder-&gt;encode_response($result)</dt> 
<dd>`&quot;encode_response&quot;' converts the return value of a procedure into an RPC2 `&quot;methodResponse&quot;' element containing the result, returning the XML fragment.</dd> 
<dt>$xml_string = $coder-&gt;encode_fault($code, $message)</dt> 
<dd>`&quot;encode_fault&quot;' converts a fault code and message into an RPC2 `&quot;methodResponse&quot;' element containing a `&quot;fault&quot;' element, returning the XML fragment.</dd> 
<dt>$call = $coder-&gt;decode($xml_string)</dt> 
<dd>`&quot;decode&quot;' converts an XML string containing an RPC2 `&quot;methodCall&quot;' or `&quot;methodResponse&quot;' element into a hash containing three members, `&quot;type&quot;', `&quot;value&quot;', and `&quot;method_name&quot;'. `&quot;type&quot;' is one of `&quot;call&quot;', `&quot;response&quot;', or `&quot;fault&quot;'. `&quot;value&quot;' is array containing the parameters or result of the RPC. For a `&quot;call&quot;' type, `&quot;value&quot;' contains call's parameters and `&quot;method_name&quot;' contains the method being called. For a `&quot;response&quot;' type, the `&quot;value&quot;' array contains call's result. For a `&quot;fault&quot;' type, the `&quot;value&quot;' array contains a hash with the two members `&quot;faultCode&quot;' and `&quot;faultMessage&quot;'.</dd> 
<dt>$response_xml = $coder-&gt;serve($request_xml, $methods)</dt> 
<dd>`&quot;serve&quot;' decodes `$request_xml', looks up the called method name in the `$methods' hash and calls it, and then encodes and returns the response as XML.</dd> 
<dt>$boolean_object = $coder-&gt;boolean($boolean);</dt> 
 
<dt>$date_time_object = $coder-&gt;date_time($date_time);</dt> 
 
<dt>$base64_object = $coder-&gt;base64($base64);</dt> 
<dd>These methods create and return XML-RPC-specific datatypes that can be passed to the encoder. The decoder may also return these datatypes. The corresponding package names (for use with `&quot;ref()&quot;', for example) are `&quot;Frontier::RPC2::Boolean&quot;', `&quot;Frontier::RPC2::DateTime::ISO8601&quot;', and `&quot;Frontier::RPC2::Base64&quot;'. <p>You can change and retrieve the value of boolean, date/time, and base64 data using the `&quot;value&quot;' method of those objects, i.e.:</p>  <pre>  $boolean = $boolean_object-&gt;value;
  $boolean_object-&gt;value(1);
    </pre> <p>Note: `&quot;base64()&quot;' does <i>not</i> encode or decode base64 data for you, you must use MIME::Base64 or similar module for that.</p> </dd> 
<dt>$int_object = $coder-&gt;int(42);</dt> 
 
<dt>$float_object = $coder-&gt;float(3.14159);</dt> 
 
<dt>$string_object = $coder-&gt;string(&quot;Foo&quot;);</dt> 
<dd>By default, you may pass ordinary Perl values (scalars) to be encoded. RPC2 automatically converts them to XML-RPC types if they look like an integer, float, or as a string. This assumption causes problems when you want to pass a string that looks like &quot;0096&quot;, RPC2 will convert that to an &lt;i4&gt; because it looks like an integer. With these methods, you could now create a string object like this:  <pre>  $part_num = $coder-&gt;string(&quot;0096&quot;);
    </pre> <p>and be confident that it will be passed as an XML-RPC string. You can change and retrieve values from objects using <b>value()</b> as described above.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Frontier::Daemon</b>(3), <b>Frontier::Client</b>(3)</p>
<p>&lt;http://www.scripting.com/frontier5/xml/code/rpc.html&gt;</p> <h2>AUTHOR</h2>
<p>Ken MacLeod &lt;ken@bitsko.slc.ut.us&gt;</p>
