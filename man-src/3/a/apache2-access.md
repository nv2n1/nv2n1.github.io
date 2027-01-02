---
title: "Apache2::Access(3)"
name: "apache2-access"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-access/"
description: "Apache2::Access – A Perl API for Apache request object: Access, Authentication and Authorization."
---

<p>Apache2::Access – A Perl API for Apache request object: Access, Authentication and Authorization.</p> <h2>Synopsis</h2>
<pre><code>  use Apache2::Access ();
  
  # allow only GET method
  $r-&gt;allow_methods(1, qw(GET));
  
  # Apache Options value
  $options = $r-&gt;allow_options();
  
  # Apache AllowOverride value
  $allow_override = $r-&gt;allow_overrides();
  
  # which Options are allowed by AllowOverride (since Apache 2.2)
  $allow_override_opts = $r-&gt;allow_override_opts();
  
  # auth name ("foo bar")
  $auth_name = $r-&gt;auth_name();
  
  # auth type
  $auth_type = $r-&gt;auth_type();
  $r-&gt;auth_type("Digest");
  
  # Basic authentication process
  my ($rc, $passwd) = $r-&gt;get_basic_auth_pw();
  
  # the login name of the remote user (RFC1413)
  $remote_logname = $r-&gt;get_remote_logname();
  
  # dynamically figure out which auth has failed
  $r-&gt;note_auth_failure();
  
  # note Basic auth failure
  $r-&gt;note_basic_auth_failure();
  
  # note Digest auth failure
  $r-&gt;note_digest_auth_failure();
  
  # Apache Request value(s)
  $requires = $r-&gt;requires();
  
  # Apache Satisfy value (as a number)
  $satisfy = $r-&gt;satisfies();
  
  # check whether some auth is configured
  $need_auth = $r-&gt;some_auth_required();</code></pre><h2>Description</h2>
<p>The API provided by this module deals with access, authentication and authorization phases.</p>
<p>&quot;Apache2::Access&quot; extends &quot;Apache2::RequestRec&quot;.</p> <h2>API</h2>
<p>&quot;Apache2::Access&quot; provides the following functions and/or methods:</p> <h3>&quot;allow_methods&quot;</h3>
<p>Specify which HTTP methods are allowed</p>

<pre>  $r-&gt;allow_methods($reset);
  $r-&gt;allow_methods($reset, @methods);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>arg1: $reset ( boolean )</dt> 
<dd>If a true value is passed all the previously allowed methods are removed. Otherwise the list is left intact.</dd> 
<dt>opt arg2: @methods ( array of strings )</dt> 
<dd>a list of HTTP methods to be allowed (e.g. &quot;GET&quot; and &quot;POST&quot;)</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example: here is how to allow only &quot;GET&quot; and &quot;POST&quot; methods, regardless to what was the previous setting:</p>

<pre>  $r-&gt;allow_methods(1, qw(GET POST));
</pre> <h3>&quot;allow_options&quot;</h3>
<p>Retrieve the value of &quot;Options&quot; for this request</p>

<pre>  $options = $r-&gt;allow_options();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $options ( integer )</dt> 
<dd>the &quot;Options&quot; bitmask. Normally used with bitlogic operators against &quot;Apache2::Const :options constants&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example if the configuration for the current request was:</p>

<pre>  Options None
  Options Indexes FollowSymLinks
</pre>
<p>The following applies:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:options);
  $r-&gt;allow_options &amp; Apache2::Const::OPT_INDEXES;   # TRUE
  $r-&gt;allow_options &amp; Apache2::Const::OPT_SYM_LINKS; # TRUE
  $r-&gt;allow_options &amp; Apache2::Const::OPT_EXECCGI;   # FALSE
</pre> <h3>&quot;allow_overrides&quot;</h3>
<p>Retrieve the value of &quot;AllowOverride&quot; for this request</p>

<pre>  $allow_override = $r-&gt;allow_overrides();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $allow_override ( integer )</dt> 
<dd>the &quot;AllowOverride&quot; bitmask. Normally used with bitlogic operators against &quot;Apache2::Const :override constants&quot;.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>For example if the configuration for the current request was:</p>

<pre>  AllowOverride AuthConfig
</pre>
<p>The following applies:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:override);
  $r-&gt;allow_overrides &amp; Apache2::Const::OR_AUTHCFG; # TRUE
  $r-&gt;allow_overrides &amp; Apache2::Const::OR_LIMIT; # FALSE
</pre> <h3>&quot;allow_override_opts&quot;</h3>
<p>Retrieve the bitmask of allowed &quot;Options&quot; set by &quot;AllowOverride Options=...&quot; for this request</p>

<pre>  $override_opts = $r-&gt;allow_override_opts();
</pre>
<p>Enabling single options was introduced in Apache 2.2. For Apache 2.0 this function returns &quot;Apache2::Const::OPT_UNSET&quot; | &quot;Apache2::Const::OPT_ALL&quot; | &quot;Apache2::Const::OPT_INCNOEXEC&quot; | &quot;Apache2::Const::OPT_SYM_OWNER&quot; | &quot;Apache2::Const::OPT_MULTI&quot;, which corresponds to the default value (if not set) for Apache 2.2.</p>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $override_opts ( integer )</dt> 
<dd>the override options bitmask. Normally used with bitlogic operators against &quot;Apache2::Const :options constants&quot;.</dd> 
<dt>since: 2.0.3</dt> 

</dl>
<p>For example if the configuration for the current request was:</p>

<pre>  AllowOverride Options=Indexes,ExecCGI
</pre>
<p>The following applies:</p>

<pre>  use Apache2::Const -compile =&gt; qw(:options);
  $r-&gt;allow_override_opts &amp; Apache2::Const::OPT_EXECCGI; # TRUE
  $r-&gt;allow_override_opts &amp; Apache2::Const::OPT_SYM_LINKS; # FALSE
</pre> <h3>&quot;auth_name&quot;</h3>
<p>Get/set the current Authorization realm (the per directory configuration directive &quot;AuthName&quot;):</p>

<pre>  $auth_name = $r-&gt;auth_name();
  $auth_name = $r-&gt;auth_name($new_auth_name);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>opt arg1: $new_auth_name ( string )</dt> 
<dd>If $new_auth_name is passed a new &quot;AuthName&quot; value is set</dd> 
<dt>ret: &quot;$&quot; ( integer )</dt> 
<dd>The current value of &quot;AuthName&quot;</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>The &quot;AuthName&quot; directive creates protection realm within the server document space. To quote RFC 1945 &quot;These realms allow the protected resources on a server to be partitioned into a set of protection spaces, each with its own authentication scheme and/or authorization database.&quot; The client uses the root URL of the server to determine which authentication credentials to send with each HTTP request. These credentials are tagged with the name of the authentication realm that created them. Then during the authentication stage the server uses the current authentication realm, from &quot;$r-&gt;auth_name&quot;, to determine which set of credentials to authenticate.</p> <h3>&quot;auth_type&quot;</h3>
<p>Get/set the type of authorization required for this request (the per directory configuration directive &quot;AuthType&quot;):</p>

<pre>  $auth_type = $r-&gt;auth_type();
  $auth_type = $r-&gt;auth_type($new_auth_type);
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>opt arg1: $new_auth_type ( string )</dt> 
<dd>If $new_auth_type is passed a new &quot;AuthType&quot; value is set</dd> 
<dt>ret: &quot;$&quot; ( integer )</dt> 
<dd>The current value of &quot;AuthType&quot;</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Normally &quot;AuthType&quot; would be set to &quot;Basic&quot; to use the basic authentication scheme defined in RFC 1945, <i>Hypertext Transfer</i> <i>Protocol -- HTTP/1.0</i>. However, you could set to something else and implement your own authentication scheme.</p> <h3>&quot;get_basic_auth_pw&quot;</h3>
<p>Get the password from the request headers</p>

<pre>  my ($rc, $passwd) = $r-&gt;get_basic_auth_pw();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret1: $rc ( &quot;Apache2::Const constant&quot; )</dt> 
<dd>&quot;Apache2::Const::OK&quot; if the $passwd value is set (and assured a correct value in &quot;$r-&gt;user&quot;); otherwise it returns an error code, either &quot;Apache2::Const::HTTP_INTERNAL_SERVER_ERROR&quot; if things are really confused, &quot;Apache2::Const::HTTP_UNAUTHORIZED&quot; if no authentication at all seemed to be in use, or &quot;Apache2::Const::DECLINED&quot; if there was authentication, but it wasn't &quot;Basic&quot; (in which case, the caller should presumably decline as well).</dd> 
<dt>ret2: $ret (string)</dt> 
<dd>The password as set in the headers (decoded)</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>If &quot;AuthType&quot; is not set, this handler first sets it to &quot;Basic&quot;.</p> <h3>&quot;get_remote_logname&quot;</h3>
<p>Retrieve the login name of the remote user (RFC1413)</p>

<pre>  $remote_logname = $r-&gt;get_remote_logname();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $remote_logname ( string )</dt> 
<dd>The username of the user logged in to the client machine, or an empty string if it could not be determined via RFC1413, which involves querying the client's identd or auth daemon.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>Do not confuse this method with &quot;$r-&gt;user&quot;, which provides the username provided by the user during the server authentication.</p> <h3>&quot;note_auth_failure&quot;</h3>
<p>Setup the output headers so that the client knows how to authenticate itself the next time, if an authentication request failed. This function works for both basic and digest authentication</p>

<pre>  $r-&gt;note_auth_failure();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl>
<p>This method requires &quot;AuthType&quot; to be set to &quot;Basic&quot; or &quot;Digest&quot;. Depending on the setting it'll call either &quot;$r-&gt;note_basic_auth_failure&quot; or &quot;$r-&gt;note_digest_auth_failure&quot;.</p> <h3>&quot;note_basic_auth_failure&quot;</h3>
<p>Setup the output headers so that the client knows how to authenticate itself the next time, if an authentication request failed. This function works only for basic authentication</p>

<pre>  $r-&gt;note_basic_auth_failure();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;note_digest_auth_failure&quot;</h3>
<p>Setup the output headers so that the client knows how to authenticate itself the next time, if an authentication request failed. This function works only for digest authentication.</p>

<pre>  $r-&gt;note_digest_auth_failure();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: no return value</dt> 
 
<dt>since: 2.0.00</dt> 

</dl> <h3>&quot;requires&quot;</h3>
<p>Retrieve information about all of the requires directives for this request</p>

<pre>  $requires = $r-&gt;requires
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $requires ( ARRAY ref )</dt> 
<dd>Returns an array reference of hash references, containing information related to the &quot;require&quot; directive.</dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>This is normally used for access control.</p>
<p>For example if the configuration had the following require directives:</p>

<pre>    Require user  goo bar
    Require group bar tar
</pre>
<p>this method will return the following datastructure:</p>

<pre>  [
    {
      'method_mask' =&gt; -1,
      'requirement' =&gt; 'user goo bar'
    },
    {
      'method_mask' =&gt; -1,
      'requirement' =&gt; 'group bar tar'
    }
  ];
</pre>
<p>The <i>requirement</i> field is what was passed to the &quot;Require&quot; directive. The <i>method_mask</i> field is a bitmask which can be modified by the &quot;Limit&quot; directive, but normally it can be safely ignored as it's mostly used internally. For example if the configuration was:</p>

<pre>    Require user goo bar
    Require group bar tar
    &lt;Limit POST&gt;
       Require valid-user
    &lt;/Limit&gt;
</pre>
<p>and the request method was &quot;POST&quot;, &quot;$r-&gt;requires&quot; will return:</p>

<pre>  [
    {
      'method_mask' =&gt; -1,
      'requirement' =&gt; 'user goo bar'
    },
    {
      'method_mask' =&gt; -1,
      'requirement' =&gt; 'group bar tar'
    }
    {
      'method_mask' =&gt; 4,
      'requirement' =&gt; 'valid-user'
    }
  ];
</pre>
<p>But if the request method was &quot;GET&quot;, it will return only:</p>

<pre>  [
    {
      'method_mask' =&gt; -1,
      'requirement' =&gt; 'user goo bar'
    },
    {
      'method_mask' =&gt; -1,
      'requirement' =&gt; 'group bar tar'
    }
  ];
</pre>
<p>As you can see Apache gives you the requirements relevant for the current request, so the <i>method_mask</i> is irrelevant.</p>
<p>It is also a good time to remind that in the general case, access control directives should not be placed within a &lt;Limit&gt; section. Refer to the Apache documentation for more information.</p>
<p>Using the same configuration and assuming that the request was of type POST, the following code inside an Auth handler:</p>

<pre>  my %require =
      map { my ($k, $v) = split /\s+/, $_-&gt;{requirement}, 2; ($k, $v||'') }
      @{ $r-&gt;requires };
</pre>
<p>will populate %require with the following pairs:</p>

<pre>  'group' =&gt; 'bar tar',
  'user' =&gt; 'goo bar',
  'valid-user' =&gt; '',
</pre> <h3>&quot;satisfies&quot;</h3>
<p>How the requires lines must be met. What's the applicable value of the &quot;Satisfy&quot; directive:</p>

<pre>  $satisfy = $r-&gt;satisfies();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $satisfy ( integer )</dt> 
<dd>How the requirements must be met. One of the &quot;Apache2::Const :satisfy constants&quot;: <p>&quot;Apache2::Const::SATISFY_ANY&quot;, &quot;Apache2::Const::SATISFY_ALL&quot; and &quot;Apache2::Const::SATISFY_NOSPEC&quot;.</p> </dd> 
<dt>since: 2.0.00</dt> 

</dl>
<p>See the documentation for the &quot;Satisfy&quot; directive in the Apache documentation.</p> <h3>&quot;some_auth_required&quot;</h3>
<p>Can be used within any handler to determine if any authentication is required for the current request:</p>

<pre>  $need_auth = $r-&gt;some_auth_required();
</pre>
<dl> 
<dt>obj: $r ( &quot;Apache2::RequestRec object&quot; )</dt> 
<dd>The current request</dd> 
<dt>ret: $need_auth ( boolean )</dt> 
<dd>TRUE if authentication is required, FALSE otherwise</dd> 
<dt>since: 2.0.00</dt> 

</dl> <h2>See Also</h2>
<p>mod_perl 2.0 documentation.</p> <h2>Copyright</h2>
<p>mod_perl 2.0 and its core modules are copyrighted under The Apache Software License, Version 2.0.</p> <h2>Authors</h2>
<p>The mod_perl development team and numerous contributors.</p>
