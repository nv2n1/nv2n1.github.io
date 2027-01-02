---
title: "AnyEvent::XMPP::Ext::Version(3)"
name: "anyevent-xmpp-ext-version"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-version/"
description: "AnyEvent::XMPP::Ext::Version – Software version"
---

<p>AnyEvent::XMPP::Ext::Version – Software version</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Ext::Version;
   my $version = AnyEvent::XMPP::Ext::Version-&gt;new;
   $version-&gt;set_name    ("My client");
   $version-&gt;set_version ("0.3");
   $version-&gt;set_os      (`uname -a`);
   $disco-&gt;enable_feature ($version-&gt;disco_feature);</code></pre><h2>DESCRIPTION</h2>
<p>This module defines an extension to provide the abilities to answer to software version requests and to request software version from other entities.</p>
<p>See also XEP-0092</p>
<p>This class is derived from AnyEvent::XMPP::Ext and can be added as extension to objects that implement the AnyEvent::XMPP::Extendable interface or derive from it.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>Creates a new software version handle.</dd> 
<dt><b>set_name ($name)</b></dt> 
<dd>This method sets the software $name string, the default is &quot;AnyEvent::XMPP&quot;.</dd> 
<dt><b>set_version ($version)</b></dt> 
<dd>This method sets the software $version string that is replied. <p>The default is $AnyEvent::XMPP::VERSION.</p> </dd> 
<dt><b>set_os ($os)</b></dt> 
<dd>This method sets the operating system string $os. If you pass undef the string will be removed. <p>The default is no operating system string at all.</p> <p>You may want to pass something like this:</p>  <pre>   $version-&gt;set_os (`uname -s -r -m -o`);
    </pre> </dd> 
<dt><b>request_version ($con, </b><b>$dest</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method sends a version request to $dest on the connection $con. <p>$cb is the callback that will be called if either an error occured or the result was received. The callback will also be called after the default IQ timeout for the connection $con. The second argument for the callback will be either undef if no error occured or a AnyEvent::XMPP::Error::IQ error. The first argument will be a hash reference with the following fields:</p> </dd>
</dl> <dl> 
<dt>jid</dt> 
<dd>The JID of the entity this version reply belongs to.</dd> 
<dt>version</dt> 
<dd>The software version string of the entity.</dd> 
<dt>name</dt> 
<dd>The software name of the entity.</dd> 
<dt>os</dt> 
<dd>The operating system of the entity, which might be undefined if none was provided.</dd>
</dl> <p>Here an example of the structure of the hash reference:</p>

<pre>  {
     jid     =&gt; 'juliet@capulet.com/balcony',
     name    =&gt; 'Exodus',
     version =&gt; '0.7.0.4',
     os      =&gt; 'Windows-XP 5.01.2600',
  }
</pre> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
