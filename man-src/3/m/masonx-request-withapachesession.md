---
title: "MasonX::Request::WithApacheSession(3)"
name: "masonx-request-withapachesession"
section: "3"
letter: "m"
url: "/docs/linux/man/3-masonx-request-withapachesession/"
description: "MasonX::Request::WithApacheSession – Add a session to the Mason Request object"
---

<p>MasonX::Request::WithApacheSession – Add a session to the Mason Request object</p> <h2>SYNOPSIS</h2>
<p>In your httpd.conf file:</p><pre><code>  PerlSetVar  MasonRequestClass            MasonX::Request::WithApacheSession
  PerlSetVar  MasonSessionCookieDomain     .example.com
  PerlSetVar  MasonSessionClass            Apache::Session::File
  PerlSetVar  MasonSessionDirectory        /tmp/sessions/data
  PerlSetVar  MasonSessionLockDirectory    /tmp/sessions/locks</code></pre><p>Or when creating an ApacheHandler object:</p><pre><code>  my $ah =
      HTML::Mason::ApacheHandler-&gt;new
          ( request_class =&gt; 'MasonX::Request::WithApacheSession',
            session_cookie_domain  =&gt; '.example.com',
            session_class          =&gt; 'Apache::Session::File',
            session_directory      =&gt; '/tmp/sessions/data',
            session_lock_directory =&gt; '/tmp/sessions/locks',
          );</code></pre><p>In a component:</p><pre><code>  $m-&gt;session-&gt;{foo} = 1;
  if ( $m-&gt;session-&gt;{bar}{baz} &gt; 1 ) { ... }</code></pre><h2>DESCRIPTION</h2>
<p>This module integrates &quot;Apache::Session&quot; into Mason by adding methods to the Mason Request object available in all Mason components.</p>
<p>Any subrequests created by a request share the same session.</p> <h2>USAGE</h2>
<p>To use this module you need to tell Mason to use this class for requests. This can be done in one of two ways. If you are configuring Mason via your <i>httpd.conf</i> file, simply add this:</p>

<pre>  PerlSetVar  MasonRequestClass  MasonX::Request::WithApacheSession
</pre>
<p>If you are using a <i>handler.pl</i> file, simply add this parameter to the parameters given to the ApacheHandler constructor:</p>

<pre>  request_class =&gt; 'MasonX::Request::WithApacheSession'
</pre> <h2>METHODS</h2>
<p>This class adds two methods to the Request object.</p>
<ul> <li>session <p>This method returns a hash tied to the &quot;Apache::Session&quot; class.</p> </li> <li>delete_session <p>This method deletes the existing session from persistent storage. If you are using the built-in cookie mechanism, it also deletes the cookie in the browser.</p> </li>
</ul> <h2>CONFIGURATION</h2>
<p>This module accepts quite a number of parameters, most of which are simply passed through to &quot;Apache::Session::Wrapper&quot;. For this reason, you are advised to familiarize yourself with the &quot;Apache::Session::Wrapper&quot; documentation before attempting to configure this module.</p>
<p>If you are creating your own Interp/ApacheHandler/CGIHandler object in a script or module, you should pass this object the parameters intended for &quot;Apache::Session::Wrapper&quot;, prefixed with &quot;session_&quot;. So to set the &quot;class&quot; parameter for &quot;Apache::Session::Wrapper&quot;, you pass in a &quot;session_class&quot; parameter.</p>
<p>If you are configuring Mason via your <i>httpd.conf</i> file, you should pass the &quot;StudlyCaps&quot; version of the name, prefixed by &quot;MasonSession&quot;. So the &quot;class&quot; parameter would be &quot;MasonSessionClass&quot;.</p>
<p>A few examples:</p>
<ul> <li>class becomes session_class / MasonSessionClass</li> <li>always_write becomes session_always_write / MasonSessionAlwaysWrite</li>
</ul>
<p>When running under ApacheHandler or CGIHandler, this module takes care of passing the &quot;header_object&quot; and &quot;param_object&quot; parameters to &quot;Apache::Session::Wrapper&quot;. These will be the &quot;Apache::Request&quot; or &quot;CGI.pm&quot; objects, as applicable.</p>
<p>The &quot;cookie_name&quot; parameter defaults to &quot;MasonX-Request-WithApacheSession-cookie&quot; when you use this module, instead of &quot;Apache-Session-Wrapper-cookie&quot;.</p>
<p>Finally, for backwards compatiblity, this module accepts a &quot;session_args_param&quot; parameter, which corresponds to the &quot;param_name&quot; parameter for &quot;Apache::Session::Wrapper&quot;.</p> <h2>SUPPORT</h2>
<p>As can be seen by the number of parameters above, &quot;Apache::Session&quot; has <b>way</b> too many possibilities for me to test all of them. This means there are almost certainly bugs.</p>
<p>Bug reports and requests for help should be sent to the mason-users list. See http://www.masonhq.com/resources/mailing_lists.html for more details.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p> <h2>MAINTAINER</h2>
<p>Brad Lhotsky, &lt;blhotsky@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>HTML::Mason</p>
