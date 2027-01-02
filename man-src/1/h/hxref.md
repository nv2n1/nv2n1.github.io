---
title: "hxref(1)"
name: "hxref"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxref/"
description: "hxref – generate cross-references inside and between HTML files"
---

<p>hxref – generate cross-references inside and between HTML files</p> <h2>SYNOPSIS</h2>
<pre><code>hxref [ -x ] [ -l ] [ -b base ] [ -i index ] [ -- ] [ input [ output ] ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>hxref</b> command links inline elements to DFN elements with the same content. It adds ID attributes where necessary. If the content of a DFN or other element isn't suitable, the TITLE attribute may be used to provide the term to use for comparisons.</p>
<p>Here is an example:</p>

<pre>&lt;p&gt;A &lt;dfn&gt;b-box&lt;/dfn&gt; is defined to be...
&lt;p&gt;For every b there is a &lt;em&gt;b-box&lt;/em&gt;...
</pre>
<p>The output of <b>hxref</b> will be similar to this:</p>

<pre>&lt;p&gt;A &lt;dfn id=&quot;b-box&quot;&gt;b-box&lt;/dfn&gt; is defined to be...
&lt;p&gt;For every b there is a &lt;a href=&quot;#b-box&quot;&gt;&lt;em&gt;b-box&lt;/em&gt;&lt;/a&gt;...
</pre>
 <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-x</b></dt> 
<dd>Use XML conventions: empty elements are written with a slash at the end: &lt;IMG /&gt;</dd> 
<dt><b>-b</b><i> base</i></dt> 
<dd>Sets the prefix for the generated URLs. By default <i>base</i> is empty, which generates URLs like &quot;#b-box&quot; above. If <i>base</i> is set to, e.g., &quot;http://xyz/&quot;, the URLs will look like &quot;http://xyz/#b-box&quot;.</dd> 
<dt><b>-i</b><i> index</i></dt> 
<dd>Directs <b>hxref</b> to read terms from a database file before looking for them in the document and afterwards store the terms that were found in the same file. DFN element in the document override terms found in <i>index</i>. This allows <b>hxref</b> to be run multiple times on different files, to make the files refer to each other. It may be necessary to run the commands twice, to resolve all cross-references.</dd> 
<dt><b>-l</b></dt> 
<dd>Try to use language-specific information to match instances to their definitions. Currently, only English is supported and the only rules applied are to search without a final &quot;s&quot; (&quot;trees&quot; matches &quot;tree&quot;), without a final &quot;es&quot; (&quot;bosses&quot; matches &quot;boss&quot;) and with a &quot;y&quot; replacing a final &quot;ies&quot; (&quot;bounties&quot; matches &quot;bounty&quot;). <b>hxref</b> determines the language from &quot;lang&quot; and &quot;xml:lang&quot; attributes in the document.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operands are supported:</p>
<dl> 
<dt><i>input</i></dt> 
<dd>The name of an HTML file. If absent, standard input is read instead. The special name &quot;-&quot; also indicates standard input. The <i>input</i> may be an URL.</dd> 
<dt><i>output</i></dt> 
<dd>The file to write to. If absent, standard output is used. This may <i>not</i> be a URL.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The following exit values are returned:</p>
<dl> 
<dt><b>0</b></dt> 
<dd>Successful completion.</dd> 
<dt><b>&gt; 0</b></dt> 
<dd>An error occurred in the parsing of the HTML file. <b>hxref</b> will try to correct the error and produce output anyway.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>hxindex</b>(1), <b>hxnormalize</b>(1), <b>hxnum</b>(1), <b>hxtoc</b>(1), <b>xml2asc</b>(1)</p> <h2>BUGS</h2>
<p>The error recovery for incorrect HTML is primitive.</p>
<p>The program generates ID attributes, but doesn't generate &lt;a name=...&gt; tags, so the links only work in browsers that recognize ID attributes.</p>
<p>The rules for matching English plurals are primitive. No dictionary is used. E.g., &quot;bees&quot; will be considered a plural of &quot;be&quot;.</p>
<p>There is currently no way to set the default language for a document for when the root element has no &quot;lang&quot; or &quot;xml:lang&quot; attribute.</p>
<p><b>hxref</b> tries first to generate &quot;readable&quot; ID attributes, by forming the ID out of the letters and digits found in the content of the element and falls back to generating arbitrary IDs if it doesn't find enough. However, the algorithm in this version is primitive and only gives reasonable results for ASCII letters and digits.</p>
