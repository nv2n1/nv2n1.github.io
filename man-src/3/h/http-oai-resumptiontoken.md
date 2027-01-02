---
title: "HTTP::OAI::ResumptionToken(3)"
name: "http-oai-resumptiontoken"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-resumptiontoken/"
description: "HTTP::OAI::ResumptionToken – Encapsulates an OAI resumption token"
---

<p>HTTP::OAI::ResumptionToken – Encapsulates an OAI resumption token</p> <h2>METHODS</h2>
<dl> 
<dt>$rt = new HTTP::OAI::ResumptionToken</dt> 
<dd>This constructor method returns a new HTTP::OAI::ResumptionToken object.</dd> 
<dt>$token = $rt-&gt;resumptionToken([$token])</dt> 
<dd>Returns and optionally sets the resumption token string.</dd> 
<dt>$ed = $rt-&gt;expirationDate([$rt])</dt> 
<dd>Returns and optionally sets the expiration date of the resumption token.</dd> 
<dt>$cls = $rt-&gt;completeListSize([$cls])</dt> 
<dd>Returns and optionally sets the cardinality of the result set.</dd> 
<dt>$cur = $rt-&gt;cursor([$cur])</dt> 
<dd>Returns and optionally sets the index of the first record (of the current page) in the result set.</dd>
</dl> <h2>NOTE - Completing incomplete list</h2>
<p>The final page of a record list which has been split using resumption tokens must contain an empty resumption token.</p>
