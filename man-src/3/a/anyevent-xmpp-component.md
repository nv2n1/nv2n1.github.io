---
title: "AnyEvent::XMPP::Component(3)"
name: "anyevent-xmpp-component"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-component/"
description: "AnyEvent::XMPP::Component – \"XML\" stream that implements the XEP-0114"
---

<p>AnyEvent::XMPP::Component – &quot;XML&quot; stream that implements the XEP-0114</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Component;
   my $con = AnyEvent::XMPP::Component-&gt;new (
                domain =&gt; 'chat.jabber.org'
                host   =&gt; 'jabber.org',
                port   =&gt; 5347,
                secret =&gt; 'insecurepasswordforthehackers'
             );
   $con-&gt;reg_cb (session_ready =&gt; sub { ... });
   $con-&gt;connect;</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a XMPP connection to a server that authenticates as component.</p>
<p>This module is a subclass of &quot;AnyEvent::XMPP::Connection&quot; and inherits all methods. For example &quot;reg_cb&quot; and the stanza sending routines.</p>
<p>For additional events that can be registered to look below in the EVENTS section.</p>
<p>Please note that for component several functionality in AnyEvent::XMPP::Connection might have no effect or not the desired effect. Basically you should use the AnyEvent::XMPP::Component as component and only handle events the handle with incoming data. And only use functions that send stanzas.</p>
<p>No effect has the event &quot;stream_pre_authentication&quot; and the &quot;authenticate&quot; method of AnyEvent::XMPP::Connection, because those handle the usual SASL or iq-auth authentication. &quot;Jabber&quot; components have a completly different authentication mechanism.</p>
<p>Also note that the support for some XEPs in AnyEvent::XMPP::Ext is just thought for client side usage, if you miss any functionaly don't hesitate to ask the author or send him a patch! (See AnyEvent::XMPP for contact information).</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>This is the constructor. It takes the same arguments as the constructor of AnyEvent::XMPP::Connection along with a few others: <p><b>NOTE</b>: Please note that some arguments that AnyEvent::XMPP::Connection usually takes have no effect when using this class. (That would be the 'username', 'password', 'resource' and 'jid' arguments for example.)</p> </dd>
</dl> <dl> 
<dt>secret =&gt; $secret</dt> 
<dd>$secret is the secret that will be used for authentication with the server.</dd>
</dl>  <h2>EVENTS</h2>
<p>These additional events can be registered on with &quot;reg_cb&quot;:</p>
<p>NOTE: The event &quot;stream_pre_authentication&quot; should _not_ be handled and just ignored. Don't attach callbacks to it!</p>
<dl> 
<dt>session_ready</dt> 
<dd>This event indicates that the component has connected successfully and can now be used to transmit stanzas.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
