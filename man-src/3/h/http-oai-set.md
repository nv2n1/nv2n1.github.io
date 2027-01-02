---
title: "HTTP::OAI::Set(3)"
name: "http-oai-set"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-set/"
description: "HTTP::OAI::Set – Encapsulates OAI set XML data"
---

<p>HTTP::OAI::Set – Encapsulates OAI set XML data</p> <h2>METHODS</h2>
<dl> 
<dt>$spec = $s-&gt;setSpec([$spec])</dt> 
 
<dt>$name = $s-&gt;setName([$name])</dt> 
<dd>These methods return respectively, the setSpec and setName of the OAI Set.</dd> 
<dt>@descs = $s-&gt;setDescription([$desc])</dt> 
<dd>Returns and optionally adds the list of set descriptions. Returns a reference to an array of HTTP::OAI::Description objects.</dd>
</dl>
