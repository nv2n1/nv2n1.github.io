---
title: "Apache2::RequestRec(3)"
name: "apache2-requestrec"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-requestrec/"
description: "Apache2::RequestRec – Perl API for Apache request record accessors"
---

<p>Apache2::RequestRec – Perl API for Apache request record accessors</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::RequestRec ();
  
  # set supported by the handler HTTP methods
  $allowed = $r-&gt;allowed();
  
  # auth type
  $auth_type = $r-&gt;ap_auth_type();
  
  # QUERY_STRING
  $args = $r-&gt;args();
  
  # non-parsed-headers handler
  $status = $r-&gt;assbackwards();
  
  # how many bytes were sent
  $bytes_sent = $r-&gt;bytes_sent();
  
  # client connection record
  $c = $r-&gt;connection();
  
  # "Content-Encoding" HTTP response header
  $r-&gt;content_encoding("gzip");
  
  # the languages of the content
  $languages = $r-&gt;content_languages();
  
  # "Content-Encoding" HTTP response header
  $r-&gt;content_type('text/plain');
  
  # special response headers table
  $err_headers_out = $r-&gt;err_headers_out();
  
  # request mapped filename
  $filename = $r-&gt;filename();
  
  # request finfo
  $finfo = $r-&gt;finfo();
  
  # 'SetHandler perl-script' equivalent
  $r-&gt;handler('perl-script');
  
  # was it a HEAD request?
  $status = $r-&gt;header_only();
  
  # request input headers table
  $headers_in = $r-&gt;headers_in();
  
  # request output headers table
  $headers_out = $r-&gt;headers_out();
  
  # hostname
  $hostname = $r-&gt;hostname();
  
  # input filters stack
  $input_filters = $r-&gt;input_filters();
  
  # get the main request obj in a sub-request
  $main_r = $r-&gt;main();
  
  # what's the current request (GET/POST/etc)?
  $method = $r-&gt;method();
  
  # what's the current method number?
  $methnum = $r-&gt;method_number();
  
  # current resource last modified time
  $mtime = $r-&gt;mtime();
  
  # next request object (in redirect)
  $next_r = $r-&gt;next();
  
  # there is no local copy
  $r-&gt;no_local_copy();
  
  # Apache ascii notes table
  $notes = $r-&gt;notes();
  
  # output filters stack
  $output_filters = $r-&gt;output_filters();
  
  # PATH_INFO
  $path_info = $r-&gt;path_info();
  
  # used in configuration directives modules
  $per_dir_config = $r-&gt;per_dir_config();
  
  # pool with life span of the current request
  $p = $r-&gt;pool();
  
  # previous request object in the internal redirect
  $prev_r = $r-&gt;prev();
  
  # connection level input filters stack
  $proto_input_filters = $r-&gt;proto_input_filters();
  
  # HTTP protocol version number
  $proto_num = $r-&gt;proto_num();
  
  # connection level output filters stack
  $proto_output_filters = $r-&gt;proto_output_filters();
  
  # the protocol, the client speaks: "HTTP/1.0", "HTTP/1.1", etc.
  $protocol = $r-&gt;protocol();
  
  # is it a proxy request
  $status = $r-&gt;proxyreq($val);
  
  # Time when the request started
  $request_time = $r-&gt;request_time();
  
  # server object
  $s = $r-&gt;server();
  
  # response status
  $status = $r-&gt;status();
  
  # response status line
  $status_line = $r-&gt;status_line();
  
  # manipulate %ENV of the subprocess
  $r-&gt;subprocess_env;
  $r-&gt;subprocess_env($key =&gt; $val);
  
  # first HTTP request header
  $request = $r-&gt;the_request();
  
  # the URI without any parsing performed
  $unparsed_uri = $r-&gt;unparsed_uri();
  
  # The path portion of the URI
  $uri = $r-&gt;uri();
  
  # auth username
  $user = $r-&gt;user();</code></pre><h2>Description</h2>
<p>&quot;Apache2::RequestRec&quot; provides the Perl API for Apache request_rec object.</p>
<p>The following packages extend the &quot;Apache2::RequestRec&quot; functionality: &quot;Apache2::Access&quot;, &quot;Apache2::Log&quot;, &quot;Apache2::RequestIO&quot;, &quot;Apache2::RequestUtil&quot;, &quot;Apache2::Response&quot;, &quot;Apache2::SubRequest&quot; and &quot;Apache2::URI&quot;.</p> <h2>API</h2>
<p>&quot;Apache2::RequestRec&quot; provides the following functions and/or methods:</p> <h3>&quot;allowed&quot;</h3>
<p>Get/set the allowed methods bitmask.</p>

<pre>  $allowed      = $r-&gt;allowed();
  $prev_allowed = $r-&gt;allowed($new_allowed);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_allowed ( bitmask )</dt> 
<dd>Set the bitvector.</dd> 
<dt>ret: $allowed ( bitmask )</dt> 
<dd>returns $allowed, which is a bitvector of the allowed methods. <p>If the $new_allowed argument is passed, the value before the change is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>A handler must ensure that the request method is one that it is capable of handling. Generally modules should &quot;Apache2::DECLINE&quot; any request methods they do not handle. Prior to aborting the handler like this the handler should set &quot;$r-&gt;allowed&quot; to the list of methods that it is willing to handle. This bitvector is used to construct the &quot;Allow:&quot; header required for &quot;OPTIONS&quot; requests, and &quot;Apache2::Const::HTTP_METHOD_NOT_ALLOWED&quot; (405) and &quot;Apache2::Const::HTTP_NOT_IMPLEMENTED&quot; (501) status codes.</p>
<p>Since the default Apache handler deals with the &quot;OPTIONS&quot; method, all response handlers can usually decline to deal with &quot;OPTIONS&quot;. For example if the response handler handles only &quot;GET&quot; and &quot;POST&quot; methods, and not &quot;OPTIONS&quot;, it may want to say:</p>

<pre>   use Apache2::Const -compile =&gt; qw(OK DECLINED M_GET M_POST M_OPTIONS);
   if ($r-&gt;method_number == Apache2::Const::M_OPTIONS) {
       $r-&gt;allowed($r-&gt;allowed | (1&lt;&lt;Apache2::Const::M_GET) | (1&lt;&lt;Apache2::Const::M_POST));
       return Apache2::Const::DECLINED;
   }
</pre>
<p>&quot;TRACE&quot; is always allowed, modules don't need to set it explicitly.</p>
<p>Since the default_handler will always handle a &quot;GET&quot;, a module which does *not* implement &quot;GET&quot; should probably return &quot;Apache2::Const::HTTP_METHOD_NOT_ALLOWED&quot;. Unfortunately this means that a script &quot;GET&quot; handler can't be installed by mod_actions.</p>
<p>For example, if the module can handle only POST method it could start with:</p>

<pre>   use Apache2::Const -compile =&gt; qw(M_POST HTTP_METHOD_NOT_ALLOWED);
   unless ($r-&gt;method_number == Apache2::Const::M_POST) {
       $r-&gt;allowed($r-&gt;allowed | (1&lt;&lt;Apache2::Const::M_POST));
       return Apache2::Const::HTTP_METHOD_NOT_ALLOWED;
   }
</pre> <h3>&quot;ap_auth_type&quot;</h3>
<p>If an authentication check was made, get or set the <i>ap_auth_type</i> slot in the request record</p>

<pre>  $auth_type = $r-&gt;ap_auth_type();
  $r-&gt;ap_auth_type($newval);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $newval (string)</dt> 
<dd>If this argument is passed then a new auth type is assigned. For example:  <pre>  $r-&gt;auth_type('Basic');
    </pre> </dd> 
<dt>ret: $auth_type (string)</dt> 
<dd>If $newval is passed, nothing is returned. Otherwise the current auth type is returned.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p><i>ap_auth_type</i> holds the authentication type that has been negotiated between the client and server during the actual request. Generally, <i>ap_auth_type</i> is populated automatically when you call &quot;$r-&gt;get_basic_auth_pw&quot; so you don't really need to worry too much about it, but if you want to roll your own authentication mechanism then you will have to populate <i>ap_auth_type</i> yourself.</p>
<p>Note that &quot;$r-&gt;ap_auth_type&quot; was &quot;$r-&gt;connection-&gt;auth_type&quot; in the mod_perl 1.0 API.</p> <h3>&quot;args&quot;</h3>
<p>Get/set the request QUERY string</p>

<pre>  $args      = $r-&gt;args();
  $prev_args = $r-&gt;args($new_args);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_args ( string )</dt> 
<dd>Optionally set the new QUERY string</dd> 
<dt>ret: $args ( string )</dt> 
<dd>The current QUERY string <p>If $new_args was passed, returns the value before the change.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;assbackwards&quot;</h3>
<p>When set to a true value, Apache won't send any HTTP response headers allowing you to send any headers.</p>

<pre>  $status      = $r-&gt;assbackwards();
  $prev_status = $r-&gt;assbackwards($newval);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $newval (integer)</dt> 
<dd>assign a new state.</dd> 
<dt>ret: $status (integer)</dt> 
<dd>current state.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>If you send your own set of headers, which includes the &quot;Keep-Alive&quot; HTTP response header, you must make sure to increment the number of requests served over this connection (which is normally done by the core connection output filter &quot;ap_http_header_filter&quot;, but skipped when &quot;assbackwards&quot; is enabled).</p>

<pre>  $r-&gt;connection-&gt;keepalives($r-&gt;connection-&gt;keepalives + 1);
</pre>
<p>otherwise code relying on the value of &quot;$r-&gt;connection-&gt;keepalives&quot; may malfunction. For example, this counter is used to tell when a new request is coming in over the same connection to a filter that wants to parse only HTTP headers (like &quot;Apache2::Filter::HTTPHeadersFixup&quot;). Of course you will need to set &quot;$r-&gt;connection-&gt;keepalive(1)&quot; ) as well.</p> <h3>&quot;bytes_sent&quot;</h3>
<p>The number of bytes sent to the client, handy for logging, etc.</p>

<pre>  $bytes_sent = $r-&gt;bytes_sent();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $bytes_sent (integer)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Though as of this writing in Apache 2.0 it doesn't really do what it did in Apache 1.3. It's just set to the size of the response body. The issue is that buckets from one request may get buffered and not sent during the lifetime of the request, so it's not easy to give a truly accurate count of &quot;bytes sent to the network for this response&quot;.</p> <h3>&quot;connection&quot;</h3>
<p>Get the client connection record</p>

<pre>  $c = $r-&gt;connection();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $c ( &quot;Apache2::Connection object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;content_encoding&quot;</h3>
<p>Get/set content encoding (the &quot;Content-Encoding&quot; HTTP header). Content encodings are string like <i>&quot;gzip&quot;</i> or <i>&quot;compress&quot;</i>.</p>

<pre>  $ce      = $r-&gt;content_encoding();
  $prev_ce = $r-&gt;content_encoding($new_ce);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_ce ( string )</dt> 
<dd>If passed, sets the content encoding to a new value. It must be a lowercased string.</dd> 
<dt>ret: $ce ( string )</dt> 
<dd>The current content encoding. <p>If $new_ce is passed, then the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, here is how to send a gzip'ed response:</p>

<pre>  require Compress::Zlib;
  $r-&gt;content_type(&quot;text/plain&quot;);
  $r-&gt;content_encoding(&quot;gzip&quot;);
  $r-&gt;print(Compress::Zlib::memGzip(&quot;some text to be gzipped));
</pre> <h3>&quot;content_languages&quot;</h3>
<p>Get/set content languages (the &quot;Content-Language&quot; HTTP header). Content languages are string like <i>&quot;en&quot;</i> or <i>&quot;fr&quot;</i>.</p>

<pre>  $languages = $r-&gt;content_languages();
  $prev_lang = $r-&gt;content_languages($nev_lang);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_lang ( ARRAY ref )</dt> 
<dd>If passed, sets the content languages to new values. It must be an ARRAY reference of language names, like <i>&quot;en&quot;</i> or <i>&quot;fr&quot;</i></dd> 
<dt>ret: $languages ( ARRAY ref )</dt> 
<dd>The current list of content languages, as an ARRAY reference. <p>If $new_lang is passed, then the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;content_type&quot;</h3>
<p>Get/set the HTTP response <i>Content-type</i> header value.</p>

<pre>  my $content_type      = $r-&gt;content_type();
  my $prev_content_type = $r-&gt;content_type($new_content_type);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_content_type (MIME type string)</dt> 
<dd>Assign a new HTTP response content-type. It will affect the response only if HTTP headers weren't sent yet.</dd> 
<dt>ret: $content_type</dt> 
<dd>The current content-type value. <p>If $new_content_type was passed, the previous value is returned instead.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, set the &quot;Content-type&quot; header to <i>text/plain</i>.</p>

<pre>  $r-&gt;content_type('text/plain');
</pre>
<p>If you set this header via the &quot;headers_out&quot; table directly, it will be ignored by Apache. So do not do that.</p> <h3>&quot;err_headers_out&quot;</h3>
<p>Get/set MIME response headers, printed even on errors and persist across internal redirects.</p>

<pre>  $err_headers_out = $r-&gt;err_headers_out();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $err_headers_out ( &quot;APR::Table object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>The difference between &quot;headers_out&quot; and &quot;err_headers_out&quot;, is that the latter are printed even on error, and persist across internal redirects (so the headers printed for &quot;ErrorDocument&quot; handlers will have them).</p>
<p>For example, if a handler wants to return a 404 response, but nevertheless to set a cookie, it has to be:</p>

<pre>  $r-&gt;err_headers_out-&gt;add('Set-Cookie' =&gt; $cookie);
  return Apache2::Const::NOT_FOUND;
</pre>
<p>If the handler does:</p>

<pre>  $r-&gt;headers_out-&gt;add('Set-Cookie' =&gt; $cookie);
  return Apache2::Const::NOT_FOUND;
</pre>
<p>the &quot;Set-Cookie&quot; header won't be sent.</p> <h3>&quot;filename&quot;</h3>
<p>Get/set the filename on disk corresponding to this response (the result of the <i>URI --&gt; filename</i> translation).</p>

<pre>  $filename      = $r-&gt;filename();
  $prev_filename = $r-&gt;filename($new_filename);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_filename ( string )</dt> 
<dd>new value</dd> 
<dt>ret: $filename ( string )</dt> 
<dd>the current filename, or the previous value if the optional $new_filename argument was passed</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Note that if you change the filename after the &quot;PerlMapToStorageHandler&quot; phase was run and expect Apache to serve it, you need to update its &quot;stat&quot; record, like so:</p>

<pre>  use Apache2::RequestRec ();
  use APR::Finfo ();
  use APR::Const -compile =&gt; qw(FINFO_NORM);
  $r-&gt;filename($newfile);
  $r-&gt;finfo(APR::Finfo::stat($newfile, APR::Const::FINFO_NORM, $r-&gt;pool));
</pre>
<p>if you don't, Apache will still try to use the previously cached information about the previously set value of the filename.</p> <h3>&quot;finfo&quot;</h3>
<p>Get and set the <i>finfo</i> request record member:</p>

<pre>  $finfo = $r-&gt;finfo();
  $r-&gt;finfo($finfo);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
 
<dt>ret: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
<dd>Always returns the current object. <p>Due to the internal Apache implementation it's not possible to have two different objects originating from &quot;$r-&gt;finfo&quot; at the same time. Whenever &quot;$r-&gt;finfo&quot; is updated all objects will be updated too to the latest value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Most of the time, this method is used to get the &quot;finfo&quot; member. The only reason you may want to set it is you need to use it before the Apache's default map_to_storage phase is called.</p>
<p>Examples:</p>
<ul> <li>What Apache thinks is the current request filename (post the &quot;PerlMapToStorageHandler&quot; phase):  <pre>  use Apache2::RequestRec ();
  use APR::Finfo ();
  print $r-&gt;finfo-&gt;fname;
    </pre> </li> <li>Populate the &quot;finfo&quot; member (normally, before the &quot;PerlMapToStorageHandler&quot; phase):  <pre>  use APR::Finfo ();
  use APR::Const -compile =&gt; qw(FINFO_NORM);
  
  my $finfo = APR::Finfo::stat(__FILE__, APR::Const::FINFO_NORM, $r-&gt;pool);
  $r-&gt;finfo($finfo);
    </pre> </li>
</ul> <h3>&quot;handler&quot;</h3>
<p>Get/set the equivalent of the &quot;SetHandler&quot; directive.</p>

<pre>  $handler      = $r-&gt;handler();
  $prev_handler = $r-&gt;handler($new_handler);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_handler ( string )</dt> 
<dd>the new handler.</dd> 
<dt>ret: $handler ( string )</dt> 
<dd>the current handler. <p>If $new_handler is passed, the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;header_only&quot;</h3>
<p>Did the client has asked for headers only? e.g. if the request method was <b>HEAD</b>.</p>

<pre>  $status = $r-&gt;header_only();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $status ( boolean )</dt> 
<dd>Returns true if the client is asking for headers only, false otherwise</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;headers_in&quot;</h3>
<p>Get/set the request MIME headers:</p>

<pre>  $headers_in = $r-&gt;headers_in();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $headers_in ( &quot;APR::Table object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This table is available starting from the &quot;PerlHeaderParserHandler&quot; phase.</p>
<p>For example you can use it to retrieve the cookie value sent by the client, in the &quot;Cookie:&quot; header:</p>

<pre>    my $cookie = $r-&gt;headers_in-&gt;{Cookie} || '';
</pre> <h3>&quot;headers_out&quot;</h3>
<p>Get/set MIME response headers, printed only on 2xx responses.</p>

<pre>  $headers_out = $r-&gt;headers_out();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $headers_out ( &quot;APR::Table object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>See also &quot;err_headers_out&quot;, which allows one to set headers for non-2xx responses and persist across internal redirects.</p> <h3>&quot;hostname&quot;</h3>
<p>Host, as set by full URI or Host:</p>

<pre>  $hostname = $r-&gt;hostname();
  $prev_hostname = $r-&gt;hostname($new_hostname);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_hostname ( string )</dt> 
<dd>new value</dd> 
<dt>ret: $hostname ( string )</dt> 
<dd>the current hostname, or the previous value if the optional $new_hostname argument was passed</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;input_filters&quot;</h3>
<p>Get/set the first filter in a linked list of request level input filters:</p>

<pre>  $input_filters      = $r-&gt;input_filters();
  $prev_input_filters = $r-&gt;input_filters($new_input_filters);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_input_filters</dt> 
<dd>Set a new value</dd> 
<dt>ret: $input_filters ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The first filter in the request level input filters chain. <p>If $new_input_filters was passed, returns the previous value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example instead of using &quot;$r-&gt;read()&quot; to read the POST data, one could use an explicit walk through incoming bucket brigades to get that data. The following function read_post() does just that (in fact that's what &quot;$r-&gt;read()&quot; does behind the scenes):</p>

<pre>  use APR::Brigade ();
  use APR::Bucket ();
  use Apache2::Filter ();
  
  use Apache2::Const -compile =&gt; qw(MODE_READBYTES);
  use APR::Const    -compile =&gt; qw(SUCCESS BLOCK_READ);
  
  use constant IOBUFSIZE =&gt; 8192;
  
  sub read_post {
      my $r = shift;
  
      my $bb = APR::Brigade-&gt;new($r-&gt;pool,
                                 $r-&gt;connection-&gt;bucket_alloc);
  
      my $data = '';
      my $seen_eos = 0;
      do {
          $r-&gt;input_filters-&gt;get_brigade($bb, Apache2::Const::MODE_READBYTES,
                                         APR::Const::BLOCK_READ, IOBUFSIZE);
  
          for (my $b = $bb-&gt;first; $b; $b = $bb-&gt;next($b)) {
              if ($b-&gt;is_eos) {
                  $seen_eos++;
                  last;
              }
  
              if ($b-&gt;read(my $buf)) {
                  $data .= $buf;
              }
  
              $b-&gt;remove; # optimization to reuse memory
          }
  
      } while (!$seen_eos);
  
      $bb-&gt;destroy;
  
      return $data;
  }
</pre>
<p>As you can see &quot;$r-&gt;input_filters&quot; gives us a pointer to the last of the top of the incoming filters stack.</p> <h3>&quot;main&quot;</h3>
<p>Get the main request record</p>

<pre>  $main_r = $r-&gt;main();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $main_r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>If the current request is a sub-request, this method returns a blessed reference to the main request structure. If the current request is the main request, then this method returns &quot;undef&quot;. <p>To figure out whether you are inside a main request or a sub-request/internal redirect, use &quot;$r-&gt;is_initial_req&quot;.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;method&quot;</h3>
<p>Get/set the current request method (e.g. &quot;GET&quot;, &quot;HEAD&quot;, &quot;POST&quot;, etc.):</p>

<pre>  $method     = $r-&gt;method();
  $pre_method = $r-&gt;method($new_method);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_method ( string )</dt> 
<dd>a new value</dd> 
<dt>ret: $method ( string )</dt> 
<dd>The current method as a string <p>if $new_method was passed the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;method_number&quot;</h3>
<p>Get/set the HTTP method, issued by the client (&quot;Apache2::Const::M_GET&quot;, &quot;Apache2::Const::M_POST&quot;, etc.)</p>

<pre>  $methnum      = $r-&gt;method_number();
  $prev_methnum = $r-&gt;method_number($new_methnum);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_methnum ( &quot;Apache2::Const :methods constant&quot; )</dt> 
<dd>a new value</dd> 
<dt>ret: $methnum ( &quot;Apache2::Const :methods constant&quot; )</dt> 
<dd>The current method as a number <p>if $new_methnum was passed the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the &quot;$r-&gt;allowed&quot; entry for examples.</p> <h3>&quot;mtime&quot;</h3>
<p>Last modified time of the requested resource</p>

<pre>  $mtime      = $r-&gt;mtime();
  $prev_mtime = $r-&gt;mtime($new_mtime);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_mtime (epoch seconds).</dt> 
<dd>a new value</dd> 
<dt>ret: $mtime (epoch seconds).</dt> 
<dd>the current value <p>if $new_mtime was passed the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;next&quot;</h3>
<p>Pointer to the redirected request if this is an external redirect</p>

<pre>  $next_r = $r-&gt;next();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $next_r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>returns a blessed reference to the next (internal) request structure or &quot;undef&quot; if there is no next request.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;no_local_copy&quot;</h3>
<p>There is no local copy of this response</p>

<pre>  $status = $r-&gt;no_local_copy();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $status (integer)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>Used internally in certain sub-requests to prevent sending &quot;Apache2::Const::HTTP_NOT_MODIFIED&quot; for a fragment or error documents. For example see the implementation in <i>modules/filters/mod_include.c</i>.</p>
<p>Also used internally in &quot;$r-&gt;meets_conditions&quot; -- if set to a true value, the conditions are always met.</p> <h3>&quot;notes&quot;</h3>
<p>Get/set text notes for the duration of this request. These notes can be passed from one module to another (not only mod_perl, but modules in any other language):</p>

<pre>  $notes      = $r-&gt;notes();
  $prev_notes = $r-&gt;notes($new_notes);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_notes ( &quot;APR::Table object&quot; )</dt> 
 
<dt>ret: $notes ( &quot;APR::Table object&quot; )</dt> 
<dd>the current notes table. <p>if the $new_notes argument was passed, returns the previous value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>If you want to pass Perl structures, you can use &quot;$r-&gt;pnotes&quot;.</p>
<p>Also see &quot;$c-&gt;notes&quot;</p> <h3>&quot;output_filters&quot;</h3>
<p>Get the first filter in a linked list of request level output filters:</p>

<pre>  $output_filters      = $r-&gt;output_filters();
  $prev_output_filters = $r-&gt;output_filters($new_output_filters);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_output_filters</dt> 
<dd>Set a new value</dd> 
<dt>ret: $output_filters ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The first filter in the request level output filters chain. <p>If $new_output_filters was passed, returns the previous value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example instead of using &quot;$r-&gt;print()&quot; to send the response body, one could send the data directly to the first output filter. The following function send_response_body() does just that:</p>

<pre>  use APR::Brigade ();
  use APR::Bucket ();
  use Apache2::Filter ();
  
  sub send_response_body {
      my ($r, $data) = @_;
  
      my $bb = APR::Brigade-&gt;new($r-&gt;pool,
                                 $r-&gt;connection-&gt;bucket_alloc);
  
      my $b = APR::Bucket-&gt;new($bb-&gt;bucket_alloc, $data);
      $bb-&gt;insert_tail($b);
      $r-&gt;output_filters-&gt;fflush($bb);
      $bb-&gt;destroy;
  }
</pre>
<p>In fact that's what &quot;$r-&gt;read()&quot; does behind the scenes. But it also knows to parse HTTP headers passed together with the data and it also implements buffering, which the above function does not.</p> <h3>&quot;path_info&quot;</h3>
<p>Get/set the &quot;PATH_INFO&quot;, what is left in the path after the <i>URI</i> <i>--&gt; filename</i> translation:</p>

<pre>  $path_info      = $r-&gt;path_info();
  $prev_path_info = $r-&gt;path_info($path_info);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $path_info ( string )</dt> 
<dd>Set a new value</dd> 
<dt>ret: $path_info ( string )</dt> 
<dd>Return the current value. <p>If the optional argument $path_info is passed, the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;per_dir_config&quot;</h3>
<p>Get the dir config vector:</p>

<pre>  $per_dir_config = $r-&gt;per_dir_config();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $per_dir_config ( &quot;Apache2::ConfVector object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For an indepth discussion, refer to the Apache Server Configuration Customization in Perl chapter.</p> <h3>&quot;pool&quot;</h3>
<p>The pool associated with the request</p>

<pre>  $p = $r-&gt;pool();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $p ( &quot;APR::Pool object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;prev&quot;</h3>
<p>Pointer to the previous request if this is an internal redirect</p>

<pre>  $prev_r = $r-&gt;prev();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $prev_r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>a blessed reference to the previous (internal) request structure or &quot;undef&quot; if there is no previous request.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;proto_input_filters&quot;</h3>
<p>Get the first filter in a linked list of protocol level input filters:</p>

<pre>  $proto_input_filters      = $r-&gt;proto_input_filters();
  $prev_proto_input_filters = $r-&gt;proto_input_filters($new_proto_input_filters);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_proto_input_filters</dt> 
<dd>Set a new value</dd> 
<dt>ret: $proto_input_filters ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The first filter in the protocol level input filters chain. <p>If $new_proto_input_filters was passed, returns the previous value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>&quot;$r-&gt;proto_input_filters&quot; points to the same filter as &quot;$r-&gt;connection-&gt;input_filters&quot;.</p> <h3>&quot;proto_num&quot;</h3>
<p>Get current request's HTTP protocol version number</p>

<pre>  $proto_num = $r-&gt;proto_num();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $proto_num (integer)</dt> 
<dd>current request's HTTP protocol version number, e.g.: HTTP/1.0 == 1000, HTTP/1.1 = 1001</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;proto_output_filters&quot;</h3>
<p>Get the first filter in a linked list of protocol level output filters:</p>

<pre>  $proto_output_filters      = $r-&gt;proto_output_filters();
  $prev_proto_output_filters = $r-&gt;proto_output_filters($new_proto_output_filters);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_proto_output_filters</dt> 
<dd>Set a new value</dd> 
<dt>ret: $proto_output_filters ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The first filter in the protocol level output filters chain. <p>If $new_proto_output_filters was passed, returns the previous value.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>&quot;$r-&gt;proto_output_filters&quot; points to the same filter as &quot;$r-&gt;connection-&gt;output_filters&quot;.</p> <h3>&quot;protocol&quot;</h3>
<p>Get a string identifying the protocol that the client speaks.</p>

<pre>  $protocol = $r-&gt;protocol();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $protocl ( string )</dt> 
<dd>Typical values are &quot;HTTP/1.0&quot; or &quot;HTTP/1.1&quot;. <p>If the client didn't specify the protocol version, the default is &quot;HTTP/0.9&quot;</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;proxyreq&quot;</h3>
<p>Get/set the <i>proxyrec</i> request record member and optionally adjust other related fields.</p>

<pre>  $status = $r-&gt;proxyreq($val);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $val ( integer )</dt> 
<dd>PROXYREQ_NONE, PROXYREQ_PROXY, PROXYREQ_REVERSE, PROXYREQ_RESPONSE</dd> 
<dt>ret: $status ( integer )</dt> 
<dd>If $val is defined the <i>proxyrec</i> member will be set to that value and previous value will be returned. <p>If $val is not passed, and &quot;$r-&gt;proxyreq&quot; is not true, and the proxy request is matching the current vhost (scheme, hostname and port), the <i>proxyrec</i> member will be set to PROXYREQ_PROXY and that value will be returned. In addition &quot;$r-&gt;uri&quot; is set to &quot;$r-&gt;unparsed_uri&quot; and &quot;$r-&gt;filename&quot; is set to &quot;&quot;modperl-proxy:&quot;.$r-&gt;uri&quot;. If those conditions aren't true 0 is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example to turn a normal request into a proxy request to be handled on the same server in the &quot;PerlTransHandler&quot; phase run:</p>

<pre>  my $real_url = $r-&gt;unparsed_uri;
  $r-&gt;proxyreq(Apache2::Const::PROXYREQ_PROXY);
  $r-&gt;uri($real_url);
  $r-&gt;filename(&quot;proxy:$real_url&quot;);
  $r-&gt;handler('proxy-server');
</pre>
<p>Also remember that if you want to turn a proxy request into a non-proxy request, it's not enough to call:</p>

<pre>  $r-&gt;proxyreq(Apache2::Const::PROXYREQ_NONE);
</pre>
<p>You need to adjust &quot;$r-&gt;uri&quot; and &quot;$r-&gt;filename&quot; as well if you run that code in &quot;PerlPostReadRequestHandler&quot; phase, since if you don't -- &quot;mod_proxy&quot;'s own post_read_request handler will override your settings (as it will run after the mod_perl handler).</p>
<p>And you may also want to add</p>

<pre>  $r-&gt;set_handlers(PerlResponseHandler =&gt; []);
</pre>
<p>so that any response handlers which match apache directives will not run in addition to the mod_proxy content handler.</p> <h3>&quot;request_time&quot;</h3>
<p>Time when the request started</p>

<pre>  $request_time = $r-&gt;request_time();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $request_time (epoch seconds).</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;server&quot;</h3>
<p>Get the &quot;Apache2::Server&quot; object for the server the request $r is running under.</p>

<pre>  $s = $r-&gt;server();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $s ( &quot;Apache2::ServerRec object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;status&quot;</h3>
<p>Get/set the reply status for the client request.</p>

<pre>  $status      = $r-&gt;status();
  $prev_status = $r-&gt;status($new_status);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_status ( integer )</dt> 
<dd>If $new_status is passed the new status is assigned. <p>Normally you would use some &quot;Apache2::Const constant&quot;, e.g. &quot;Apache2::Const::REDIRECT&quot;.</p> </dd> 
<dt>ret: $newval ( integer )</dt> 
<dd>The current value. <p>If $new_status is passed the old value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Usually you will set this value indirectly by returning the status code as the handler's function result. However, there are rare instances when you want to trick Apache into thinking that the module returned an &quot;Apache2::Const::OK&quot; status code, but actually send the browser a non-OK status. This may come handy when implementing an HTTP proxy handler. The proxy handler needs to send to the client, whatever status code the proxied server has returned, while returning &quot;Apache2::Const::OK&quot; to Apache. e.g.:</p>

<pre>  $r-&gt;status($some_code);
  return Apache2::Const::OK
</pre>
<p>See also &quot;$r-&gt;status_line&quot;, which. if set, overrides &quot;$r-&gt;status&quot;.</p> <h3>&quot;status_line&quot;</h3>
<p>Get/set the response status line. The status line is a string like &quot;200 Document follows&quot; and it will take precedence over the value specified using the &quot;$r-&gt;status()&quot; described above.</p>

<pre>  $status_line      = $r-&gt;status_line();
  $prev_status_line = $r-&gt;status_line($new_status_line);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_status_line ( string )</dt> 
 
<dt>ret: $status_line ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>When discussing &quot;$r-&gt;status&quot; we have mentioned that sometimes a handler runs to a successful completion, but may need to return a different code, which is the case with the proxy server. Assuming that the proxy handler forwards to the client whatever response the proxied server has sent, it'll usually use status_line(), like so:</p>

<pre>  $r-&gt;status_line($response-&gt;code() . ' ' . $response-&gt;message());
  return Apache2::Const::OK;
</pre>
<p>In this example $response could be for example an &quot;HTTP::Response&quot; object, if &quot;LWP::UserAgent&quot; was used to implement the proxy.</p>
<p>This method is also handy when you extend the HTTP protocol and add new response codes. For example you could invent a new error code and tell Apache to use that in the response like so:</p>

<pre>  $r-&gt;status_line(&quot;499 We have been FooBared&quot;);
  return Apache2::Const::OK;
</pre>
<p>Here 499 is the new response code, and <i>We have been FooBared</i> is the custom response message.</p> <h3>&quot;subprocess_env&quot;</h3>
<p>Get/set the Apache &quot;subprocess_env&quot; table, or optionally set the value of a named entry.</p>

<pre>               $r-&gt;subprocess_env;
  $env_table = $r-&gt;subprocess_env;
  
         $r-&gt;subprocess_env($key =&gt; $val);
  $val = $r-&gt;subprocess_env($key);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $key ( string )</dt> 
 
<dt>opt arg2: $val ( string )</dt> 
 
<dt>ret: &quot;...&quot;</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>When called in VOID context with no arguments, it populate %ENV with special variables (e.g. $ENV{QUERY_STRING}) like mod_cgi does.</p>
<p>When called in a non-VOID context with no arguments, it returns an &quot;APR::Table object&quot;.</p>
<p>When the $key argument (string) is passed, it returns the corresponding value (if such exists, or &quot;undef&quot;. The following two lines are equivalent:</p>

<pre>  $val = $r-&gt;subprocess_env($key);
  $val = $r-&gt;subprocess_env-&gt;get($key);
</pre>
<p>When the $key and the $val arguments (strings) are passed, the value is set. The following two lines are equivalent:</p>

<pre>  $r-&gt;subprocess_env($key =&gt; $val);
  $r-&gt;subprocess_env-&gt;set($key =&gt; $val);
</pre>
<p>The &quot;subprocess_env&quot; &quot;table&quot; is used by &quot;Apache2::SubProcess&quot;, to pass environment variables to externally spawned processes. It's also used by various Apache modules, and you should use this table to pass the environment variables. For example if in &quot;PerlHeaderParserHandler&quot; you do:</p>

<pre>   $r-&gt;subprocess_env(MyLanguage =&gt; &quot;de&quot;);
</pre>
<p>you can then deploy &quot;mod_include&quot; and write in <i>.shtml</i> document:</p>

<pre>   &lt;!--#if expr=&quot;$MyLanguage = en&quot; --&gt;
   English
   &lt;!--#elif expr=&quot;$MyLanguage = de&quot; --&gt;
   Deutsch
   &lt;!--#else --&gt;
   Sorry
   &lt;!--#endif --&gt;
</pre> <h3>&quot;the_request&quot;</h3>
<p>First HTTP request header</p>

<pre>  $request = $r-&gt;the_request();
  $old_request = $r-&gt;uri($new_request);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_request ( string )</dt> 
 
<dt>ret: $request ( string )</dt> 
<dd>For example:  <pre>  GET /foo/bar/my_path_info?args=3 HTTP/1.0
    </pre> </dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;unparsed_uri&quot;</h3>
<p>The URI without any parsing performed</p>

<pre>  $unparsed_uri = $r-&gt;unparsed_uri();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $unparsed_uri ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>If for example the request was:</p>

<pre>  GET /foo/bar/my_path_info?args=3 HTTP/1.0
</pre>
<p>&quot;$r-&gt;uri&quot; returns:</p>

<pre>  /foo/bar/my_path_info
</pre>
<p>whereas &quot;$r-&gt;unparsed_uri&quot; returns:</p>

<pre>  /foo/bar/my_path_info?args=3
</pre> <h3>&quot;uri&quot;</h3>
<p>The path portion of the URI</p>

<pre>  $uri         = $r-&gt;uri();
  my $prec_uri = $r-&gt;uri($new_uri);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_uri ( string )</dt> 
 
<dt>ret: $uri ( string )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the example in the &quot;$r-&gt;unparsed_uri&quot; section.</p> <h3>&quot;user&quot;</h3>
<p>Get the user name, if an authentication process was successful. Or set it.</p>

<pre>  $user      = $r-&gt;user();
  $prev_user = $r-&gt;user($new_user);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $new_user ( string )</dt> 
<dd>Pass $new_user to set a new value</dd> 
<dt>ret: $user ( string )</dt> 
<dd>The current username if an authentication process was successful. <p>If $new_user was passed, the previous value is returned.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example, let's print the username passed by the client:</p>

<pre>  my ($res, $sent_pw) = $r-&gt;get_basic_auth_pw;
  return $res if $res != Apache2::Const::OK;
  print &quot;User: &quot;, $r-&gt;user;
</pre> <h2>Unsupported API</h2>
<p>&quot;Apache2::RequestRec&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;allowed_methods&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>List of allowed methods</p>

<pre>  $list = $r-&gt;allowed_methods();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $list ( &quot;Apache2::MethodList object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: Apache2::MethodList is not available at the moment</p> <h3>&quot;allowed_xmethods&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Array of extension methods</p>

<pre>  $array = $r-&gt;allowed_xmethods();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>ret: $array ( &quot;APR::ArrayHeader object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: APR::ArrayHeader is not available at the moment</p> <h3>&quot;request_config&quot;</h3>
<p>Config vector containing pointers to request's per-server config structures</p>

<pre>  $ret = $r-&gt;request_config($newval);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>opt arg1: $newval ( &quot;Apache2::ConfVector object&quot; )</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;used_path_info&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Flag for the handler to accept or reject path_info on the current request. All modules should respect the AP_REQ_ACCEPT_PATH_INFO and AP_REQ_REJECT_PATH_INFO values, while AP_REQ_DEFAULT_PATH_INFO indicates they may follow existing conventions. This is set to the user's preference upon HOOK_VERY_FIRST of the fixups.</p>

<pre>  $ret = $r-&gt;used_path_info($newval);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
 
<dt>arg1: $newval (integer)</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
