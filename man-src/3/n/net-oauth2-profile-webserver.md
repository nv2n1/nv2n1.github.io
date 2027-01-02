---
title: "Net::OAuth2::Profile::WebServer(3)"
name: "net-oauth2-profile-webserver"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-profile-webserver/"
description: "Net::OAuth2::Profile::WebServer – OAuth2 for web-server use"
---

<p>Net::OAuth2::Profile::WebServer – OAuth2 for web-server use</p> <h2>INHERITANCE</h2>
<pre> Net::OAuth2::Profile::WebServer
   is a Net::OAuth2::Profile
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # See examples/psgi/
  my $auth = Net::OAuth2::Profile::WebServer-&gt;new
    ( name           =&gt; 'Google Contacts'
    , client_id      =&gt; $id
    , client_secret  =&gt; $secret
    , site           =&gt; 'https://accounts.google.com'
    , scope          =&gt; 'https://www.google.com/m8/feeds/'
    , authorize_path    =&gt; '/o/oauth2/auth'
    , access_token_path =&gt; '/o/oauth2/token'
    , protected_resource_url
        =&gt;  'https://www.google.com/m8/feeds/contacts/default/full'
    );
  # Let user ask for a grant from the resource owner
  print $auth-&gt;authorize_response-&gt;as_string;
  # or, in Plack:   redirect $auth-&gt;authorize;
  # Prove your identity at the authorization server
  # The $info are the parameters from the callback to your service, it
  # will contain a 'code' value.
  my $access_token  = $auth-&gt;get_access_token($info-&gt;{code});
  # communicate with the resource serve
  my $response      = $access_token-&gt;get('/me');
  $response-&gt;is_success
      or die "error: " . $response-&gt;status_line;
  print "Yay, it worked: " . $response-&gt;decoded_content;</code></pre><h2>DESCRIPTION</h2>
<p>Use OAuth2 in a WebServer context. Read the DETAILS section, far below this man-page before you start implementing this interface.</p>
<p>Extends &quot;DESCRIPTION&quot; in Net::OAuth2::Profile.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Net::OAuth2::Profile.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Net::OAuth2::Profile.</p>
<dl> 
<dt>Net::OAuth2::Profile::WebServer-&gt;<b>new</b>(%options)</dt> 
<dd> <pre> -Option           --Defined in          --Default
  auto_save                                &lt;set token's changed flag&gt;
  client_id          Net::OAuth2::Profile  &lt;required&gt;
  client_secret      Net::OAuth2::Profile  &lt;required&gt;
  grant_type         Net::OAuth2::Profile  'authorization_code'
  hd                 Net::OAuth2::Profile  undef
  redirect_uri                             undef
  referer                                  undef
  scope              Net::OAuth2::Profile  undef
  secrets_in_params  Net::OAuth2::Profile  &lt;true&gt;
  site               Net::OAuth2::Profile  undef
  state              Net::OAuth2::Profile  undef
  token_scheme       Net::OAuth2::Profile  'auth-header:Bearer'
  user_agent         Net::OAuth2::Profile  &lt;created internally&gt;
    </pre> </dd>
</dl> <dl> 
<dt>auto_save =&gt; CODE</dt> 
<dd>When a new token is received or refreshed, it usually needs to get save into a database or file. The moment you receive a new token is clear, but being aware of refreshes in your main program is a hassle. Read more about configuring this in the &quot;DETAILS&quot; section below.</dd> 
<dt>client_id =&gt; STRING</dt> 
 
<dt>client_secret =&gt; STRING</dt> 
 
<dt>grant_type =&gt; STRING</dt> 
 
<dt>hd =&gt; STRING</dt> 
 
<dt>redirect_uri =&gt; URI</dt> 
 
<dt>referer =&gt; URI</dt> 
<dd>Adds a &quot;Referer&quot; header to each request. Some servers check whether provided redirection uris point to the same server the page where the link was found.</dd> 
<dt>scope =&gt; STRING</dt> 
 
<dt>secrets_in_params =&gt; BOOLEAN</dt> 
 
<dt>site =&gt; URI</dt> 
 
<dt>state =&gt; STRING</dt> 
 
<dt>token_scheme =&gt; SCHEME</dt> 
 
<dt>user_agent =&gt; LWP::UserAgent object</dt> 

</dl>  <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in Net::OAuth2::Profile.</p>
<dl> 
<dt>$obj-&gt;<b>auto_save</b>()</dt> 
 
<dt>$obj-&gt;<b>bearer_token_scheme</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>grant_type</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>hd</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>id</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>redirect_uri</b>()</dt> 
 
<dt>$obj-&gt;<b>referer</b>( [$uri] )</dt> 
 
<dt>$obj-&gt;<b>scope</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>secret</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>site</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>state</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>user_agent</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd>
</dl> <h3>Actions</h3>
<p>Extends &quot;Actions&quot; in Net::OAuth2::Profile.</p>
<dl> 
<dt>$obj-&gt;<b>authorize</b>(%options)</dt> 
<dd>On initial contact of a new user, you have to redirect to the resource owner. Somewhere in the near future, your application will be contacted again by the same user but then with an authorization grant code. <p>Only the most common %options are listed... there may be more: read the docs on what your server expects.</p>  <pre> -Option       --Default
  client_id      new(client_id)
  response_type  'code'
  scope          undef
  state          undef
    </pre> </dd>
</dl> <dl> 
<dt>client_id =&gt; STRING</dt> 
 
<dt>response_type =&gt; STRING</dt> 
 
<dt>scope =&gt; STRING</dt> 
 
<dt>state =&gt; STRING</dt> 

</dl> <p>example:</p>

<pre>  my $auth = Net::OAuth2::Profile::WebServer-&gt;new(...);
  # From the Plack demo, included in this distribution (on CPAN)
  get '/get' =&gt; sub { redirect $auth-&gt;authorize };
  # In generic HTTP, see method authorize_response
  use HTTP::Status 'HTTP_TEMPORARY_REDIRECT';   # 307
  print HTTP::Response-&gt;new
    ( HTTP_TEMPORARY_REDIRECT =&gt; 'Get authorization grant'
    , [ Location =&gt; $auth-&gt;authorize ]
    )-&gt;as_string;
</pre> <dl> 
<dt>$obj-&gt;<b>authorize_response</b>( [$request] )</dt> 
<dd>Convenience wrapper around <b>authorize()</b>, to produce a complete HTTP::Response object to be sent back.</dd> 
<dt>$obj-&gt;<b>get_access_token</b>(CODE, %options)</dt> 
<dd> <pre> -Option       --Default
  client_id      new(client_id)
  client_secret  new(client_secret)
    </pre> </dd>
</dl> <dl> 
<dt>client_id =&gt; STRING</dt> 
 
<dt>client_secret =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>update_access_token</b>($token, %options)</dt> 
<dd>Ask the server for a new token. You may pass additional %options as pairs. However, this method is often triggered automatically, in which case you can to use the &quot;refresh_token_params&quot; option of <b>new()</b>. <p>example:</p>  <pre>  $auth-&gt;update_access_token($token);
  $token-&gt;refresh;   # nicer
    </pre> </dd>
</dl> <h3>Helpers</h3>
<p>Extends &quot;Helpers&quot; in Net::OAuth2::Profile.</p>
<dl> 
<dt>$obj-&gt;<b>add_token</b>($request, $token, $scheme)</dt> 
<dd>Inherited, see &quot;Helpers&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>build_request</b>($method, $uri, $params)</dt> 
<dd>Inherited, see &quot;Helpers&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>params_from_response</b>($response, $reason)</dt> 
<dd>Inherited, see &quot;Helpers&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>site_url</b>( &lt;$uri|$path&gt;, $params )</dt> 
<dd>Inherited, see &quot;Helpers&quot; in Net::OAuth2::Profile</dd>
</dl> <h2>DETAILS</h2>
<p>OAuth2 is a server-server protocol, not the usual client-server set-up. The consequence is that the protocol handlers on both sides will not wait for another during the communication: the remote uses callback urls to pass on the response. Your side of the communication, your webservice, needs to re-group these separate processing steps into logical sessions.</p> <h3>The process</h3>
<p>The client side of the process has three steps, nicely described in &lt;https://tools.ietf.org/html/rfc6749|RFC6749&gt;</p>
<dl> 
<dt>1. Send an authorization request to resource owner</dt> 
<dd>It needs a &quot;client_id&quot;: usually the name of the service where you want get access to. The answer is a redirect, based on the &quot;redirection_uri&quot; which you usually pass on. Additional &quot;scope&quot;, &quot;state&quot;, and &quot;hd&quot; parameters can be needed or useful. The redirect will provide you with (amongst other things) a &quot;code&quot; parameter.</dd> 
<dt>2. Translate the code into an access token</dt> 
<dd>With the code, you go to an authorization server which will validate your existence. An access token (and sometimes a refresh token) are returned.</dd> 
<dt>3. Address the protected resource</dt> 
<dd>The access token, usually a 'bearer' token, is added to each request to the resource you want to address. The token may refresh itself when needed.</dd>
</dl> <h3>Saving the token</h3>
<p>Your application must implement a persistent session, probably in a database or file. The session information is kept in an Net::OAuth2::AccessToken object, and does contain more facts than just the access token.</p>
<p>Let's discuss the three approaches.</p>
<p><i>no saving</i></p>
<p>The Plack example contained in the CPAN distribution of this module is a single process server. The tokens are administered in the memory of the process. It is nice to test your settings, but probably not realistic for any real-life application.</p>
<p><i>automatic saving</i></p>
<p>When your own code is imperative:</p>

<pre>  my $auth = Net::OAuth2::Profile::WebServer-&gt;new
    ( ...
    , auto_save =&gt; \&amp;save_session
    );
  sub save_session($$)
  {   my ($profile, $token) = @_;
      ...
  }
</pre>
<p>When your own code is object oriented:</p>

<pre>  sub init(...)
  {  my ($self, ...) = @_;
     my $auth = Net::OAuth2::Profile::WebServer-&gt;new
       ( ...
       , auto_save =&gt; sub { $self-&gt;save_session(@_) }
       );
  }
  sub save_session($$)
  {   my ($self, $profile, $token) = @_;
      ...
  }
</pre>
<p><i>explicit saving</i></p>
<p>In this case, do not use new(auto_save).</p> <h2>COPYRIGHTS</h2>
<p>Copyrights 2013-2019 on the perl code and the related documentation <br/> by [Mark Overmeer &lt;markov@cpan.org&gt;] for SURFnet bv, The Netherlands. For other contributors see &quot;Changes&quot;.</p>
<p>Copyrights 2011-2012 by Keith Grennan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
