---
title: "hxwls(1)"
name: "hxwls"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxwls/"
description: "hxwls – list links in an HTML file"
---

<p>hxwls – list links in an HTML file</p> <h2>SYNOPSIS</h2>
<pre><code>hxwls [ -l ] [ -t ] [ -r ] [ -h ] [ -a ] [ -b base ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxwls</b> command reads an HTML file (standard input by default) and prints out all links it finds. The output is written to stdout.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>Produce a long listing. Instead of just the URI, <b>hxwls</b> prints three columns: the element name, the value of the REL attribute, and the target URI.</dd> 
<dt><b>-t</b></dt> 
<dd>Produce a tuple listing. <b>hxwls</b> prints four columns: the URI of the document itself, the element name, the value of the REL attribute, and the target URI.</dd> 
<dt><b>-r</b></dt> 
<dd>Print relative URLs as they are, without converting them to absolute URLs.</dd> 
<dt><b>-b</b><i> base</i></dt> 
<dd>Use <i>base</i> as the initial base URL. If there is a &lt;base&gt; element in the document, it will override the -b option.</dd> 
<dt><b>-h</b></dt> 
<dd>Output as HTML. The output will be listed in the form of &lt;a&gt; elements.</dd> 
<dt><b>-a</b></dt> 
<dd>Convert any IRIs (Internationalized Resource Identifiers) to ASCII-only URIs. This causes any non-ASCII characters in the path of a URI to be encoded as %-escaped octets and non-ASCII characters in the domain name as punycode. (Punycode encoding is only available if <b>hxwls</b> is compiled with libidn support.)</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>The name or the URL of an HTML file. If absent, standard input is read instead.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of the HTML file. <b>hxwls</b> will try to correct the error and produce output anyway.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>xml2asc</b>(1)</p>
