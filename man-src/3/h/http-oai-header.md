---
title: "HTTP::OAI::Header(3)"
name: "http-oai-header"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-header/"
description: "HTTP::OAI::Header – Encapsulates an OAI header structure"
---

<p>HTTP::OAI::Header – Encapsulates an OAI header structure</p> <h2>SYNOPSIS</h2>
<pre><code>        use HTTP::OAI::Header;
        my $h = new HTTP::OAI::Header(
                identifier=&gt;'oai:myarchive.org:2233-add',
                datestamp=&gt;'2002-04-12T20:31:00Z',
        );
        $h-&gt;setSpec('all:novels');</code></pre><h2>METHODS</h2>
<dl> 
<dt>$h = new HTTP::OAI::Header</dt> 
<dd>This constructor method returns a new &quot;HTTP::OAI::Header object&quot;.</dd> 
<dt>$h-&gt;identifier([$identifier])</dt> 
<dd>Get and optionally set the record OAI identifier.</dd> 
<dt>$h-&gt;datestamp([$datestamp])</dt> 
<dd>Get and optionally set the record datestamp (OAI 2.0+).</dd> 
<dt>$h-&gt;status([$status])</dt> 
<dd>Get and optionally set the record status (valid values are 'deleted' or undef).</dd> 
<dt>$h-&gt;<b>is_deleted()</b></dt> 
<dd>Returns whether this record's status is deleted.</dd> 
<dt>@sets = $h-&gt;setSpec([$setSpec])</dt> 
<dd>Returns the list of setSpecs and optionally appends a new setSpec $setSpec (OAI 2.0+).</dd> 
<dt>$dom_fragment = $id-&gt;<b>generate()</b></dt> 
<dd>Act as a SAX driver (use &quot;$h-&gt;set_handler()&quot; to specify the filter to pass events to).</dd>
</dl>
