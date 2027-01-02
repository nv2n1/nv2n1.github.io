---
title: "HTTP::Lite(3)"
name: "http-lite"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-lite/"
description: "HTTP::Lite – Lightweight HTTP implementation"
---

<p>HTTP::Lite – Lightweight HTTP implementation</p> <h2>SYNOPSIS</h2>
<pre><code>    use HTTP::Lite;
    $http = HTTP::Lite-&gt;new;
    $req = $http-&gt;request("http://www.cpan.org/") 
        or die "Unable to get document: $!";
    print $http-&gt;body();</code></pre><h2>DESCRIPTION</h2>
<p><b>Note:</b> you should look at HTTP::Tiny or LWP before using this module.</p>
<p>HTTP::Lite is a stand-alone lightweight HTTP/1.1 implementation for perl. It is not intended as a replacement for the fully-featured LWP module. Instead, it is intended for use in situations where it is desirable to install the minimal number of modules to achieve HTTP support, or where LWP is not a good candidate due to CPU overhead, such as slower processors. HTTP::Lite is also significantly faster than LWP.</p>
<p>HTTP::Lite is ideal for CGI (or mod_perl) programs or for bundling for redistribution with larger packages where only HTTP GET and POST functionality are necessary.</p>
<p>HTTP::Lite supports basic POST and GET operations only. As of 0.2.1, HTTP::Lite supports HTTP/1.1 and is compliant with the Host header, necessary for name based virtual hosting. Additionally, HTTP::Lite now supports Proxies.</p>
<p>As of 2.0.0 HTTP::Lite now supports a callback to allow processing of request data as it arrives. This is useful for handling very large files without consuming memory.</p>
<p>If you require more functionality, such as FTP or HTTPS, please see libwwwperl (LWP). LWP is a significantly better and more comprehensive package than HTTP::Lite, and should be used instead of HTTP::Lite whenever possible.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
<dd>This is the constructor for HTTP::Lite. It presently takes no arguments. A future version of HTTP::Lite might accept parameters.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>request ( $url, $data_callback, $cbargs )</dt> 
<dd>Initiates a request to the specified URL. <p>Returns undef if an I/O error is encountered, otherwise the HTTP status code will be returned. 200 series status codes represent success, 300 represent temporary errors, 400 represent permanent errors, and 500 represent server errors.</p> <p>See <i>http://www.w3.org/Protocols/HTTP/HTRESP.html</i> for detailed information about HTTP status codes.</p> <p>The $data_callback parameter, if used, is a way to filter the data as it is received or to handle large transfers. It must be a function reference, and will be passed: a reference to the instance of the http request making the callback, a reference to the current block of data about to be added to the body, and the $cbargs parameter (which may be anything). It must return either a reference to the data to add to the body of the document, or undef.</p> <p>If set_callback is used, $data_callback and $cbargs are not used. $cbargs may be either a scalar or a reference.</p> <p>The data_callback is called as: <br/> &amp;$data_callback( $self, $dataref, $cbargs )</p> <p>An example use to save a document to file is:</p>  <pre>  # Write the data to the filehandle $cbargs
  sub savetofile {
    my ($self,$phase,$dataref,$cbargs) = @_;
    print $cbargs $$dataref;
    return undef;
  }
  $url = &quot;$testpath/bigbinary.dat&quot;;
  open OUT, '&gt;','bigbinary.dat';
  $res = $http-&gt;request($url, \&amp;savetofile, OUT);
  close OUT;
    </pre> </dd> 
<dt>set_callback ( $functionref, $dataref )</dt> 
<dd>At various stages of the request, callbacks may be used to modify the behaviour or to monitor the status of the request. These work like the $data_callback parameter to <b>request()</b>, but are more versatile. Using set_callback disables $data_callback in <b>request()</b> <p>The callbacks are called as: <br/> callback ( $self, $phase, $dataref, $cbargs )</p> <p>The current phases are:</p>  <pre>  connect - connection has been established and headers are being
            transmitted.
  content-length - return value is used as the content-length.  If undef,
            and prepare_post() was used, the content length is
            calculated.
  done-headers - all headers have been sent
  content - return value is used as content and is sent to client.  Return
            undef to use the internal content defined by prepare_post().
  content-done - content has been successfuly transmitted.
  data - A block of data has been received.  The data is referenced by
            $dataref.  The return value is dereferenced and replaces the
            content passed in.  Return undef to avoid using memory for large
            documents.
  done - Request is done.
    </pre> </dd> 
<dt>prepare_post ( $hashref )</dt> 
<dd>Takes a reference to a hashed array of post form variables to upload. Create the HTTP body and sets the method to POST.</dd> 
<dt>http11_mode ( 0 | 1 )</dt> 
<dd>Turns on or off HTTP/1.1 support. This is off by default due to broken HTTP/1.1 servers. Use 1 to enable HTTP/1.1 support.</dd> 
<dt>add_req_header ( $header, $value )</dt> 
 
<dt>get_req_header ( $header )</dt> 
 
<dt>delete_req_header ( $header )</dt> 
<dd>Add, Delete, or get a HTTP header(s) for the request. These functions allow you to override any header. Presently, Host, User-Agent, Content-Type, Accept, and Connection are pre-defined by the HTTP::Lite module. You may not override Host, Connection, or Accept. <p>If you call &quot;add_req_header()&quot; with $value set to &quot;undef&quot;, then the header won't be added.</p> <p>To provide (proxy) authentication or authorization, you would use:</p>  <pre>    use HTTP::Lite;
    use MIME::Base64;
    $http = HTTP::Lite-&gt;new;
    $encoded = encode_base64('username:password');
    $http-&gt;add_req_header(&quot;Authorization&quot;, $encoded);
    </pre> <p><b>NOTE</b>: The present implementation limits you to one instance of each header.</p> </dd> 
<dt>body</dt> 
<dd>Returns the body of the document returned by the remote server.</dd> 
<dt>headers_array</dt> 
<dd>Returns an array of the HTTP headers returned by the remote server.</dd> 
<dt>headers_string</dt> 
<dd>Returns a string representation of the HTTP headers returned by the remote server.</dd> 
<dt>get_header ( $header )</dt> 
<dd>Returns an array of values for the requested header. <p><b>NOTE</b>: HTTP requests are not limited to a single instance of each header. As a result, there may be more than one entry for every header.</p> </dd> 
<dt>protocol</dt> 
<dd>Returns the HTTP protocol identifier, as reported by the remote server. This will generally be either HTTP/1.0 or HTTP/1.1.</dd> 
<dt>proxy ( $proxy_server )</dt> 
<dd>The URL or hostname of the proxy to use for the next request.</dd> 
<dt>status</dt> 
<dd>Returns the HTTP status code returned by the server. This is also reported as the return value of <i></i><b><i>request()</i></b><i></i>.</dd> 
<dt>status_message</dt> 
<dd>Returns the textual description of the status code as returned by the server. The status string is not required to adhere to any particular format, although most HTTP servers use a standard set of descriptions.</dd> 
<dt>reset</dt> 
<dd>You must call this prior to re-using an HTTP::Lite handle, otherwise the results are undefined.</dd> 
<dt>local_addr ( $ip )</dt> 
<dd>Explicity select the local IP address. 0.0.0.0 (default) lets the system choose.</dd> 
<dt>local_port ( $port )</dt> 
<dd>Explicity select the local port. 0 (default and recommended) lets the system choose.</dd> 
<dt>method ( $method )</dt> 
<dd>Explicity set the method. Using prepare_post or reset overrides this setting. Usual choices are GET, POST, PUT, HEAD</dd>
</dl> <h2>EXAMPLES</h2>
<pre>    # Get and print out the headers and body of the CPAN homepage
    use HTTP::Lite;
    $http = HTTP::Lite-&gt;new;
    $req = $http-&gt;request(&quot;http://www.cpan.org/&quot;)
        or die &quot;Unable to get document: $!&quot;;
    die &quot;Request failed ($req): &quot;.$http-&gt;status_message()
      if $req ne &quot;200&quot;;
    @headers = $http-&gt;headers_array();
    $body = $http-&gt;body();
    foreach $header (@headers)
    {
      print &quot;$header$CRLF&quot;;
    }
    print &quot;$CRLF&quot;;
    print &quot;$body$CRLF&quot;;
    # POST a query to the dejanews USENET search engine
    use HTTP::Lite;
    $http = HTTP::Lite-&gt;new;
    %vars = (
             &quot;QRY&quot; =&gt; &quot;perl&quot;,
             &quot;ST&quot; =&gt; &quot;MS&quot;,
             &quot;svcclass&quot; =&gt; &quot;dncurrent&quot;,
             &quot;DBS&quot; =&gt; &quot;2&quot;
            );
    $http-&gt;prepare_post(\%vars);
    $req = $http-&gt;request(&quot;http://www.deja.com/dnquery.xp&quot;)
      or die &quot;Unable to get document: $!&quot;;
    print &quot;req: $req\n&quot;;
    print $http-&gt;body();
</pre> <h2>UNIMPLEMENTED</h2>
<pre>    - FTP 
    - HTTPS (SSL)
    - Authenitcation/Authorizaton/Proxy-Authorization
      are not directly supported, and require MIME::Base64.
    - Redirects (Location) are not automatically followed
    - multipart/form-data POSTs are not directly supported (necessary
      for File uploads).
</pre> <h2>BUGS</h2>
<p>Some broken HTTP/1.1 servers send incorrect chunk sizes when transferring files. HTTP/1.1 mode is now disabled by default.</p> <h2>AUTHOR</h2>
<p>Roy Hooper &lt;rhooper@thetoybox.org&gt;</p>
<p>Now co-maintained by Neil Bowers &lt;neilb@cpan.org&gt;.</p> <h2>SEE ALSO</h2>
<p>This module (HTTP::Lite) is almost certainly not the best module for your needs.</p>
<p>For most uses HTTP::Tiny is a good choice. If you need more features, then look at LWP.</p>
<p>You could also read this review of CPAN modules for making HTTP requests &lt;http://neilb.org/reviews/http-requesters.html&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2002 Roy Hooper. All rights reserved.</p>
<p>Some parts copyright 2009 - 2010 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
