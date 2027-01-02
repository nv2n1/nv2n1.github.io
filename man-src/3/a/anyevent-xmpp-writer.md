---
title: "AnyEvent::XMPP::Writer(3)"
name: "anyevent-xmpp-writer"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xmpp-writer/"
description: "AnyEvent::XMPP::Writer – \"XML\" writer for XMPP"
---

<p>AnyEvent::XMPP::Writer – &quot;XML&quot; writer for XMPP</p> <h2>SYNOPSIS</h2>
<pre><code>   use AnyEvent::XMPP::Writer;
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This module contains some helper functions for writing XMPP &quot;XML&quot;, which is not real XML at all ;-( I use XML::Writer and tune it until it creates &quot;XML&quot; that is accepted by most servers propably (all of the XMPP servers I tested should work (jabberd14, jabberd2, ejabberd, googletalk).</p>
<p>I hope the semantics of XML::Writer don't change much in the future, but if they do and you run into problems, please report them!</p>
<p>The whole &quot;XML&quot; concept of XMPP is fundamentally broken anyway. It's supposed to be an subset of XML. But a subset of XML productions is not XML. Strictly speaking you need a special XMPP &quot;XML&quot; parser and writer to be 100% conformant.</p>
<p>On top of that XMPP <b>requires</b> you to parse these partial &quot;XML&quot; documents. But a partial XML document is not well-formed, heck, it's not even a XML document! And a parser should bail out with an error. But XMPP doesn't care, it just relies on implementation dependend behaviour of chunked parsing modes for SAX parsing. This functionality isn't even specified by the XML recommendation in any way. The recommendation even says that it's undefined what happens if you process not-well-formed XML documents.</p>
<p>But I try to be as XMPP &quot;XML&quot; conformant as possible (it should be around 99-100%). But it's hard to say what XML is conformant, as the specifications of XMPP &quot;XML&quot; and XML are contradicting. For example XMPP also says you only have to generated and accept UTF-8 encodings of XML, but the XML recommendation says that each parser has to accept UTF-8 <b>and</b> UTF-16. So, what do you do? Do you use a XML conformant parser or do you write your own?</p>
<p>I'm using XML::Parser::Expat because expat knows how to parse broken (aka 'partial') &quot;XML&quot; documents, as XMPP requires. Another argument is that if you capture a XMPP conversation to the end, and even if a '&lt;/stream:stream&gt;' tag was captured, you wont have a valid XML document. The problem is that you have to resent a &lt;stream&gt; tag after TLS and SASL authentication each! Awww... I'm repeating myself.</p>
<p>But well... AnyEvent::XMPP does it's best with expat to cope with the fundamental brokeness of &quot;XML&quot; in XMPP.</p>
<p>Back to the issue with &quot;XML&quot; generation: I've discoverd that many XMPP servers (eg. jabberd14 and ejabberd) have problems with XML namespaces. Thats the reason why I'm assigning the namespace prefixes manually: The servers just don't accept validly namespaced XML. The draft 3921bis does even state that a client SHOULD generate a 'stream' prefix for the &lt;stream&gt; tag.</p>
<p>I advice you to explicitly set the namespaces too if you generate &quot;XML&quot; for XMPP yourself, at least until all or most of the XMPP servers have been fixed. Which might take some years :-) And maybe will happen never.</p>
<p>And another note: As XMPP requires all predefined entity characters to be escaped in character data you need a &quot;XML&quot; writer that will escape everything:</p>

<pre>   RFC 3920 - 11.1.  Restrictions:
     character data or attribute values containing unescaped characters
     that map to the predefined entities (Section 4.6 therein);
     such characters MUST be escaped
</pre>
<p>This means: You have to escape '&gt;' in the character data. I don't know whether XML::Writer does that. And I honestly don't care much about this. XMPP is broken by design and I have barely time to writer my own XML parsers and writers to suit their sick taste of &quot;XML&quot;. (Do I repeat myself?)</p>
<p>I would be happy if they finally say (in RFC3920): &quot;XMPP is NOT XML. It's just XML-like, and some XML utilities allow you to process this kind of XML.&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt><b>new (%args)</b></dt> 
<dd>This methods takes following arguments:</dd>
</dl> <dl> 
<dt>write_cb</dt> 
<dd>The callback that is called when a XML stanza was completely written and is ready for transfer. The first argument of the callback will be the character data to send to the socket.</dd>
</dl> <p>And calls &quot;init&quot;.</p> <dl> 
<dt><b>init</b></dt> 
<dd>(Re)initializes the writer.</dd> 
<dt><b>flush ()</b></dt> 
<dd>This method flushes the internal write buffer and will invoke the &quot;write_cb&quot; callback. (see also &quot;new ()&quot; above)</dd> 
<dt><b>send_init_stream ($language, </b><b>$domain</b><b>, </b><b>$namespace</b><b>)</b></dt> 
<dd>This method will generate a XMPP stream header. $domain has to be the domain of the server (or endpoint) we want to connect to. <p>$namespace is the namespace URI or the tag (from AnyEvent::XMPP::Namespaces) for the stream namespace. (This is used by AnyEvent::XMPP::Component to connect as component to a server). $namespace can also be undefined, in this case the &quot;client&quot; namespace will be used.</p> </dd> 
<dt><b>send_whitespace_ping</b></dt> 
<dd>This method sends a single space to the server.</dd> 
<dt><b>send_handshake ($streamid, </b><b>$secret</b><b>)</b></dt> 
<dd>This method sends a component handshake. Please note that $secret must be XML escaped!</dd> 
<dt><b>send_end_of_stream</b></dt> 
<dd>Sends end of the stream.</dd> 
<dt><b>send_sasl_auth ($mechanisms, </b><b>$user</b><b>, </b><b>$hostname</b><b>, </b><b>$pass</b><b>)</b></dt> 
<dd>This methods sends the start of a SASL authentication. $mechanisms is an array reference, containing the mechanism names that are to be tried.</dd> 
<dt><b>send_sasl_response ($challenge)</b></dt> 
<dd>This method generated the SASL authentication response to a $challenge. You must not call this method without calling &quot;send_sasl_auth ()&quot; before.</dd> 
<dt><b>send_starttls</b></dt> 
<dd>Sends the starttls command to the server.</dd> 
<dt><b>send_iq ($id, </b><b>$type</b><b>, </b><b>$create_cb</b><b>, </b><b>%attrs</b><b>)</b></dt> 
<dd>This method sends an IQ stanza of type $type (to be compliant only use: 'get', 'set', 'result' and 'error'). <p>If $create_cb is a code reference it will be called with an XML::Writer instance as first argument, which must be used to fill the IQ stanza. The XML::Writer is in UNSAFE mode, so you can safely use raw() to write out XML.</p> <p>$create_cb is a hash reference the hash will be used as key=&gt;value arguments for the &quot;simxml&quot; function defined in AnyEvent::XMPP::Util. &quot;simxml&quot; will then be used to generate the contents of the IQ stanza. (This is very convenient when you want to write the contents of stanzas in the code and don't want to build a DOM tree yourself...).</p> <p>If $create_cb is an array reference it's elements will be interpreted as single $create_cb argument (which can either be a hash reference or code reference themself) and executed sequentially.</p> <p>If $create_cb is undefined an empty tag will be generated.</p> <p>Example:</p>  <pre>   $writer-&gt;send_iq ('newid', 'get', {
      defns =&gt; 'version',
      node  =&gt; { name =&gt; 'query', ns =&gt; 'version' }
   }, to =&gt; 'jabber.org')
    </pre> <p>%attrs should have further attributes for the IQ stanza tag. For example 'to' or 'from'. If the %attrs contain a 'lang' attribute it will be put into the 'xml' namespace. If the 'to' attribute contains an undef it will be omitted.</p> <p>$id is the id to give this IQ stanza and is mandatory in this API.</p> <p>Please note that all attribute values and character data will be filtered by &quot;filter_xml_chars&quot; (see also AnyEvent::XMPP::Util).</p> </dd> 
<dt><b>send_presence ($id, </b><b>$type</b><b>, </b><b>$create_cb</b><b>, </b><b>%attrs</b><b>)</b></dt> 
<dd>Sends a presence stanza. <p>$create_cb has the same meaning as for &quot;send_iq&quot;. %attrs will let you pass further optional arguments like 'to'.</p> <p>$type is the type of the presence, which may be one of:</p>  <pre>   unavailable, subscribe, subscribed, unsubscribe, unsubscribed, probe, error
    </pre> <p>Or undef, in case you want to send a 'normal' presence. Or something completely different if you don't like the RFC 3921 :-)</p> <p>%attrs contains further attributes for the presence tag or may contain one of the following exceptional keys:</p> <p>If %attrs contains a 'show' key: a child xml tag with that name will be generated with the value as the content, which should be one of 'away', 'chat', 'dnd' and 'xa'. If it contains an undefined value no such tag will be generated, which usually means that the 'available' presence is meant.</p> <p>If %attrs contains a 'status' key: a child xml tag with that name will be generated with the value as content. If the value of the 'status' key is an hash reference the keys will be interpreted as language identifiers for the xml:lang attribute of each status element. If one of these keys is the empty string '' no xml:lang attribute will be generated for it. The values will be the character content of the status tags.</p> <p>If %attrs contains a 'priority' key: a child xml tag with that name will be generated with the value as content, which must be a number between -128 and +127.</p> <p>Note: If $create_cb is undefined and one of the above attributes (show, status or priority) were given, the generates presence tag won't be empty.</p> <p>Please note that all attribute values and character data will be filtered by &quot;filter_xml_chars&quot; (see also AnyEvent::XMPP::Util).</p> </dd> 
<dt><b>send_message ($id, </b><b>$to</b><b>, </b><b>$type</b><b>, </b><b>$create_cb</b><b>, </b><b>%attrs</b><b>)</b></dt> 
<dd>Sends a message stanza. <p>$to is the destination JID of the message. $type is the type of the message, and if $type is undefined it will default to 'chat'. $type must be one of the following: 'chat', 'error', 'groupchat', 'headline' or 'normal'.</p> <p>$create_cb has the same meaning as in &quot;send_iq&quot;.</p> <p>%attrs contains further attributes for the message tag or may contain one of the following exceptional keys:</p> <p>If %attrs contains a 'body' key: a child xml tag with that name will be generated with the value as content. If the value of the 'body' key is an hash reference the keys will be interpreted as language identifiers for the xml:lang attribute of each body element. If one of these keys is the empty string '' no xml:lang attribute will be generated for it. The values will be the character content of the body tags.</p> <p>If %attrs contains a 'subject' key: a child xml tag with that name will be generated with the value as content. If the value of the 'subject' key is an hash reference the keys will be interpreted as language identifiers for the xml:lang attribute of each subject element. If one of these keys is the empty string '' no xml:lang attribute will be generated for it. The values will be the character content of the subject tags.</p> <p>If %attrs contains a 'thread' key: a child xml tag with that name will be generated and the value will be the character content.</p> <p>Please note that all attribute values and character data will be filtered by &quot;filter_xml_chars&quot; (see also AnyEvent::XMPP::Util).</p> </dd> 
<dt><b>write_error_tag ($error_stanza_node, </b><b>$error_type</b><b>, </b><b>$error</b><b>)</b></dt> 
<dd>$error_type is one of 'cancel', 'continue', 'modify', 'auth' and 'wait'. $error is the name of the error tag child element. If $error is one of the following:  <pre>   'bad-request', 'conflict', 'feature-not-implemented', 'forbidden', 'gone',
   'internal-server-error', 'item-not-found', 'jid-malformed', 'not-acceptable',
   'not-allowed', 'not-authorized', 'payment-required', 'recipient-unavailable',
   'redirect', 'registration-required', 'remote-server-not-found',
   'remote-server-timeout', 'resource-constraint', 'service-unavailable',
   'subscription-required', 'undefined-condition', 'unexpected-request'
    </pre> <p>then a default can be select for $error_type, and the argument can be undefined.</p> <p>Note: This method is currently a bit limited in the generation of the xml for the errors, if you need more please contact me.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Robin Redeker, &quot;&lt;elmex at ta-sa.org&gt;&quot;, JID: &quot;&lt;elmex at jabber.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2007, 2008 Robin Redeker, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
