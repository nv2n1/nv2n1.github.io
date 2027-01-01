---
title: "Frontier::Client(3)"
name: "frontier-client"
section: "3"
letter: "f"
url: "/docs/linux/man/3-frontier-client/"
description: "Frontier::Client – issue Frontier XML RPC requests to a server"
---

<p>Frontier::Client – issue Frontier XML RPC requests to a server</p> <h2>SYNOPSIS</h2>
<pre><code> use Frontier::Client;
 $server = Frontier::Client-&gt;new( I&lt;OPTIONS&gt; );
 $result = $server-&gt;call($method, @args);
 $boolean = $server-&gt;boolean($value);
 $date_time = $server-&gt;date_time($value);
 $base64 = $server-&gt;base64($value);
 $value = $boolean-&gt;value;
 $value = $date_time-&gt;value;
 $value = $base64-&gt;value;</code></pre><h2>DESCRIPTION</h2>
<p><i>Frontier::Client</i> is an XML-RPC client over HTTP. <i>Frontier::Client</i> instances are used to make calls to XML-RPC servers and as shortcuts for creating XML-RPC special data types.</p> <h2>METHODS</h2>
<dl> 
<dt>new( <i>OPTIONS</i> )</dt> 
<dd>Returns a new instance of <i>Frontier::Client</i> and associates it with an XML-RPC server at a URL. <i>OPTIONS</i> may be a list of key, value pairs or a hash containing the following parameters:</dd>
</dl> <dl> 
<dt>url</dt> 
<dd>The URL of the server. This parameter is required. For example:  <pre> $server = Frontier::Client-&gt;new( 'url' =&gt; 'http://betty.userland.com/RPC2' );
    </pre> </dd> 
<dt>proxy</dt> 
<dd>A URL of a proxy to forward XML-RPC calls through.</dd> 
<dt>encoding</dt> 
<dd>The XML encoding to be specified in the XML declaration of outgoing RPC requests. Incoming results may have a different encoding specified; XML::Parser will convert incoming data to UTF-8. The default outgoing encoding is none, which uses XML 1.0's default of UTF-8. For example:  <pre> $server = Frontier::Client-&gt;new( 'url' =&gt; 'http://betty.userland.com/RPC2',
                                  'encoding' =&gt; 'ISO-8859-1' );
    </pre> </dd> 
<dt>use_objects</dt> 
<dd>If set to a non-zero value will convert incoming &lt;i4&gt;, &lt;float&gt;, and &lt;string&gt; values to objects instead of scalars. See <b>int()</b>, <b>float()</b>, and <b>string()</b> below for more details.</dd> 
<dt>debug</dt> 
<dd>If set to a non-zero value will print the encoded XML request and the XML response received.</dd>
</dl> 
<dl> 
<dt>call($method, @args)</dt> 
<dd>Forward a procedure call to the server, either returning the value returned by the procedure or failing with exception. `$method' is the name of the server method, and `@args' is a list of arguments to pass. Arguments may be Perl hashes, arrays, scalar values, or the XML-RPC special data types below.</dd> 
<dt>boolean( $value )</dt> 
 
<dt>date_time( $value )</dt> 
 
<dt>base64( $base64 )</dt> 
<dd>The methods `&quot;boolean()&quot;', `&quot;date_time()&quot;', and `&quot;base64()&quot;' create and return XML-RPC-specific datatypes that can be passed to `&quot;call()&quot;'. Results from servers may also contain these datatypes. The corresponding package names (for use with `&quot;ref()&quot;', for example) are `&quot;Frontier::RPC2::Boolean&quot;', `&quot;Frontier::RPC2::DateTime::ISO8601&quot;', and `&quot;Frontier::RPC2::Base64&quot;'. <p>The value of boolean, date/time, and base64 data can be set or returned using the `&quot;value()&quot;' method. For example:</p>  <pre>  # To set a value:
  $a_boolean-&gt;value(1);
  # To retrieve a value
  $base64 = $base64_xml_rpc_data-&gt;value();
    </pre> <p>Note: `&quot;base64()&quot;' does <i>not</i> encode or decode base64 data for you, you must use MIME::Base64 or similar module for that.</p> </dd> 
<dt>int( 42 );</dt> 
 
<dt>float( 3.14159 );</dt> 
 
<dt>string( &quot;Foo&quot; );</dt> 
<dd>By default, you may pass ordinary Perl values (scalars) to be encoded. RPC2 automatically converts them to XML-RPC types if they look like an integer, float, or as a string. This assumption causes problems when you want to pass a string that looks like &quot;0096&quot;, RPC2 will convert that to an &lt;i4&gt; because it looks like an integer. With these methods, you could now create a string object like this:  <pre>  $part_num = $server-&gt;string(&quot;0096&quot;);
    </pre> <p>and be confident that it will be passed as an XML-RPC string. You can change and retrieve values from objects using <b>value()</b> as described above.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>Frontier::RPC2</b>(3)</p>
<p>&lt;http://www.scripting.com/frontier5/xml/code/rpc.html&gt;</p> <h2>AUTHOR</h2>
<p>Ken MacLeod &lt;ken@bitsko.slc.ut.us&gt;</p>
