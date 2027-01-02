---
title: "Apache2::HookRun(3)"
name: "apache2-hookrun"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-hookrun/"
description: "Apache2::HookRun – Perl API for Invoking Apache HTTP phases"
---

<p>Apache2::HookRun – Perl API for Invoking Apache HTTP phases</p> <h2>Synopsis</h2>
<pre><code>  # httpd.conf
  PerlProcessConnectionHandler MyApache2::PseudoHTTP::handler
  #file:MyApache2/PseudoHTTP.pm
  #---------------------------
  package MyApache2::PseudoHTTP;
  
  use Apache2::HookRun ();
  use Apache2::RequestUtil ();
  use Apache2::RequestRec ();
  
  use Apache2::Const -compile =&gt; qw(OK DECLINED DONE SERVER_ERROR);
  
  # implement the HTTP protocol cycle in protocol handler
  sub handler {
      my $c = shift;
      my $r = Apache2::RequestRec-&gt;new($c);
  
      # register any custom callbacks here, e.g.:
      # $r-&gt;push_handlers(PerlAccessHandler =&gt; \&amp;my_access);
  
      $rc = $r-&gt;run_post_read_request();
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      $rc = $r-&gt;run_translate_name;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      $rc = $r-&gt;run_map_to_storage;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      # this must be run all a big havoc will happen in the following
      # phases
      $r-&gt;location_merge($path);
  
      $rc = $r-&gt;run_header_parser;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      my $args = $r-&gt;args || '';
      if ($args eq 'die') {
          $r-&gt;die(Apache2::Const::SERVER_ERROR);
          return Apache2::Const::DONE;
      }
  
      $rc = $r-&gt;run_access_checker;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      $rc = $r-&gt;run_auth_checker;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      $rc = $r-&gt;run_check_user_id;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      $rc = $r-&gt;run_type_checker;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      $rc = $r-&gt;run_fixups;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      # $r-&gt;run_handler is called internally by $r-&gt;invoke_handler,
      # invoke_handler sets all kind of filters, and does a few other
      # things but it's possible to call $r-&gt;run_handler, bypassing
      # invoke_handler
      $rc = $r-&gt;invoke_handler;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      $rc = $r-&gt;run_log_transaction;
      return $rc unless $rc == Apache2::Const::OK or $rc == Apache2::Const::DECLINED;
  
      return Apache2::Const::OK;
  }</code></pre><h2>Description</h2>
<p>&quot;Apache2::HookRun&quot; exposes parts of the Apache HTTP protocol implementation, responsible for invoking callbacks for each HTTP Request cycle phase.</p>
<p>Armed with that API, you could run some of the http protocol framework parts when implementing your own protocols. For example see how HTTP AAA (access, auth and authz) hooks are called from a protocol handler, implementing a command server, which has nothing to do with HTTP. Also you can see in Synopsis how to re-implement Apache HTTP cycle in the protocol handler.</p>
<p>Using this API you could probably also change the normal Apache behavior (e.g. invoking some hooks earlier than normal, or later), but before doing that you will probably need to spend some time reading through the Apache C code. That's why some of the methods in this document, point you to the specific functions in the Apache source code. If you just try to use the methods from this module, without understanding them well, don't be surprised if you will get some nasty crashes, from which mod_perl can't protect you.</p> <h2>API</h2>
<p>&quot;Apache2::HookRun&quot; provides the following functions and/or methods:</p> <h3>&quot;die&quot;</h3>
<p>Kill the current request</p>

<pre>  $r-&gt;die($type);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $type ( integer )</dt> 
<dd>Why the request is dieing. Expects an Apache status constant.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method doesn't really abort the request, it just handles the sending of the error response, logging the error and such. You want to take a look at the internals of ap_die() in <i>httpd-2.0/modules/http/http_request.c</i> for more details.</p> <h3>&quot;invoke_handler&quot;</h3>
<p>Run the response phase.</p>

<pre>  $rc = $r-&gt;invoke_handler();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::HTTP_...&quot;</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>invoke_handler() allows modules to insert filters, sets a default handler if none is set, runs run_handler() and handles some errors.</p>
<p>For more details see ap_invoke_handler() in <i>httpd-2.0/server/config.c</i>.</p> <h3>&quot;run_access_checker&quot;</h3>
<p>Run the resource access control phase.</p>

<pre>  $rc = $r-&gt;run_access_checker();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>the current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, &quot;Apache2::HTTP_...&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This phase runs before a user is authenticated, so this hook is really to apply additional restrictions independent of a user. It also runs independent of '&quot;Require&quot;' directive usage.</p> <h3>&quot;run_auth_checker&quot;</h3>
<p>Run the authentication phase.</p>

<pre>  $rc = $r-&gt;run_auth_checker();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>the current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, &quot;Apache2::HTTP_...&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This phase is used to check to see if the resource being requested is available for the authenticated user (&quot;$r-&gt;user&quot; and &quot;$r-&gt;ap_auth_type&quot;).</p>
<p>It runs after the access_checker and check_user_id hooks.</p>
<p>Note that it will only be called if Apache determines that access control has been applied to this resource (through a '&quot;Require&quot;' directive).</p> <h3>&quot;run_check_user_id&quot;</h3>
<p>Run the authorization phase.</p>

<pre>  $rc = $r-&gt;run_check_user_id();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, &quot;Apache2::HTTP_...&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This hook is used to analyze the request headers, authenticate the user, and set the user information in the request record (&quot;$r-&gt;user&quot; and &quot;$r-&gt;ap_auth_type&quot;).</p>
<p>This hook is only run when Apache determines that authentication/authorization is required for this resource (as determined by the '&quot;Require&quot;' directive).</p>
<p>It runs after the access_checker hook, and before the auth_checker hook.</p> <h3>&quot;run_fixups&quot;</h3>
<p>Run the fixup phase.</p>

<pre>  $rc = $r-&gt;run_fixups();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, &quot;Apache2::HTTP_...&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This phase allows modules to perform module-specific fixing of HTTP header fields. This is invoked just before the response phase.</p> <h3>&quot;run_handler&quot;</h3>
<p>Run the response phase.</p>

<pre>  $rc = $r-&gt;run_handler();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The request_rec</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, &quot;Apache2::HTTP_...&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>run_handler() is called internally by invoke_handler(). Use run_handler() only if you want to bypass the extra functionality provided by invoke_handler().</p> <h3>&quot;run_header_parser&quot;</h3>
<p>Run the header parser phase.</p>

<pre>  $rc = $r-&gt;run_header_parser();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>&quot;Apache2::Const::OK&quot; or &quot;Apache2::Const::DECLINED&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;run_log_transaction&quot;</h3>
<p>Run the logging phase.</p>

<pre>  $rc = $r-&gt;run_log_transaction();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, &quot;Apache2::HTTP_...&quot;</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This hook allows modules to perform any module-specific logging activities over and above the normal server things.</p> <h3>&quot;run_map_to_storage&quot;</h3>
<p>Run the map_to_storage phase.</p>

<pre>  $rc = $r-&gt;run_map_to_storage();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>&quot;Apache2::Const::DONE&quot; (or &quot;Apache2::HTTP_*&quot;) if this contextless request was just fulfilled (such as &quot;TRACE&quot;), &quot;Apache2::Const::OK&quot; if this is not a file, and &quot;Apache2::Const::DECLINED&quot; if this is a file. The core map_to_storage (&quot;Apache2::HOOK_RUN_LAST&quot;) will directory_walk() and file_walk() the &quot;$r-&gt;filename&quot; (all internal C functions).</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This phase allows modules to set the per_dir_config based on their own context (such as &quot;&lt;Proxy&gt;&quot; sections) and responds to contextless requests such as &quot;TRACE&quot; that need no security or filesystem mapping based on the filesystem.</p> <h3>&quot;run_post_read_request&quot;</h3>
<p>Run the post_read_request phase.</p>

<pre>  $rc = $r-&gt;run_post_read_request();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot; or &quot;Apache2::Const::DECLINED&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This phase is run right after read_request() or internal_redirect(), and not run during any subrequests. This hook allows modules to affect the request immediately after the request has been read, and before any other phases have been processes. This allows modules to make decisions based upon the input header fields</p> <h3>&quot;run_translate_name&quot;</h3>
<p>Run the translate phase.</p>

<pre>  $rc = $r-&gt;run_translate_name();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, &quot;Apache2::HTTP_...&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This phase gives modules an opportunity to translate the URI into an actual filename. If no modules do anything special, the server's default rules will be applied.</p> <h3>&quot;run_type_checker&quot;</h3>
<p>Run the type_checker phase.</p>

<pre>  $rc = $r-&gt;run_type_checker();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>the current request</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The status of the current phase run: &quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, &quot;Apache2::HTTP_...&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This phase is used to determine and/or set the various document type information bits, like &quot;Content-type&quot; (via &quot;$r-&gt;content_type&quot;), language, etc.</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
