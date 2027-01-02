---
title: "AnyEvent::XMPP::Ext::Pubsub(3)"
name: "anyevent-xmpp-ext-pubsub"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-pubsub/"
description: "AnyEvent::XMPP::Ext::Pubsub – Implements XEP-0060: Publish-Subscribe"
---

<p>AnyEvent::XMPP::Ext::Pubsub – Implements XEP-0060: Publish-Subscribe</p> <h2>SYNOPSIS</h2>
<pre><code>   my $con = AnyEvent::XMPP::Connection-&gt;new (...);
   $con-&gt;add_extension (my $ps = AnyEvent::XMPP::Ext::Pubsub-&gt;new);
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module implements all tasks of handling the publish subscribe mechanism. (partially implemented)</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>This is the constructor for a pubsub object. It takes no further arguments.</dd> 
<dt><b>delete_node($con, </b><b>$uri</b><b>, </b><b>$cb</b><b>)</b> $con is the connection already established, $uri is the name of the node to be created $cb is the callback</dt> 
<dd>Try to remove a node.</dd> 
<dt><b>create_node ($con, </b><b>$uri</b><b>, </b><b>$cb</b><b>)</b> $con is the connection already established, $uri is the name of the node to be created $cb is the callback</dt> 
<dd>Try to create a node.</dd> 
<dt><b>subscribe_node($con, </b><b>$uri</b><b>, </b><b>$cb</b><b>)</b> $con is the connection already established, $uri is the name of the node to be created $cb is the callback</dt> 
<dd>Try to retrieve items.</dd> 
<dt><b>unsubscribe_node</b>($con, $uri, $bc)&gt; $con is the connection already established, $uri is the name of the node to be created $cb is the callback</dt> 
<dd>Try to unsubscribe from a node.</dd> 
<dt><b>publish_item($con, </b><b>$uri</b><b>, </b><b>$create_cb</b><b>, </b><b>$cb</b><b>)</b> $con is the connection already established, $uri is the name of the node to be created $create_cb is the callback $cb is the callback</dt> 
<dd>Try to publish an item.</dd> 
<dt><b>retrive_items($con, </b><b>$uri</b><b>, </b><b>$cb</b><b>)</b> $con is the connection already established, $uri is the name of the node to be created $cb is the callback</dt> 
<dd>Try to retrieve items.</dd> 
<dt><b>retrive_item($con, </b><b>$uri</b><b>, </b><b>$id</b><b>, </b><b>$cb</b><b>)</b> $con is the connection already established, $uri is the name of the node to be created $id is the id of the entry to be retrieved $cb is the cb</dt> 
<dd>Try to retrieve item.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>CONTRIBUTORS</h2>
<p>Chris Miceli - additional work on the pubsub extension</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
