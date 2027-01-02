---
title: "HTTP::OAI::ListIdentifiers(3)"
name: "http-oai-listidentifiers"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-listidentifiers/"
description: "HTTP::OAI::ListIdentifiers – Provide access to an OAI ListIdentifiers response"
---

<p>HTTP::OAI::ListIdentifiers – Provide access to an OAI ListIdentifiers response</p> <h2>SYNOPSIS</h2>
<pre><code>        my $r = $h-&gt;ListIdentifiers;
        while(my $rec = $r-&gt;next) {
                print "identifier =&gt; ", $rec-&gt;identifier, "\n",
                print "datestamp =&gt; ", $rec-&gt;datestamp, "\n" if $rec-&gt;datestamp;
                print "status =&gt; ", ($rec-&gt;status || 'undef'), "\n";
        }
        die $r-&gt;message if $r-&gt;is_error;</code></pre><h2>METHODS</h2>
<dl> 
<dt>$li = new OAI::ListIdentifiers</dt> 
<dd>This constructor method returns a new OAI::ListIdentifiers object.</dd> 
<dt>$rec = $li-&gt;next</dt> 
<dd>Returns either an HTTP::OAI::Header object, or undef, if there are no more records. Use $rec-&gt;is_error to test whether there was an error getting the next record (otherwise things will break). <p>If -resume was set to false in the Harvest Agent, next may return a string (the resumptionToken).</p> </dd> 
<dt>@il = $li-&gt;identifier([$idobj])</dt> 
<dd>Returns the identifier list and optionally adds an identifier or resumptionToken, $idobj. Returns an array ref of HTTP::OAI::Headers.</dd> 
<dt>$dom = $li-&gt;toDOM</dt> 
<dd>Returns a XML::DOM object representing the ListIdentifiers response.</dd> 
<dt>$token = $li-&gt;resumptionToken([$token])</dt> 
<dd>Returns and optionally sets the HTTP::OAI::ResumptionToken.</dd>
</dl>
