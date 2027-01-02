---
title: "Apache2::Request(3)"
name: "apache2-request"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-request/"
description: "Apache2::Request – Methods for dealing with client request data"
---

<p>Apache2::Request – Methods for dealing with client request data</p> <h2>SYNOPSIS</h2>
<pre><code>    use Apache2::Request;
    $req = Apache2::Request-&gt;new($r);
    @foo = $req-&gt;param("foo");
    $bar = $req-&gt;args("bar");</code></pre><h2>DESCRIPTION</h2>
<p>The Apache2::Request module provides methods for parsing GET and POST parameters encoded with either <i>application/x-www-form-urlencoded</i> or <i>multipart/form-data</i>. Although Apache2::Request provides a few new APIs for accessing the parsed data, it remains largely backwards-compatible with the original 1.X API. See the &quot;PORTING from 1.X&quot; section below for a list of known issues.</p>
<p>This manpage documents the Apache2::Request package.</p> <h2>Apache2::Request</h2>
<p>The interface is designed to mimic the CGI.pm routines for parsing query parameters. The main differences are</p>
<ul> <li>&quot;Apache2::Request::new&quot; takes an environment-specific <br/> object $r as (second) argument. Newer versions of CGI.pm also accept <br/> this syntax within modperl.</li> <li>The query parameters are stored in APR::Table derived objects, and <br/> are therefore retrieved from the table by using case-insensitive keys.</li> <li>The query string is always parsed immediately, even for POST requests.</li>
</ul> <h3>new</h3>
<pre>    Apache2::Request-&gt;new($r, %args)
</pre>
<p>Creates a new Apache2::Request object.</p>

<pre>    my $req = Apache2::Request-&gt;new($r, POST_MAX =&gt; &quot;1M&quot;);
</pre>
<p>With mod_perl2, the environment object $r must be an Apache2::RequestRec object. In that case, all methods from Apache2::RequestRec are inherited. In the (default) CGI environment, $r must be an APR::Pool object.</p>
<p>The following args are optional:</p>
<ul> <li>&quot;POST_MAX&quot;, &quot;MAX_BODY&quot; <p>Limit the size of POST data (in bytes).</p> </li> <li>&quot;DISABLE_UPLOADS&quot; <p>Disable file uploads.</p> </li> <li>&quot;TEMP_DIR&quot; <p>Sets the directory where upload files are spooled. On a *nix-like that supports <b><i>link</i></b><i>(2)</i>, the TEMP_DIR should be located on the same file system as the final destination file:</p>  <pre> use Apache2::Upload;
 my $req = Apache2::Request-&gt;new($r, TEMP_DIR =&gt; &quot;/home/httpd/tmp&quot;);
 my $upload = $req-&gt;upload('file');
 $upload-&gt;link(&quot;/home/user/myfile&quot;);
    </pre> <p>For more details on &quot;link&quot;, see Apache2::Upload.</p> </li> <li>&quot;HOOK_DATA&quot; <p>Extra configuration info passed as the fourth argument to an upload hook. See the description for the next item, &quot;UPLOAD_HOOK&quot;.</p> </li> <li>&quot;UPLOAD_HOOK&quot; <p>Sets up a callback to run whenever file upload data is read. This can be used to provide an upload progress meter during file uploads. Apache will automatically continue writing the original data to $upload-&gt;fh after the hook exits.</p>  <pre>  my $transparent_hook = sub {
    my ($upload, $data, $data_len, $hook_data) = @_;
    warn &quot;$hook_data: got $data_len bytes for &quot; . $upload-&gt;name;
  };
  my $req = Apache2::Request-&gt;new($r,
                                  HOOK_DATA =&gt; &quot;Note&quot;,
                                  UPLOAD_HOOK =&gt; $transparent_hook,
                                 );
    </pre> </li>
</ul> <h3>instance</h3>
<pre>    Apache2::Request-&gt;instance($r)
</pre>
<p>The default (and only) behavior of <i>Apache2::Request</i> is to intelligently cache <b>POST</b> data for the duration of the request. Thus there is no longer the need for a separate instance() method as existed in <i>Apache2::Request</i> for Apache 1.3 - all <b>POST</b> data is always available from each and every <i>Apache2::Request</i> object created during the request's lifetime.</p>
<p>However an instance() method is aliased to new() in this release to ease the pain of porting from 1.X to 2.X.</p> <h3>param</h3>
<pre>    $req-&gt;param()
    $req-&gt;param($name)
</pre>
<p>Get the request parameters (using case-insensitive keys) by mimicking the OO interface of &quot;CGI::param&quot;.</p>

<pre>    # similar to CGI.pm
    my $foo_value   = $req-&gt;param('foo');
    my @foo_values  = $req-&gt;param('foo');
    my @param_names = $req-&gt;param;
    # the following differ slightly from CGI.pm
    # returns ref to APR::Request::Param::Table object representing
    # all (args + body) params
    my $table = $req-&gt;param;
    @table_keys = keys %$table;
</pre>
<p>In list context, or when invoked with no arguments as &quot;$req-&gt;param()&quot;, &quot;param&quot; induces libapreq2 to read and parse all remaining data in the request body. However, &quot;scalar $req-&gt;param(&quot;foo&quot;)&quot; is lazy: libapreq2 will only read and parse more data if</p>

<pre>    1) no &quot;foo&quot; param appears in the query string arguments, AND
    2) no &quot;foo&quot; param appears in the previously parsed POST data.
</pre>
<p>In this circumstance libapreq2 will read and parse additional blocks of the incoming request body until either</p>

<pre>    1) it has found the the &quot;foo&quot; param, or
    2) parsing is completed.
</pre>
<p>Observe that &quot;scalar $req-&gt;param(&quot;foo&quot;)&quot; will not raise an exception if it can locate &quot;foo&quot; in the existing body or args tables, even if the query-string parser or the body parser has failed. In all other circumstances &quot;param&quot; will throw an Apache2::Request::Error object into $@ should either parser fail.</p>

<pre>    $req-&gt;args_status(1); # set error state for query-string parser
    ok $req-&gt;param_status == 1;
    $foo = $req-&gt;param(&quot;foo&quot;);
    ok $foo == 1;
    eval { @foo = $req-&gt;param(&quot;foo&quot;) };
    ok $@-&gt;isa(&quot;Apache2::Request::Error&quot;);
    undef $@;
    eval { my $not_found = $req-&gt;param(&quot;non-existent-param&quot;) };
    ok $@-&gt;isa(&quot;Apache2::Request::Error&quot;);
    $req-&gt;args_status(0); # reset query-string parser state to &quot;success&quot;
</pre>
<p>Note: modifications to the &quot;scalar $req-&gt;param()&quot; table only affect the returned table object (the underlying C apr_table_t is <i>generated</i> from the parse data by <b>apreq_params()</b>). Modifications do not affect the actual request data, and will not be seen by other libapreq2 applications.</p> <h3>parms, params</h3>
<p>The functionality of these functions is assumed by &quot;param&quot;, so they are no longer necessary. Aliases to &quot;param&quot; are provided in this release for backwards compatibility, however they are deprecated and may be removed from a future release.</p> <h3>body</h3>
<pre>    $req-&gt;body()
    $req-&gt;body($name)
</pre>
<p>Returns an <i>APR::Request::Param::Table</i> object containing the POST data parameters of the <i>Apache2::Request</i> object.</p>

<pre>    my $body = $req-&gt;body;
</pre>
<p>An optional name parameter can be passed to return the POST data parameter associated with the given name:</p>

<pre>    my $foo_body = $req-&gt;body(&quot;foo&quot;);
</pre>
<p>More generally, body() follows the same pattern as param() with respect to its return values and argument list. The main difference is that modifications to the &quot;scalar $req-&gt;body()&quot; table affect the underlying apr_table_t attribute in apreq_request_t, so their impact will be noticed by all libapreq2 applications during this request.</p> <h3>upload</h3>
<pre>    $req-&gt;upload()
    $req-&gt;upload($name)
</pre>
<p>Requires &quot;Apache2::Upload&quot;. With no arguments, this method returns an <i>APR::Request::Param::Table</i> object in scalar context, or the names of all <i>Apache2::Upload</i> objects in list context.</p>
<p>An optional name parameter can be passed to return the <i>Apache2::Upload</i> object associated with the given name:</p>

<pre>    my $upload = $req-&gt;upload($name);
</pre>
<p>More generally, upload() follows the same pattern as param() with respect to its return values and argument list. The main difference is that its returned values are Apache2::Upload object refs, not simple scalars.</p>
<p>Note: modifications to the &quot;scalar $req-&gt;upload()&quot; table only affect the returned table object (the underlying C apr_table_t is <i>generated</i> by <b>apreq_uploads()</b>). They do not affect the actual request data, and will not be seen by other libapreq2 applications.</p> <h3>args_status</h3>
<pre>    $req-&gt;args_status()
</pre>
<p>Get the <i>APR</i> status code of the query-string parser. APR_SUCCESS on success, error otherwise.</p> <h3>body_status</h3>
<pre>    $req-&gt;body_status()
</pre>
<p>Get the current <i>APR</i> status code of the parsed POST data. APR_SUCCESS when parser has completed, APR_INCOMPLETE if parser has more data to parse, APR_EINIT if no post data has been parsed, error otherwise.</p> <h3>param_status</h3>
<pre>    $req-&gt;param_status()
</pre>
<p>In scalar context, this returns &quot;args_status&quot; if there was an error during the query-string parse, otherwise this returns &quot;body_status&quot;, ie</p>

<pre>    $req-&gt;args_status || $req-&gt;body_status
</pre>
<p>In list context &quot;param_status&quot; returns the list &quot;(args_status, body_status)&quot;.</p> <h3>parse</h3>
<pre>    $req-&gt;parse()
</pre>
<p>Forces the request to be parsed immediately. In void context, this will throw an APR::Request::Error should the either the query-string or body parser fail. In all other contexts it will return the two parsers' combined <i>APR</i> status code</p>

<pre>    $req-&gt;body_status || $req-&gt;args_status
</pre>
<p>However &quot;parse&quot; should be avoided in most normal situations. For example, in a mod_perl content handler it is more efficient to write</p>

<pre>    sub handler {
        my $r = shift;
        my $req = Apache2::Request-&gt;new($r);
        $r-&gt;discard_request_body;   # efficiently parses the request body
        my $parser_status = $req-&gt;body_status;
        #...
    }
</pre>
<p>Calling &quot;$r-&gt;discard_request_body&quot; outside the content handler is generally a mistake, so use &quot;$req-&gt;parse&quot; there, but <b>only as a last resort</b>. The Apache2::Request API is <b>designed</b> around a lazy-parsing scheme, so calling &quot;parse&quot; should not affect the behavior of any other methods.</p> <h2>SUBCLASSING Apache2::Request</h2>
<p>If the instances of your subclass are hash references then you can actually inherit from Apache2::Request as long as the Apache2::Request object is stored in an attribute called &quot;r&quot; or &quot;_r&quot;. (The Apache2::Request class effectively does the delegation for you automagically, as long as it knows where to find the Apache2::Request object to delegate to.) For example:</p>

<pre>        package MySubClass;
        use Apache2::Request;
        our @ISA = qw(Apache2::Request);
        sub new {
                my($class, @args) = @_;
                return bless { r =&gt; Apache2::Request-&gt;new(@args) }, $class;
        }
</pre> <h2>PORTING from 1.X</h2>
<p>This is the complete list of changes to existing methods from Apache2::Request 1.X. These issues need to be addressed when porting 1.X apps to the new 2.X API.</p>
<ul> <li>Apache2::Upload is now a separate module. Applications <br/> requiring the upload API must &quot;use Apache2::Upload&quot; in 2.X. <br/> This is easily addressed by preloading the modules during <br/> server startup.</li> <li>You can no longer add (or set or delete) parameters in the <br/> &quot;scalar $req-&gt;param&quot;, &quot;scalar $req-&gt;args&quot; or <br/> &quot;scalar $req-&gt;body&quot; tables. Nor can you add (or set or delete) <br/> cookies in the &quot;scalar $req-&gt;jar&quot; table.</li> <li>instance() is now identical to new(), and is now deprecated. It <br/> may be removed from a future 2.X release.</li> <li>&quot;param&quot; includes the functionality of parms() and params(), so <br/> they are now deprecated and may be removed from a future 2.X release.</li> <li>&quot;param&quot; called in a list context no longer returns a unique list of <br/> parameters. The returned list contains multiple instances of the <br/> parameter name for multivalued fields.</li>
</ul> <h2>SEE ALSO</h2>
<p>APR::Request::Param, APR::Request::Error, Apache2::Upload, Apache2::Cookie, <b>APR::Table</b>(3).</p> <h2>COPYRIGHT</h2>
<pre>  Licensed to the Apache Software Foundation (ASF) under one or more
  contributor license agreements.  See the NOTICE file distributed with
  this work for additional information regarding copyright ownership.
  The ASF licenses this file to You under the Apache License, Version 2.0
  (the &quot;License&quot;); you may not use this file except in compliance with
  the License.  You may obtain a copy of the License at
      http://www.apache.org/licenses/LICENSE-2.0
  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an &quot;AS IS&quot; BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License.
</pre>
