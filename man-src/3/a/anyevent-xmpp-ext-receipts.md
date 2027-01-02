---
title: "AnyEvent::XMPP::Ext::Receipts(3)"
name: "anyevent-xmpp-ext-receipts"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-receipts/"
description: "AnyEvent::XMPP::Ext::Receipts – XEP-0184 message receipts"
---

<p>AnyEvent::XMPP::Ext::Receipts – XEP-0184 message receipts</p> <h2>SYNOPSIS</h2>
<pre><code>    use AnyEvent::XMPP::Ext::Disco;
    use AnyEvent::XMPP::Ext::Receipts;
    my $disco = AnyEvent::XMPP::Ext::Disco-&gt;new();
    $xmpp-&gt;add_extension($disco);
    my $receipts = AnyEvent::XMPP::Ext::Receipts-&gt;new(disco =&gt; $disco);
    $xmpp-&gt;add_extension($receipts);
    $disco-&gt;enable_feature($receipts-&gt;disco_feature);</code></pre><h2>DESCRIPTION</h2>
<p>This module adds support for XEP-0184 message receipts.</p>
<p>Message receipts provide a way to verify that messages were received by the recipient, as long as the recipient's client supports it.</p>
<p>Note that you need to send messages with message receipts to full Jabber IDs (e.g. jabber@example.com/android3948128), not bare Jabber IDs (e.g. jabber@example.com).</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>Creates a new receipts handle. <p>The following keys can be specified:</p> </dd>
</dl> <dl> 
<dt><b>disco</b></dt> 
<dd>An &quot;AnyEvent::XMPP::Ext::Disco&quot; object so that it can be figured out whether the recipient supports message receipts (via service discovery). <p>This is required.</p> </dd> 
<dt><b>debug</b></dt> 
<dd>If you pass a value that evaluates to true, debug messages will be printed to STDOUT.</dd> 
<dt><b>auto_resend</b></dt> 
<dd>Amount of time in seconds after which messages will be re-sent when no receipt was received. Of course messages will only be re-sent if the recipient is known to support message receipts. <p>Defaults to 30 (seconds).</p> <p>Set to 0 to disable automatic re-sending.</p> </dd>
</dl> <p>Here is an example with all keys set:</p>

<pre>    my $receipts = AnyEvent::XMPP::Ext::Receipts-&gt;new(
        disco =&gt; $disco,
        auto_resend =&gt; 30,
        debug =&gt; 1,
    );
</pre> <h2>AUTHOR</h2>
<p>Michael Stapelberg, &quot;&lt;michael at stapelberg.de&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2012 Michael Stapelberg</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
