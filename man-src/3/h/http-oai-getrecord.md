---
title: "HTTP::OAI::GetRecord(3)"
name: "http-oai-getrecord"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-getrecord/"
description: "HTTP::OAI::GetRecord – An OAI GetRecord response"
---

<p>HTTP::OAI::GetRecord – An OAI GetRecord response</p> <h2>DESCRIPTION</h2>
<p>HTTP::OAI::GetRecord is derived from HTTP::OAI::Response and provides access to the data contained in an OAI GetRecord response in addition to the header information provided by OAI::Response.</p> <h2>SYNOPSIS</h2>
<pre><code>        use HTTP::OAI::GetRecord();
        $res = new HTTP::OAI::GetRecord();
        $res-&gt;record($rec);</code></pre><h2>METHODS</h2>
<dl> 
<dt>$gr = new HTTP::OAI::GetRecord</dt> 
<dd>This constructor method returns a new HTTP::OAI::GetRecord object.</dd> 
<dt>$rec = $gr-&gt;next</dt> 
<dd>Returns the next record stored in the response, or undef if no more record are available. The record is returned as an OAI::Record.</dd> 
<dt>@recs = $gr-&gt;record([$rec])</dt> 
<dd>Returns the record list, and optionally adds a record to the end of the queue. GetRecord will only store one record at a time, so this method will replace any existing record if called with argument(s).</dd> 
<dt>$dom = $gr-&gt;<b>toDOM()</b></dt> 
<dd>Returns an XML::DOM object representing the GetRecord response.</dd>
</dl>
