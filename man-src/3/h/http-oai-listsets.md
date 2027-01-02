---
title: "HTTP::OAI::ListSets(3)"
name: "http-oai-listsets"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-listsets/"
description: "HTTP::OAI::ListSets – Provide access to an OAI ListSets response"
---

<p>HTTP::OAI::ListSets – Provide access to an OAI ListSets response</p> <h2>SYNOPSIS</h2>
<pre><code>        my $r = $h-&gt;ListSets();
        while( my $rec = $r-&gt;next ) {
                print $rec-&gt;setSpec, "\n";
        }
        die $r-&gt;message if $r-&gt;is_error;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$ls = new HTTP::OAI::ListSets</dt> 
<dd>This constructor method returns a new OAI::ListSets object.</dd> 
<dt>$set = $ls-&gt;next</dt> 
<dd>Returns either an HTTP::OAI::Set object, or undef, if no more records are available. Use $set-&gt;is_error to test whether there was an error getting the next record. <p>If -resume was set to false in the Harvest Agent, next may return a string (the resumptionToken).</p> </dd> 
<dt>@setl = $ls-&gt;set([$set])</dt> 
<dd>Returns the set list and optionally adds a new set or resumptionToken, $set. Returns an array ref of HTTP::OAI::Sets, with an optional resumptionToken string.</dd> 
<dt>$token = $ls-&gt;resumptionToken([$token])</dt> 
<dd>Returns and optionally sets the HTTP::OAI::ResumptionToken.</dd> 
<dt>$dom = $ls-&gt;toDOM</dt> 
<dd>Returns a XML::DOM object representing the ListSets response.</dd>
</dl>
