---
title: "Catalyst::Plugin::Session::State::Cookie(3)"
name: "catalyst-plugin-session-state-cookie"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-session-state-cookie/"
description: "Catalyst::Plugin::Session::State::Cookie – Maintain session IDs using cookies."
---

<p>Catalyst::Plugin::Session::State::Cookie – Maintain session IDs using cookies.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst qw/Session Session::State::Cookie Session::Store::Foo/;</code></pre><h2>DESCRIPTION</h2>
<p>In order for Catalyst::Plugin::Session to work the session ID needs to be stored on the client, and the session data needs to be stored on the server.</p>
<p>This plugin stores the session ID on the client using the cookie mechanism.</p> <h2>METHODS</h2>
<dl> 
<dt>make_session_cookie</dt> 
<dd>Returns a hash reference with the default values for new cookies.</dd> 
<dt>update_session_cookie $hash_ref</dt> 
<dd>Sets the cookie based on &quot;cookie_name&quot; in the response object.</dd> 
<dt>calc_expiry</dt> 
 
<dt>calculate_session_cookie_expires</dt> 
 
<dt>cookie_is_rejecting</dt> 
 
<dt>delete_session_id</dt> 
 
<dt>extend_session_id</dt> 
 
<dt>get_session_cookie</dt> 
 
<dt>get_session_id</dt> 
 
<dt>set_session_id</dt> 

</dl> <h2>EXTENDED METHODS</h2>
<dl> 
<dt>prepare_cookies</dt> 
<dd>Will restore if an appropriate cookie is found.</dd> 
<dt>finalize_cookies</dt> 
<dd>Will set a cookie called &quot;session&quot; if it doesn't exist or if its value is not the current session id.</dd> 
<dt>setup_session</dt> 
<dd>Will set the &quot;cookie_name&quot; parameter to its default value if it isn't set.</dd>
</dl> <h2>CONFIGURATION</h2>
<dl> 
<dt>cookie_name</dt> 
<dd>The name of the cookie to store (defaults to &quot;Catalyst::Utils::apprefix($c) . '_session'&quot;).</dd> 
<dt>cookie_domain</dt> 
<dd>The name of the domain to store in the cookie (defaults to current host)</dd> 
<dt>cookie_expires</dt> 
<dd>Number of seconds from now you want to elapse before cookie will expire. Set to 0 to create a session cookie, ie one which will die when the user's browser is shut down.</dd> 
<dt>cookie_secure</dt> 
<dd>If this attribute <b>set to 0</b> the cookie will not have the secure flag. <p>If this attribute <b>set to 1</b> (or true for backward compatibility) - the cookie sent by the server to the client will get the secure flag that tells the browser to send this cookie back to the server only via HTTPS.</p> <p>If this attribute <b>set to 2</b> then the cookie will get the secure flag only if the request that caused cookie generation was sent over https (this option is not good if you are mixing https and http in your application).</p> <p>Default value is 0.</p> </dd> 
<dt>cookie_httponly</dt> 
<dd>If this attribute <b>set to 0</b>, the cookie will not have HTTPOnly flag. <p>If this attribute <b>set to 1</b>, the cookie will got HTTPOnly flag that should prevent client side Javascript accessing the cookie value - this makes some sort of session hijacking attacks significantly harder. Unfortunately not all browsers support this flag (MSIE 6 SP1+, Firefox 3.0.0.6+, Opera 9.5+); if a browser is not aware of HTTPOnly the flag will be ignored.</p> <p>Default value is 1.</p> <p>Note1: Many people are confused by the name &quot;HTTPOnly&quot; - it <b>does not mean</b> that this cookie works only over HTTP and not over HTTPS.</p> <p>Note2: This parameter requires Catalyst::Runtime 5.80005 otherwise is skipped.</p> </dd> 
<dt>cookie_samesite</dt> 
<dd>This attribute configures the value of the SameSite &lt;https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie/SameSite&gt; flag. <p>If set to None, the cookie will be sent when making cross origin requests, including following links from other origins. This requires the &quot;cookie_secure&quot; flag to be set.</p> <p>If set to Lax, the cookie will not be included when embedded in or fetched from other origins, but will be included when following cross origin links.</p> <p>If set to Strict, the cookie will not be included for any cross origin requests, including links from different origins.</p> <p>Default value is &quot;Lax&quot;. This is the default modern browsers use.</p> <p>Note: This parameter requires Catalyst::Runtime 5.90125 otherwise is skipped.</p> </dd> 
<dt>cookie_path</dt> 
<dd>The path of the request url where cookie should be baked.</dd>
</dl>
<p>For example, you could stick this in MyApp.pm:</p>

<pre>    __PACKAGE__-&gt;config( 'Plugin::Session' =&gt; {
        cookie_domain  =&gt; '.mydomain.com',
    });
</pre> <h2>CAVEATS</h2>
<p>Sessions have to be created before the first write to be saved. For example:</p>

<pre>    sub action : Local {
        my ( $self, $c ) = @_;
        $c-&gt;res-&gt;write(&quot;foo&quot;);
        $c-&gt;session( ... );
        ...
    }
</pre>
<p>Will cause a session ID to not be set, because by the time a session is actually created the headers have already been sent to the client.</p> <h2>SEE ALSO</h2>
<p>Catalyst, Catalyst::Plugin::Session.</p> <h2>AUTHORS</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>CONTRIBUTORS</h2>
<p>This module is derived from Catalyst::Plugin::Session::FastMmap code, and has been heavily modified since.</p>
<p>Andrew Ford</p>
<p>Andy Grundman</p>
<p>Christian Hansen</p>
<p>Marcus Ramberg</p>
<p>Jonathan Rockway &lt;jrockway@cpan.org&gt;</p>
<p>Sebastian Riedel</p>
<p>Florian Ragwitz</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005 - 2009 the Catalyst::Plugin::Session::State::Cookie &quot;AUTHORS&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
