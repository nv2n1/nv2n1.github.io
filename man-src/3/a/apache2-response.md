---
title: "Apache2::Response(3)"
name: "apache2-response"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-response/"
description: "Apache2::Response – Perl API for Apache HTTP request response methods"
---

<p>Apache2::Response – Perl API for Apache HTTP request response methods</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Response ();
  
  $r-&gt;custom_response(Apache2::Const::FORBIDDEN, "No Entry today");
  
  $etag = $r-&gt;make_etag($force_weak);
  $r-&gt;set_etag();
  $status = $r-&gt;meets_conditions();
  
  $mtime_rat = $r-&gt;rationalize_mtime($mtime);
  $r-&gt;set_last_modified($mtime);
  $r-&gt;update_mtime($mtime);
  
  $r-&gt;send_cgi_header($buffer);
  
  $r-&gt;set_content_length($length);
  
  $ret = $r-&gt;set_keepalive();</code></pre><h2>Description</h2>
<p>&quot;Apache2::Response&quot; provides the Apache request object utilities API for dealing with HTTP response generation process.</p> <h2>API</h2>
<p>&quot;Apache2::Response&quot; provides the following functions and/or methods:</p> <h3>&quot;custom_response&quot;</h3>
<p>Install a custom response handler for a given status</p>

<pre>  $r-&gt;custom_response($status, $string);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $status ( &quot;Apache2::Const constant&quot; )</dt> 
<dd>The status for which the custom response should be used (e.g. &quot;Apache2::Const::AUTH_REQUIRED&quot;)</dd> 
<dt>arg2: $string (string)</dt> 
<dd>The custom response to use. This can be a static string, or a URL, full or just the uri path (<i>/foo/bar.txt</i>).</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>custom_response() doesn't alter the response code, but is used to replace the standard response body. For example, here is how to change the response body for the access handler failure:</p>

<pre>  package MyApache2::MyShop;
  use Apache2::Response ();
  use Apache2::Const -compile =&gt; qw(FORBIDDEN OK);
  sub access {
      my $r = shift;
   
      if (MyApache2::MyShop::tired_squirrels()) {
          $r-&gt;custom_response(Apache2::Const::FORBIDDEN,
              &quot;It's siesta time, please try later&quot;);
          return Apache2::Const::FORBIDDEN;
      }
  
      return Apache2::Const::OK;
  }
  ...
  # httpd.conf
  PerlModule MyApache2::MyShop
  &lt;Location /TestAPI__custom_response&gt;
      AuthName dummy
      AuthType none
      PerlAccessHandler   MyApache2::MyShop::access
      PerlResponseHandler MyApache2::MyShop::response
  &lt;/Location&gt;
</pre>
<p>When squirrels can't run any more, the handler will return 403, with the custom message:</p>

<pre>  It's siesta time, please try later
</pre> <h3>&quot;make_etag&quot;</h3>
<p>Construct an entity tag from the resource information. If it's a real file, build in some of the file characteristics.</p>

<pre>  $etag = $r-&gt;make_etag($force_weak);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $force_weak (number)</dt> 
<dd>Force the entity tag to be weak - it could be modified again in as short an interval.</dd> 
<dt>ret: $etag (string)</dt> 
<dd>The entity tag</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;meets_conditions&quot;</h3>
<p>Implements condition &quot;GET&quot; rules for HTTP/1.1 specification. This function inspects the client headers and determines if the response fulfills the specified requirements.</p>

<pre>  $status = $r-&gt;meets_conditions();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $status ( &quot;Apache2::Const status constant&quot; )</dt> 
<dd>&quot;Apache2::Const::OK&quot; if the response fulfills the condition GET rules. Otherwise some other status code (which should be returned to Apache).</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Refer to the Generating Correct HTTP Headers document for an indepth discussion of this method.</p> <h3>&quot;rationalize_mtime&quot;</h3>
<p>Return the latest rational time from a request/mtime pair.</p>

<pre>  $mtime_rat = $r-&gt;rationalize_mtime($mtime);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $mtime ( time in seconds )</dt> 
<dd>The last modified time</dd> 
<dt>ret: $mtime_rat ( time in seconds )</dt> 
<dd>the latest rational time from a request/mtime pair. Mtime is returned unless it's in the future, in which case we return the current time.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;send_cgi_header&quot;</h3>
<p>Parse the header</p>

<pre>  $r-&gt;send_cgi_header($buffer);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $buffer (string)</dt> 
<dd>headers and optionally a response body</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method is really for back-compatibility with mod_perl 1.0. It's very inefficient to send headers this way, because of the parsing overhead.</p>
<p>If there is a response body following the headers it'll be handled too (as if it was sent via print()).</p>
<p>Notice that if only HTTP headers are included they won't be sent until some body is sent (again the &quot;send&quot; part is retained from the mod_perl 1.0 method).</p> <h3>&quot;set_content_length&quot;</h3>
<p>Set the content length for this request.</p>

<pre>  $r-&gt;set_content_length($length);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $length (integer)</dt> 
<dd>The new content length</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;set_etag&quot;</h3>
<p>Set the E-tag outgoing header</p>

<pre>  $r-&gt;set_etag();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;set_keepalive&quot;</h3>
<p>Set the keepalive status for this request</p>

<pre>  $ret = $r-&gt;set_keepalive();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $ret ( boolean )</dt> 
<dd>true if keepalive can be set, false otherwise</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>It's called by ap_http_header_filter(). For the complete complicated logic implemented by this method see <i>httpd-2.0/server/http_protocol.c</i>.</p> <h3>&quot;set_last_modified&quot;</h3>
<p>sets the &quot;Last-Modified&quot; response header field to the value of the mtime field in the request structure -- rationalized to keep it from being in the future.</p>

<pre>  $r-&gt;set_last_modified($mtime);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $mtime ( time in seconds )</dt> 
<dd>if the $mtime argument is passed, $r-&gt;update_mtime will be first run with that argument.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;update_mtime&quot;</h3>
<p>Set the &quot;$r-&gt;mtime&quot; field to the specified value if it's later than what's already there.</p>

<pre>  $r-&gt;update_mtime($mtime);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $mtime ( time in seconds )</dt> 
 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also: $r-&gt;set_last_modified.</p> <h2>Unsupported API</h2>
<p>&quot;Apache2::Response&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;send_error_response&quot;</h3>
<p>Send an &quot;error&quot; response back to client. It is used for any response that can be generated by the server from the request record. This includes all 204 (no content), 3xx (redirect), 4xx (client error), and 5xx (server error) messages that have not been redirected to another handler via the ErrorDocument feature.</p>

<pre>  $r-&gt;send_error_response($recursive_error);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $recursive_error ( boolean )</dt> 
<dd>the error status in case we get an error in the process of trying to deal with an &quot;ErrorDocument&quot; to handle some other error. In that case, we print the default report for the first thing that went wrong, and more briefly report on the problem with the &quot;ErrorDocument&quot;.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: it's really an internal Apache method, I'm not quite sure how can it be used externally.</p> <h3>&quot;send_mmap&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Send an MMAP'ed file to the client</p>

<pre>  $ret = $r-&gt;send_mmap($mm, $offset, $length);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $mm (&quot;APR::Mmap&quot;)</dt> 
<dd>The MMAP'ed file to send</dd> 
<dt>arg2: $offset (number)</dt> 
<dd>The offset into the MMAP to start sending</dd> 
<dt>arg3: $length (integer)</dt> 
<dd>The amount of data to send</dd> 
<dt>ret: $ret (integer)</dt> 
<dd>The number of bytes sent</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: requires a working APR::Mmap, which is not supported at the moment.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
