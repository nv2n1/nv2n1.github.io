---
title: "hxname2id(1)"
name: "hxname2id"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxname2id/"
description: "hxname2id – move some NAME and ID attributes from an A to its parent"
---

<p>hxname2id – move some NAME and ID attributes from an A to its parent</p> <h2>SYNOPSIS</h2>
<pre><code>hxname2id [ -x ] [ file ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxname2id</b> command reads an HTML file and looks for elements with an A element as first child, with no intervening text other than whitespace. If that A element has an ID or NAME attribute, it is moved to the parent element and removed from the A.</p>
<p>Because Netscape 4 doesn't understand ID attributes, it was common practice to write &lt;H2&gt;&lt;A NAME=&quot;sect7&quot;&gt;...&lt;/A&gt;&lt;/H2&gt; instead of &lt;H2 ID=&quot;sect7&quot;&gt;. This program can be used to convert such old HTML files to the new convention.</p>
<p>Other programs in this suite, such as <b>hxmultitoc</b>(1), require IDs on headings instead of A elements with NAME attributes. So it is useful to run <b>hxname2id</b> prior to running <b>hxmultitoc</b> and similar program. <b>hxname2id</b> can be used in a pipe.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Use XML conventions: empty elements are written with a slash at the end: &lt;IMG /&gt;</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of an HTML file. If absent, standard input is read instead.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of the HTML file. <b>hxname2id</b> will try to correct the error and produce output anyway.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxmultitoc</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>hxtoc</b>(1), <b>xml2asc</b>(1)</p> <h2>BUGS</h2>
<p>The error recovery for incorrect HTML is primitive.</p>
