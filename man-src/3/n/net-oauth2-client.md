---
title: "Net::OAuth2::Client(3)"
name: "net-oauth2-client"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-oauth2-client/"
description: "Net::OAuth2::Client – client for OAuth2 access, deprecated interface"
---

<p>Net::OAuth2::Client – client for OAuth2 access, deprecated interface</p> <h2>SYNOPSIS</h2>
<pre><code>   # This module provides the deprecated interface
   my $client = Net::OAuth2::Client-&gt;new(
       $client_id,
       $client_secret,
       site =&gt; $site
   );
   my $auth = $client-&gt;web_server(
       redirect_path =&gt; "$site/auth/facebook/callback"
   );
   # interface since v0.50
   my $client = Net::OAuth2::Profile::WebServer-&gt;new(
       client_id     =&gt; $client_id,
       client_secret =&gt; $client_secret,
       site          =&gt; $site
       redirect_uri  =&gt; "$site/auth/facebook/callback"
   );</code></pre><h2>DESCRIPTION</h2>
<p>This module is kept to translate the expired interface into the new interface.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>Net::OAuth2::Client-&gt;<b>new</b>($id, $secret, %options)</dt> 
<dd>This object collects all %options to be used when <b>web_server()</b> creates a profile. <p>The $id will be translated into OPTION &quot;client_id&quot;, and $secret to &quot;client_secret&quot;.</p> </dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>id</b>()</dt> 
 
<dt>$obj-&gt;<b>secret</b>()</dt> 
 
<dt>$obj-&gt;<b>user_agent</b>()</dt> 

</dl> <h3>Actions</h3>
<dl> 
<dt>$obj-&gt;<b>password</b>(%options)</dt> 
<dd>Create a Net::OAuth2::Profile::Password object, based on all options passed with <b>new()</b>, overruled/extended by the %options passed here.</dd> 
<dt>$obj-&gt;<b>web_server</b>(%options)</dt> 
<dd>Create a Net::OAuth2::Profile::WebServer object, based on all options passed with <b>new()</b>, overruled/extended by the %options passed here.</dd>
</dl> <h2>COPYRIGHTS</h2>
<p>Copyrights 2013-2019 on the perl code and the related documentation <br/> by [Mark Overmeer &lt;markov@cpan.org&gt;] for SURFnet bv, The Netherlands. For other contributors see &quot;Changes&quot;.</p>
<p>Copyrights 2011-2012 by Keith Grennan.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
