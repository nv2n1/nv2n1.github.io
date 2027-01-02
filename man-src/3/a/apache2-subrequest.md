---
title: "Apache2::SubRequest(3)"
name: "apache2-subrequest"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-subrequest/"
description: "Apache2::SubRequest – Perl API for Apache subrequests"
---

<p>Apache2::SubRequest – Perl API for Apache subrequests</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::SubRequest ();
  
  # run internal redirects at once
  $r-&gt;internal_redirect($new_uri);
  $r-&gt;internal_redirect_handler($new_uri);
  
  # create internal redirect objects
  $subr = $r-&gt;lookup_uri("/foo");
  $subr = $r-&gt;lookup_method_uri("GET", "/tmp/bar")
  $subr = $r-&gt;lookup_file("/tmp/bar");
  # optionally manipulate the output through main request filters
  $subr = $r-&gt;lookup_uri("/foo", $r-&gt;output_filters);
  # now run them
  my $rc = $subr-&gt;run;</code></pre><h2>Description</h2>
<p>&quot;Apache2::SubRequest&quot; contains API for creating and running of Apache sub-requests.</p>
<p>&quot;Apache2::SubRequest&quot; is a sub-class of &quot;Apache2::RequestRec object&quot;.</p> <h2>API</h2>
<p>&quot;Apache2::SubRequest&quot; provides the following functions and/or methods:</p> <h3>&quot;DESTROY&quot;</h3>
<p>Free the memory associated with a sub request:</p>

<pre>  undef $subr; # but normally don't do that
</pre>
<dl> 
<dt>obj: $subr ( &quot;Apache2::SubRequest object&quot; )</dt> 
<dd>The sub request to finish</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>&quot;DESTROY&quot; is called automatically when $subr goes out of scope.</p>
<p>If you want to free the memory earlier than that (for example if you run several subrequests), you can &quot;undef&quot; the object as:</p>

<pre>  undef $subr;
</pre>
<p>but never call &quot;DESTROY&quot; explicitly, since it'll result in &quot;ap_destroy_sub_req&quot; being called more than once, resulting in multiple brain injuries and certain hair loss.</p> <h3>&quot;internal_redirect&quot;</h3>
<p>Redirect the current request to some other uri internally</p>

<pre>  $r-&gt;internal_redirect($new_uri);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $new_uri ( string )</dt> 
<dd>The URI to replace the current request with</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>In case that you want some other request to be served as the top-level request instead of what the client requested directly, call this method from a handler, and then immediately return &quot;Apache2::Const::OK&quot;. The client will be unaware the a different request was served to her behind the scenes.</p> <h3>&quot;internal_redirect_handler&quot;</h3>
<p>Identical to &quot;internal_redirect&quot;, plus automatically sets &quot;$r-&gt;content_type&quot; is of the sub-request to be the same as of the main request, if &quot;$r-&gt;handler&quot; is true.</p>

<pre>  $r-&gt;internal_redirect_handler($new_uri);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $new_uri ( string )</dt> 
<dd>The URI to replace the current request with.</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This function is designed for things like actions or CGI scripts, when using &quot;AddHandler&quot;, and you want to preserve the content type across an internal redirect.</p> <h3>&quot;lookup_file&quot;</h3>
<p>Create a subrequest for the given file. This sub request can be inspected to find information about the requested file</p>

<pre>  $ret = $r-&gt;lookup_file($new_file);
  $ret = $r-&gt;lookup_file($new_file, $next_filter);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $new_file ( string )</dt> 
<dd>The file to lookup</dd> 
<dt>opt arg2: $next_filter ( &quot;Apache2::Filter&quot; )</dt> 
<dd>See &quot;$r-&gt;lookup_uri&quot; for details.</dd> 
<dt>ret: $ret ( &quot;Apache2::SubRequest object&quot; )</dt> 
<dd>The sub request record.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;$r-&gt;lookup_uri&quot; for further discussion.</p> <h3>&quot;lookup_method_uri&quot;</h3>
<p>Create a sub request for the given URI using a specific method. This sub request can be inspected to find information about the requested URI</p>

<pre>  $ret = $r-&gt;lookup_method_uri($method, $new_uri);
  $ret = $r-&gt;lookup_method_uri($method, $new_uri, $next_filter);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $method ( string )</dt> 
<dd>The method to use in the new sub request (e.g. &quot;GET&quot;)</dd> 
<dt>arg2: $new_uri ( string )</dt> 
<dd>The URI to lookup</dd> 
<dt>opt arg3: $next_filter ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>See &quot;$r-&gt;lookup_uri&quot; for details.</dd> 
<dt>ret: $ret ( &quot;Apache2::SubRequest object&quot; )</dt> 
<dd>The sub request record.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See &quot;$r-&gt;lookup_uri&quot; for further discussion.</p> <h3>&quot;lookup_uri&quot;</h3>
<p>Create a sub request from the given URI. This sub request can be inspected to find information about the requested URI.</p>

<pre>  $ret = $r-&gt;lookup_uri($new_uri);
  $ret = $r-&gt;lookup_uri($new_uri, $next_filter);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $new_uri ( string )</dt> 
<dd>The URI to lookup</dd> 
<dt>opt arg2: $next_filter ( &quot;Apache2::Filter object&quot; )</dt> 
<dd>The first filter the subrequest should pass the data through. If not specified it defaults to the first connection output filter for the main request &quot;$r-&gt;proto_output_filters&quot;. So if the subrequest sends any output it will be filtered only once. If for example you desire to apply the main request's output filters to the sub-request output as well pass &quot;$r-&gt;output_filters&quot; as an argument.</dd> 
<dt>ret: $ret ( &quot;Apache2::SubRequest object&quot; )</dt> 
<dd>The sub request record</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Here is an example of a simple subrequest which serves uri <i>/new_uri</i>:</p>

<pre>  sub handler {
      my $r = shift;
  
      my $subr = $r-&gt;lookup_uri(&quot;/new_uri&quot;);
      $subr-&gt;run;
  
      return Apache2::Const::OK;
  }
</pre>
<p>If let's say you have three request output filters registered to run for the main request:</p>

<pre>  PerlOutputFilterHandler MyApache2::SubReqExample::filterA
  PerlOutputFilterHandler MyApache2::SubReqExample::filterB
  PerlOutputFilterHandler MyApache2::SubReqExample::filterC
</pre>
<p>and you wish to run them all, the code needs to become:</p>

<pre>      my $subr = $r-&gt;lookup_uri(&quot;/new_uri&quot;, $r-&gt;output_filters);
</pre>
<p>and if you wish to run them all, but the first one (&quot;filterA&quot;), the code needs to be adjusted to be:</p>

<pre>      my $subr = $r-&gt;lookup_uri(&quot;/new_uri&quot;, $r-&gt;output_filters-&gt;next);
</pre> <h3>&quot;run&quot;</h3>
<p>Run a sub-request</p>

<pre>  $rc = $subr-&gt;run();
</pre>
<dl> 
<dt>obj: $subr ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The sub-request (e.g. returned by &quot;lookup_uri&quot;)</dd> 
<dt>ret: $rc ( integer )</dt> 
<dd>The return code of the handler (&quot;Apache2::Const::OK&quot;, &quot;Apache2::Const::DECLINED&quot;, etc.)</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>Unsupported API</h2>
<p>&quot;Apache2::SubRequest&quot; also provides auto-generated Perl interface for a few other methods which aren't tested at the moment and therefore their API is a subject to change. These methods will be finalized later as a need arises. If you want to rely on any of the following methods please contact the the mod_perl development mailing list so we can help each other take the steps necessary to shift the method to an officially supported API.</p> <h3>&quot;internal_fast_redirect&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Redirect the current request to a sub_req, merging the pools</p>

<pre>  $r-&gt;internal_fast_redirect($sub_req);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $sub_req ( string )</dt> 
<dd>A subrequest created from this request</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: httpd-2.0/modules/http/http_request.c declares this function as:</p>

<pre>  /* XXX: Is this function is so bogus and fragile that we deep-6 it? */
</pre>
<p>do we really want to expose it to mod_perl users?</p> <h3>&quot;lookup_dirent&quot;</h3>
<p>META: Autogenerated - needs to be reviewed/completed</p>
<p>Create a sub request for the given apr_dir_read result. This sub request can be inspected to find information about the requested file</p>

<pre>  $lr = $r-&gt;lookup_dirent($finfo);
  $lr = $r-&gt;lookup_dirent($finfo, $subtype);
  $lr = $r-&gt;lookup_dirent($finfo, $subtype, $next_filter);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $finfo ( &quot;APR::Finfo object&quot; )</dt> 
<dd>The apr_dir_read result to lookup</dd> 
<dt>arg2: $subtype ( integer )</dt> 
<dd>What type of subrequest to perform, one of;  <pre>  Apache2::SUBREQ_NO_ARGS     ignore r-&gt;args and r-&gt;path_info
  Apache2::SUBREQ_MERGE_ARGS  merge  r-&gt;args and r-&gt;path_info
    </pre> </dd> 
<dt>arg3: $next_filter ( integer )</dt> 
<dd>The first filter the sub_request should use. If this is NULL, it defaults to the first filter for the main request</dd> 
<dt>ret: $lr ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The new request record</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>META: where do we take the apr_dir_read result from?</p> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
