---
title: "Net::OAuth2::Profile::Password(3)"
name: "net-oauth2-profile-password"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-profile-password/"
description: "Net::OAuth2::Profile::Password – OAuth2 for web-server use"
---

<p>Net::OAuth2::Profile::Password – OAuth2 for web-server use</p> <h2>INHERITANCE</h2>
<pre> Net::OAuth2::Profile::Password
   is a Net::OAuth2::Profile
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $auth = Net::OAuth2::Profile::Password-&gt;new(...);
  $auth-&gt;get_access_token(...);</code></pre><h2>DESCRIPTION</h2>
<p>Extends &quot;DESCRIPTION&quot; in Net::OAuth2::Profile.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Net::OAuth2::Profile.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Net::OAuth2::Profile.</p>
<dl> 
<dt>Net::OAuth2::Profile::Password-&gt;<b>new</b>(%options)</dt> 
<dd> <pre> -Option           --Defined in          --Default
  client_id          Net::OAuth2::Profile  &lt;required&gt;
  client_secret      Net::OAuth2::Profile  &lt;required&gt;
  grant_type         Net::OAuth2::Profile  'password'
  hd                 Net::OAuth2::Profile  undef
  scope              Net::OAuth2::Profile  undef
  secrets_in_params  Net::OAuth2::Profile  &lt;true&gt;
  site               Net::OAuth2::Profile  undef
  state              Net::OAuth2::Profile  undef
  token_scheme       Net::OAuth2::Profile  'auth-header:Bearer'
  user_agent         Net::OAuth2::Profile  &lt;created internally&gt;
    </pre> </dd>
</dl> <dl> 
<dt>client_id =&gt; STRING</dt> 
 
<dt>client_secret =&gt; STRING</dt> 
 
<dt>grant_type =&gt; STRING</dt> 
 
<dt>hd =&gt; STRING</dt> 
 
<dt>scope =&gt; STRING</dt> 
 
<dt>secrets_in_params =&gt; BOOLEAN</dt> 
 
<dt>site =&gt; URI</dt> 
 
<dt>state =&gt; STRING</dt> 
 
<dt>token_scheme =&gt; SCHEME</dt> 
 
<dt>user_agent =&gt; LWP::UserAgent object</dt> 

</dl>  <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in Net::OAuth2::Profile.</p>
<dl> 
<dt>$obj-&gt;<b>bearer_token_scheme</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>grant_type</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>hd</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
<dt>$obj-&gt;<b>id</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Net::OAuth2::Profile</dd> 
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
<p>Extends &quot;Actions&quot; in Net::OAuth2::Profile.</p> <h3>Helpers</h3>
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
</dl> <h3>Action</h3>
<dl> 
<dt>$obj-&gt;<b>get_access_token</b>(%options)</dt> 
<dd> <pre> -Option  --Default
  password  &lt;required&gt;
  username  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>password =&gt; PASSWORD</dt> 
 
<dt>username =&gt; USER</dt> 

</dl>  <h2>COPYRIGHTS</h2>
<p>Copyrights 2013-2019 on the perl code and the related documentation <br/> by [Mark Overmeer &lt;markov@cpan.org&gt;] for SURFnet bv, The Netherlands. For other contributors see &quot;Changes&quot;.</p>
<p>Copyrights 2011-2012 by Keith Grennan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
