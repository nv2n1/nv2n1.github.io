---
title: "Apache2::RequestIO(3)"
name: "apache2-requestio"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-requestio/"
description: "Apache2::RequestIO – Perl API for Apache request record IO"
---

<p>Apache2::RequestIO – Perl API for Apache request record IO</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::RequestIO ();
  
  $rc = $r-&gt;discard_request_body();
  
  $r-&gt;print("foo", "bar");
  $r-&gt;puts("foo", "bar"); # same as print, but no flushing
  $r-&gt;printf("%s $d", "foo", 5);
  
  $r-&gt;read($buffer, $len);
  
  $r-&gt;rflush();
  
  $r-&gt;sendfile($filename);
  
  $r-&gt;write("foobartarcar", 3, 5);</code></pre><h2>Description</h2>
<p>&quot;Apache2::RequestIO&quot; provides the API to perform IO on the Apache request object.</p> <h2>API</h2>
<p>&quot;Apache2::RequestIO&quot; provides the following functions and/or methods:</p> <h3>&quot;discard_request_body&quot;</h3>
<p>In HTTP/1.1, any method can have a body. However, most GET handlers wouldn't know what to do with a request body if they received one. This helper routine tests for and reads any message body in the request, simply discarding whatever it receives. We need to do this because failing to read the request body would cause it to be interpreted as the next request on a persistent connection.</p>

<pre>  $rc = $r-&gt;discard_request_body();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>&quot;APR::Const status constant&quot; if request is malformed, &quot;Apache2::Const::OK&quot; otherwise.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Since we return an error status if the request is malformed, this routine should be called at the beginning of a no-body handler, e.g.,</p>

<pre>   use Apache2::Const -compile =&gt; qw(OK);
   $rc = $r-&gt;discard_request_body;
   return $rc if $rc != Apache2::Const::OK;
</pre> <h3>&quot;print&quot;</h3>
<p>Send data to the client.</p>

<pre>  $cnt = $r-&gt;print(@msg);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: @msg ( ARRAY )</dt> 
<dd>Data to send</dd> 
<dt>ret: $cnt ( number )</dt> 
<dd>How many bytes were sent (or buffered). If zero bytes were sent, &quot;print&quot; will return 0E0, or &quot;zero but true,&quot; which will still evaluate to 0 in a numerical context.</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>The data is flushed only if STDOUT stream's $| is true. Otherwise it's buffered up to the size of the buffer, flushing only excessive data.</p> <h3>&quot;printf&quot;</h3>
<p>Format and send data to the client (same as &quot;printf&quot;).</p>

<pre>  $cnt = $r-&gt;printf($format, @args);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $format ( string )</dt> 
<dd>Format string, as in the Perl core &quot;printf&quot; function.</dd> 
<dt>arg2: @args ( ARRAY )</dt> 
<dd>Arguments to be formatted, as in the Perl core &quot;printf&quot; function.</dd> 
<dt>ret: $cnt ( number )</dt> 
<dd>How many bytes were sent (or buffered)</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>The data is flushed only if STDOUT stream's $| is true. Otherwise it's buffered up to the size of the buffer, flushing only excessive data.</p> <h3>&quot;puts&quot;</h3>
<p>Send data to the client</p>

<pre>  $cnt = $r-&gt;puts(@msg);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: @msg ( ARRAY )</dt> 
<dd>Data to send</dd> 
<dt>ret: $cnt ( number )</dt> 
<dd>How many bytes were sent (or buffered)</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>puts() is similar to print(), but it won't attempt to flush data, no matter what the value of STDOUT stream's $| is. Therefore assuming that STDOUT stream's $| is true, this method should be a tiny bit faster than print(), especially if small strings are printed.</p> <h3>&quot;read&quot;</h3>
<p>Read data from the client.</p>

<pre>  $cnt = $r-&gt;read($buffer, $len);
  $cnt = $r-&gt;read($buffer, $len, $offset);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $buffer ( SCALAR )</dt> 
<dd>The buffer to populate with the read data</dd> 
<dt>arg2: $len ( number )</dt> 
<dd>How many bytes to attempt to read</dd> 
<dt>opt arg3: $offset ( number )</dt> 
<dd>If a non-zero $offset is specified, the read data will be placed at that offset in the $buffer. <p>META: negative offset and \0 padding are not supported at the moment</p> </dd> 
<dt>ret: $cnt ( number )</dt> 
<dd>How many characters were actually read</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method shares a lot of similarities with the Perl core read() function. The main difference in the error handling, which is done via &quot;APR::Error exceptions&quot;</p> <h3>&quot;rflush&quot;</h3>
<p>Flush any buffered data to the client.</p>

<pre>  $r-&gt;rflush();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Unless STDOUT stream's $| is false, data sent via &quot;$r-&gt;print()&quot; is buffered. This method flushes that data to the client.</p> <h3>&quot;sendfile&quot;</h3>
<p>Send a file or a part of it</p>

<pre>  $rc = $r-&gt;sendfile($filename);
  $rc = $r-&gt;sendfile($filename, $offset);
  $rc = $r-&gt;sendfile($filename, $offset, $len);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $filename ( string )</dt> 
<dd>The full path to the file (using &quot;/&quot; on all systems)</dd> 
<dt>opt arg2: $offset ( integer )</dt> 
<dd>Offset into the file to start sending. <p>No offset is used if $offset is not specified.</p> </dd> 
<dt>opt arg3: $len ( integer )</dt> 
<dd>How many bytes to send. <p>If not specified the whole file is sent (or a part of it, if $offset if specified)</p> </dd> 
<dt>ret: $rc ( &quot;APR::Const status constant&quot; )</dt> 
<dd>On success, &quot;APR::Const::SUCCESS&quot; is returned. <p>In case of a failure -- a failure code is returned, in which case normally it should be returned to the caller.</p> </dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
<dd>Exceptions are thrown only when this function is called in the VOID context. So if you don't want to handle the errors, just don't ask for a return value and the function will handle all the errors on its own.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;write&quot;</h3>
<p>Send partial string to the client</p>

<pre>  $cnt = $r-&gt;write($buffer);
  $cnt = $r-&gt;write($buffer, $len);
  $cnt = $r-&gt;write($buffer, $len, $offset);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $buffer ( SCALAR )</dt> 
<dd>The string with data</dd> 
<dt>opt arg2: $len ( SCALAR )</dt> 
<dd>How many bytes to send. If not specified, or -1 is specified, all the data in $buffer (or starting from $offset) will be sent.</dd> 
<dt>opt arg3: $offset ( number )</dt> 
<dd>Offset into the $buffer string.</dd> 
<dt>ret: $cnt ( number )</dt> 
<dd>How many bytes were sent (or buffered)</dd> 
<dt>excpt: &quot;APR::Error&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Examples:</p>
<p>Assuming that we have a string:</p>

<pre>  $string = &quot;123456789&quot;;
</pre>
<p>Then:</p>

<pre>  $r-&gt;write($string);
</pre>
<p>sends:</p>

<pre>  123456789
</pre>
<p>Whereas:</p>

<pre>  $r-&gt;write($string, 3);
</pre>
<p>sends:</p>

<pre>  123
</pre>
<p>And:</p>

<pre>  $r-&gt;write($string, 3, 5);
</pre>
<p>sends:</p>

<pre>  678
</pre>
<p>Finally:</p>

<pre>  $r-&gt;write($string, -1, 5);
</pre>
<p>sends:</p>

<pre>  6789
</pre> <h2>TIE Interface</h2>
<p>The TIE interface implementation. This interface is used for HTTP request handlers, when running under &quot;SetHandler perl-script&quot; and Perl doesn't have perlio enabled.</p>
<p>See the <i>perltie</i> manpage for more information.</p> <h3>&quot;BINMODE&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>NoOP</p>
<p>See the <i>binmode</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;CLOSE&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>NoOP</p>
<p>See the <i>close</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;FILENO&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the <i>fileno</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;GETC&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the <i>getc</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;OPEN&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the <i>open</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;PRINT&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the <i>print</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;PRINTF&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the <i>printf</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;READ&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the <i>read</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;TIEHANDLE&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the <i>tie</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;UNTIE&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>NoOP</p>
<p>See the <i>untie</i> Perl entry in the <i>perlfunc</i> manpage</p> <h3>&quot;WRITE&quot;</h3>
<dl> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the <i>write</i> Perl entry in the <i>perlfunc</i> manpage</p> <h2>Deprecated API</h2>
<p>The following methods are deprecated, Apache plans to remove those in the future, therefore avoid using them.</p> <h3>&quot;get_client_block&quot;</h3>
<p>This method is deprecated since the C implementation is buggy and we don't want you to use it at all. Instead use the plain &quot;$r-&gt;read()&quot;.</p> <h3>&quot;setup_client_block&quot;</h3>
<p>This method is deprecated since &quot;$r-&gt;get_client_block&quot; is deprecated.</p> <h3>&quot;should_client_block&quot;</h3>
<p>This method is deprecated since &quot;$r-&gt;get_client_block&quot; is deprecated.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
