---
title: "AnyEvent::XMPP::Ext::Disco(3)"
name: "anyevent-xmpp-ext-disco"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-ext-disco/"
description: "AnyEvent::XMPP::Ext::Disco – Service discovery manager class for XEP-0030"
---

<p>AnyEvent::XMPP::Ext::Disco – Service discovery manager class for XEP-0030</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Ext::Disco;
   my $con = AnyEvent::XMPP::IM::Connection-&gt;new (...);
   $con-&gt;add_extension (my $disco = AnyEvent::XMPP::Ext::Disco-&gt;new);
   $disco-&gt;request_items ($con, 'romeo@montague.net', undef,
      sub {
         my ($disco, $items, $error) = @_;
         if ($error) { print "ERROR:" . $error-&gt;string . "\n" }
         else {
            ... do something with the $items ...
         }
      }
   );</code></pre><h2>DESCRIPTION</h2>
<p>This module represents a service discovery manager class. You make instances of this class and get a handle to send discovery requests like described in XEP-0030.</p>
<p>It also allows you to setup a disco-info/items tree that others can walk and also lets you publish disco information.</p>
<p>This class is derived from AnyEvent::XMPP::Ext and can be added as extension to objects that implement the AnyEvent::XMPP::Extendable interface or derive from it.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>Creates a new disco handle.</dd> 
<dt><b>set_identity ($category, </b><b>$type</b><b>, </b><b>$name</b><b>)</b></dt> 
<dd>This sets the identity of the top info node. <p>$name is optional and can be undef. Please note that $name will overwrite all previous set names! If $name is undefined then no previous set name is overwritten.</p> <p>For a list of valid identites look at:</p>  <pre>   http://www.xmpp.org/registrar/disco-categories.html
    </pre> <p>Valid identity $types for &quot;$category = &quot;client&quot;&quot; may be:</p>  <pre>   bot
   console
   handheld
   pc
   phone
   web
    </pre> </dd> 
<dt><b>unset_identity ($category, </b><b>$type</b><b>)</b></dt> 
<dd>This function removes the identity $category and $type.</dd> 
<dt><b>enable_feature ($uri)</b></dt> 
<dd>This method enables the feature $uri, where $uri should be one of the values from the <b>Name</b> column on:  <pre>   http://www.xmpp.org/registrar/disco-features.html
    </pre> <p>These features are enabled by default:</p>  <pre>   http://jabber.org/protocol/disco#info
   http://jabber.org/protocol/disco#items
    </pre> <p>You can pass also a list of features you want to enable to &quot;enable_feature&quot;!</p> </dd> 
<dt><b>disable_feature ($uri)</b></dt> 
<dd>This method enables the feature $uri, where $uri should be one of the values from the <b>Name</b> column on:  <pre>   http://www.xmpp.org/registrar/disco-features.html
    </pre> <p>You can pass also a list of features you want to disable to &quot;disable_feature&quot;!</p> </dd> 
<dt><b>request_items ($con, </b><b>$dest</b><b>, </b><b>$node</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method does send a items request to the JID entity $from. $node is the optional node to send the request to, which can be undef. <p>$con must be an instance of AnyEvent::XMPP::Connection or a subclass of it. The callback $cb will be called when the request returns with 3 arguments: the disco handle, an AnyEvent::XMPP::Ext::Disco::Items object (or undef) and an AnyEvent::XMPP::Error::IQ object when an error occured and no items were received.</p> <p>The timeout of the request is the IQ timeout of the connection $con.</p>  <pre>   $disco-&gt;request_items ($con, 'a@b.com', undef, sub {
      my ($disco, $items, $error) = @_;
      die $error-&gt;string if $error;
      # do something with the items here ;_)
   });
    </pre> </dd> 
<dt><b>request_info ($con, </b><b>$dest</b><b>, </b><b>$node</b><b>, </b><b>$cb</b><b>)</b></dt> 
<dd>This method does send a info request to the JID entity $from. $node is the optional node to send the request to, which can be undef. <p>$con must be an instance of AnyEvent::XMPP::Connection or a subclass of it. The callback $cb will be called when the request returns with 3 arguments: the disco handle, an AnyEvent::XMPP::Ext::Disco::Info object (or undef) and an AnyEvent::XMPP::Error::IQ object when an error occured and no items were received.</p> <p>The timeout of the request is the IQ timeout of the connection $con.</p>  <pre>   $disco-&gt;request_info ($con, 'a@b.com', undef, sub {
      my ($disco, $info, $error) = @_;
      die $error-&gt;string if $error;
      # do something with info here ;_)
   });
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
