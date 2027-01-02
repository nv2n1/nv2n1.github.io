---
title: "AnyEvent::XMPP::Parser(3)"
name: "anyevent-xmpp-parser"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-parser/"
description: "AnyEvent::XMPP::Parser – Parser for XML streams (helper for AnyEvent::XMPP)"
---

<p>AnyEvent::XMPP::Parser – Parser for XML streams (helper for AnyEvent::XMPP)</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Parser;
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This is a XMPP XML parser helper class, which helps me to cope with the XMPP XML.</p>
<p>See also AnyEvent::XMPP::Writer for a discussion of the issues with XML in XMPP.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>This creates a new AnyEvent::XMPP::Parser and calls &quot;init&quot;.</dd> 
<dt><b>set_stanza_cb ($cb)</b></dt> 
<dd>Sets the 'XML stanza' callback. <p>$cb must be a code reference. The first argument to the callback will be this AnyEvent::XMPP::Parser instance and the second will be the stanzas root AnyEvent::XMPP::Node as first argument.</p> <p>If the second argument is undefined the end of the stream has been found.</p> </dd> 
<dt><b>set_error_cb ($cb)</b></dt> 
<dd>This sets the error callback that will be called when the parser encounters an syntax error. The first argument is the exception and the second is the data which caused the error.</dd> 
<dt><b>set_stream_cb ($cb)</b></dt> 
<dd>This method sets the stream tag callback. It is called when the &lt;stream&gt; tag from the server has been encountered. The first argument to the callback is the AnyEvent::XMPP::Node of the opening stream tag.</dd> 
<dt><b>init</b></dt> 
<dd>This methods (re)initializes the parser.</dd> 
<dt><b>cleanup</b></dt> 
<dd>This methods removes all handlers. Use it to avoid circular references.</dd> 
<dt><b>nseq ($namespace, </b><b>$tagname</b><b>, </b><b>$cmptag</b><b>)</b></dt> 
<dd>This method checks whether the $cmptag matches the $tagname in the $namespace. <p>$cmptag needs to come from the XML::Parser::Expat as it has some magic attached that stores the namespace.</p> </dd> 
<dt><b>feed ($data)</b></dt> 
<dd>This method feeds a chunk of unparsed data to the parser.</dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
