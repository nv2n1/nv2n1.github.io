---
title: "Net::OAuth2::AccessToken(3)"
name: "net-oauth2-accesstoken"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-accesstoken/"
description: "Net::OAuth2::AccessToken – This object represents a received (bearer) token, and offers ways to use it and maintain it."
---

<pre>  Net::OAuth2::AccessToken - OAuth2 bearer token
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $auth    = Net::OAuth2::Profile::WebServer-&gt;new(...);
  my $session = $auth-&gt;get_access_token($code, ...);
  # $session is a Net::OAuth2::AccessToken object
  if($session-&gt;error)
  {   print $session-&gt;error_description;
  }
  my $response = $session-&gt;get($request);
  my $response = $session-&gt;get($header, $content);
  print $session-&gt;to_string;  # JSON
  # probably better to set new(auto_refresh), but you may do:
  $session-&gt;refresh if $session-&gt;expired;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a received (bearer) token, and offers ways to use it and maintain it. A better name for this module would include <b>client</b> <b>or session</b>.</p>
<p>A &quot;bearer token&quot; is an abstract proof of your existence: different services or potentially different physical servers are able to exchange information about your session based on this, for instance whether someone logged-in while showing the token.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>Net::OAuth2::AccessToken-&gt;<b>new</b>(%options)</dt> 
<dd> <pre> -Option           --Default
  access_token       undef
  auto_refresh       &lt;false&gt;
  changed            &lt;false&gt;
  error              undef
  error_description  &lt;value of error&gt;
  error_uri          undef
  expires_at         undef
  expires_in         undef
  profile            &lt;required&gt;
  refresh_always     BOOLEAN
  refresh_token      false
  scope              undef
  token_type         undef
    </pre> </dd>
</dl> <dl> 
<dt>access_token =&gt; STRING</dt> 
 
<dt>auto_refresh =&gt; BOOLEAN</dt> 
<dd>Refresh the token when expired.</dd> 
<dt>changed =&gt; BOOLEAN</dt> 
<dd>[0.52] The token (session) needs to be saved.</dd> 
<dt>error =&gt; STRING</dt> 
<dd>Set when an error has occurred, the token is not valid. This is not numerical.</dd> 
<dt>error_description =&gt; STRING</dt> 
<dd>A humanly readible explanation on the error. This defaults to the string set with the &quot;error&quot; option, which is not nice to read.</dd> 
<dt>error_uri =&gt; URI</dt> 
<dd>Where to find more details about the error.</dd> 
<dt>expires_at =&gt; TIMESTAMP</dt> 
<dd>Expire this token after TIMESTAMP (as produced by the <b>time()</b> function)</dd> 
<dt>expires_in =&gt; SECONDS</dt> 
<dd>Expire the token SECONDS after the initiation of this object.</dd> 
<dt>profile =&gt; Net::OAuth2::Profile object</dt> 
 
<dt>refresh_always =&gt; BOOLEAN</dt> 
<dd>[0.53] Auto-refresh the token at each use.</dd> 
<dt>refresh_token =&gt; STRING</dt> 
<dd>[0.53] Token which can be used to refresh the token, after it has expired or earlier.</dd> 
<dt>scope =&gt; URL</dt> 
 
<dt>token_type =&gt; TYPE</dt> 

</dl> 
<dl> 
<dt>Net::OAuth2::AccessToken-&gt;<b>session_thaw</b>($session, %options)</dt> 
<dd>Pass in the output of a <b>session_freeze()</b> call in the past (maybe even for an older version of this module) and get the token object revived. This $session is a HASH. <p>You may pass any of the parameters for <b>new()</b> as %options, to overrule the values inside the $session.</p>  <pre> -Option --Default
  profile  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>profile =&gt; Net::OAuth2::Profile object</dt> 

</dl> <p>example:</p>

<pre>  my $auth    = Net::OAuth2::Profile::WebServer-&gt;new(...);
  my $token   = $auth-&gt;get_access_token(...);
  my $session = $token-&gt;session_freeze;
  # now save $session in database or file
  ...
  # restore session
  my $auth    = Net::OAuth2::Profile::WebServer-&gt;new(...);
  my $token   = Net::OAuth2::AccessToken-&gt;session_thaw($session
    , profile =&gt; $auth);
</pre> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>access_token</b>()</dt> 
<dd>Returns the (base64 encoded version of the) access token. The token will get updated first, if it has expired and refresh_token is enabled, or when new(auto_refresh) is set. <p>It does not matter that the token is base64 encoded or not: it will always need to be base64 encoded during transport.</p> </dd> 
<dt>$obj-&gt;<b>attribute</b>(NAME)</dt> 
<dd>[0.58] Sometimes, the token gets attributes which are not standard; they have no official accessor (yet?). You can get them with this generic accessor.</dd> 
<dt>$obj-&gt;<b>changed</b>( [BOOLEAN] )</dt> 
<dd>[0.52] The session (token) needs to be saved, because any of the crucial parameters have been modified and &quot;auto_save&quot; is not defined by the profile.</dd> 
<dt>$obj-&gt;<b>hd</b>()</dt> 
 
<dt>$obj-&gt;<b>profile</b>()</dt> 
 
<dt>$obj-&gt;<b>scope</b>()</dt> 
 
<dt>$obj-&gt;<b>state</b>()</dt> 
 
<dt>$obj-&gt;<b>token_type</b>()</dt> 

</dl>
<p><i>errors</i></p>
<p>When the token is received (hence this object created) it be the result of an error. It is the way the original code was designed...</p>
<dl> 
<dt>$obj-&gt;<b>error</b>()</dt> 
 
<dt>$obj-&gt;<b>error_description</b>()</dt> 
 
<dt>$obj-&gt;<b>error_uri</b>()</dt> 

</dl>
<p><i>Expiration</i></p>
<dl> 
<dt>$obj-&gt;<b>auto_refresh</b>()</dt> 
 
<dt>$obj-&gt;<b>expired</b>( [$after] )</dt> 
<dd>Returns true when the token has an expiration set and that time has passed. We use this token $after this check: to avoid the token to timeout inbetween, we take (by default 15 seconds) margin.</dd> 
<dt>$obj-&gt;<b>expires_at</b>( [$timestamp] )</dt> 
<dd>Returns the expiration timestamp of this token (true) or &quot;undef&quot; (false) when it is not set.</dd> 
<dt>$obj-&gt;<b>expires_in</b>()</dt> 
<dd>Returns the number of seconds left, before the token is expired. That may be negative.</dd> 
<dt>$obj-&gt;<b>refresh_always</b>()</dt> 
 
<dt>$obj-&gt;<b>refresh_token</b>()</dt> 
 
<dt>$obj-&gt;<b>update_token</b>( $token, $tokentype, $expires_at, [$refresh_token] )</dt> 
<dd>Change the token.</dd>
</dl> <h3>Actions</h3>
<dl> 
<dt>$obj-&gt;<b>refresh</b>()</dt> 
<dd>Refresh the token, even if it has not expired yet. Returned is the new access_token value, which may be undef on failure.</dd> 
<dt>$obj-&gt;<b>session_freeze</b>(%options)</dt> 
<dd>This returns a SESSION (a flat HASH) containing all token parameters which needs to be saved to be able to restore this token later. This SESSION can be passed to <b>session_thaw()</b> to get revived. <p>The &quot;changed&quot; flag will be cleared by this method.</p> <p>Be sure that your storage is character-set aware. For instance, you probably want to set 'mysql_enable_utf8' when you store this in a MySQL database. Perl's JSON module will output utf8 by default.</p> </dd> 
<dt>$obj-&gt;<b>to_json</b>()</dt> 
<dd>Freeze this object into JSON. The JSON syntax is also used by the OAuth2 protocol, so a logical choice to provide. However, generically, the <b>session_freeze()</b> method provided.</dd>
</dl>
<p><i>HTTP</i></p>
<p>The token can be encoded in transport protocol in different ways. Using these method will add the token to the HTTP messages sent.</p>
<dl> 
<dt>$obj-&gt;<b>delete</b>( $uri, [$header, [$content]] )</dt> 
 
<dt>$obj-&gt;<b>get</b>( $uri, [$header, [$content]] )</dt> 
 
<dt>$obj-&gt;<b>post</b>( $uri, [$header, [$content]] )</dt> 
 
<dt>$obj-&gt;<b>put</b>( $uri, [$header, [$content]] )</dt> 
 
<dt>$obj-&gt;<b>request</b>($request)</dt> 

</dl> <h2>COPYRIGHTS</h2>
<p>Copyrights 2013-2019 on the perl code and the related documentation <br/> by [Mark Overmeer &lt;markov@cpan.org&gt;] for SURFnet bv, The Netherlands. For other contributors see &quot;Changes&quot;.</p>
<p>Copyrights 2011-2012 by Keith Grennan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
