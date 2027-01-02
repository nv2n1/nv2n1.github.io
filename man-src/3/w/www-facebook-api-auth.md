---
title: "WWW::Facebook::API::Auth(3)"
name: "www-facebook-api-auth"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-facebook-api-auth/"
description: "WWW::Facebook::API::Auth – Facebook Authentication"
---

<p>WWW::Facebook::API::Auth – Facebook Authentication</p> <h2>SYNOPSIS</h2>
<pre><code>    use WWW::Facebook::API;</code></pre><h2>DESCRIPTION</h2>
<p>Methods for accessing auth with WWW::Facebook::API</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>base</dt> 
<dd>Returns the WWW::Facebook::API base object.</dd> 
<dt>new</dt> 
<dd>Constructor.</dd> 
<dt><b>create_token()</b></dt> 
<dd>auth.createToken of the Facebook API. Will always return the token string, regardles of the &quot;parse&quot; setting in WWW::Facebook::API:  <pre>    $token = $client-&gt;auth-&gt;create_token;
    </pre> </dd> 
<dt>get_session( $token )</dt> 
<dd>auth.getSession of the Facebook API. If you have the desktop attribute set to true and $token isn't passed in, the return value from &quot;$client-&gt;auth-&gt;create_token&quot; will be used. If the desktop attribute is set to false the $token must be the auth_token returned from Facebook to your web app for that user:  <pre>    if ( $q-&gt;param('auth_token')  ) {
        $client-&gt;auth-&gt;get_session( $q-&gt;param('auth_token') );
    }
    </pre> <p>&quot;get_session&quot; automatically sets &quot;session_uid&quot;, &quot;session_key&quot;, and &quot;session_expires&quot; for $client. It returns nothing.</p> </dd> 
<dt>login( sleep =&gt; $sleep , browser =&gt; $browser_cmd )</dt> 
<dd>Only for desktop apps. It first calls &quot;create_token&quot; to get a valid token. It then opens the user's default browser and have them sign in to the Facebook application. If &quot;browser&quot; is passed in, the module will use that string as the command to execute, e.g.:  <pre>    system qq($browser_cmd &quot;$login_url&quot;);
    </pre> <p>After the browser is called, it will pause for $sleep seconds (or 15 seconds if $sleep is not defined), to give the user time to log in. The method returns the session token created by &quot;create_token&quot;.</p> </dd> 
<dt>expire_session( %params)</dt> 
<dd>Implementation of the auth.expireSession function.  <pre>    $result = $client-&gt;auth-&gt;expire_session();
    </pre> </dd> 
<dt>promote_session( %params)</dt> 
<dd>Implementation of the auth.promoteSession function.  <pre>    $result = $client-&gt;auth-&gt;promote_session();
    </pre> </dd> 
<dt>revoke_authorization( %params)</dt> 
<dd>Implementation of the auth.revokeAuthorization function.  <pre>    $result = $client-&gt;auth-&gt;revoke_authorization();
    </pre> </dd> 
<dt>revoke_extended_permission( %params)</dt> 
<dd>Implementation of the auth.revokeExtendedPermission function.  <pre>    $result = $client-&gt;auth-&gt;revoke_extended_permission(
                    perm =&gt; 'email',
                    uid  =&gt; $uid
    );
    </pre> </dd> 
<dt><b>logout()</b></dt> 
<dd>Sends a POST to http://www.facebook.com/logout.php, with the parameter &quot;confirm&quot; set to 1 (Cf. http://developers.facebook.com/documentation.php?v=1.0&amp;doc=auth )</dd>
</dl> <h2>PRIVATE METHODS</h2>
<dl> 
<dt><b>_use_http_uri()</b></dt> 
<dd>Makes the WFA object's server URI scheme http. Uses &quot;_flip_scheme&quot;.</dd> 
<dt><b>_use_https_uri()</b></dt> 
<dd>Makes the WFA object's server URI scheme https. Uses &quot;_flip_scheme&quot;.</dd> 
<dt>_flip_scheme( $make_https )</dt> 
<dd>If $make_https is true, the scheme becomes https. If false, the scheme becomes http. The WFA object's &quot;server_uri&quot; attribute is then set to use that scheme.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Token needed for call to get_session</dt> 
<dd>You are running a desktop app and you did not pass a token into get_session. You can create a token by calling <b>create_token()</b> or (better) <b>login()</b>. <p>You are running a web app and the user hasn't logged in to Facebook for your web app. When the user does so, an auth_token will be returned (as a parameter) to your callback url. Use that auth_token for the session.</p> </dd> 
<dt>Don't know how to open browser for the system %s</dt> 
<dd>The module doesn't know the command to use to open a browser on the given system. If you passed in &quot;browser&quot; to <b>login()</b>, it can use that string as the command to execute to open the login url.</dd> 
<dt>Cannot use login method with web app</dt> 
<dd>The <b>login()</b> method is not able to be used to sign in when using a web app. See the Facebook TOS A.9.iv.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>WWW::Facebook::API::Auth requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>See WWW::Facebook::API</p> <h2>INCOMPATIBILITIES</h2>
<p>None.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-www-facebook-api@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>David Romano &quot;&lt;unobe@cpan.org&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007-2010, David Romano &quot;&lt;unobe@cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
