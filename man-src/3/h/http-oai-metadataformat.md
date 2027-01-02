---
title: "HTTP::OAI::MetadataFormat(3)"
name: "http-oai-metadataformat"
section: "3"
letter: "h"
url: "/docs/linux/man/3-http-oai-metadataformat/"
description: "HTTP::OAI::MetadataFormat – Encapsulates OAI metadataFormat XML data"
---

<p>HTTP::OAI::MetadataFormat – Encapsulates OAI metadataFormat XML data</p> <h2>METHODS</h2>
<dl> 
<dt>$mdf = new HTTP::OAI::MetadataFormat</dt> 
<dd>This constructor method returns a new HTTP::OAI::MetadataFormat object.</dd> 
<dt>$mdp = $mdf-&gt;metadataPrefix([$mdp])</dt> 
 
<dt>$schema = $mdf-&gt;schema([$schema])</dt> 
 
<dt>$ns = $mdf-&gt;metadataNamespace([$ns])</dt> 
<dd>These methods respectively return and optionally set the metadataPrefix, schema and, metadataNamespace, for the metadataFormat record. <p>metadataNamespace is optional in OAI 1.x and therefore may be undef when harvesting pre OAI 2 repositories.</p> </dd>
</dl>
