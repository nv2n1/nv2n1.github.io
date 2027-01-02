---
title: "oai_pmh(1)"
name: "oai_pmh"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oai_pmh/"
description: "oai_pmh.pl – pipe OAI-PMH to the command-line"
---

<p>oai_pmh.pl – pipe OAI-PMH to the command-line</p> <h2>SYNOPSIS</h2>
<pre><code>        oai_pmh.pl &lt;options&gt; [baseURL]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>--help</dt> 
 
<dt>--man</dt> 
 
<dt>--verbose</dt> 
<dd>Be more verbose (repeatable).</dd> 
<dt>--force</dt> 
<dd>Force a non-conformant OAI request.</dd> 
<dt>--from &lt;ISO datetime&gt;</dt> 
 
<dt>--identifier &lt;identifier&gt;</dt> 
<dd>OAI identifier to GetRecord or ListMetadataFormats.</dd> 
<dt>--metadataPrefix &lt;mdp&gt;</dt> 
<dd>Specify format of metadata to retrieve.</dd> 
<dt>-X/--request &lt;command&gt;</dt> 
<dd>Verb to request, defaults to ListRecords.</dd> 
<dt>--set &lt;oai set&gt;</dt> 
<dd>Request only those records in a set.</dd> 
<dt>--until &lt;ISO datetime&gt;</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Retrieve data from OAI-PMH endpoints. The output format is:</p>

<pre>        &lt;headers&gt;
        &lt;content&gt;
        &lt;FORMFEED&gt;
</pre>
<p>Where &lt;headers&gt; are in HTTP header format. Content will be the raw XML as exposed by the repository. Each record is separated by a FORMFEED character.</p>
<p>For example:</p>

<pre>        oai_pmh.pl -X GetRecord --metadataPrefix oai_dc \
                --identifier oai:eprints.soton.ac.uk:20 http://eprints.soton.ac.uk/cgi/oai2
</pre>
