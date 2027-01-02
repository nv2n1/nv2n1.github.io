---
title: "Parse::Man(3)"
name: "parse-man"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-man/"
description: "\"Parse::Man\" – parse nroff-formatted manpages"
---

<p>&quot;Parse::Man&quot; – parse nroff-formatted manpages</p> <h2>DESCRIPTION</h2>
<p>This abstract subclass of Parser::MGC recognises <i>nroff</i> grammar from a file or string value. It invokes methods when various <i>nroff</i> directives are encountered. It is intended that this class be used as a base class, with methods provided to handle the various directives and formatting options. Typically a subclass will store intermediate results in a data structure, building it as directed by these method invocations.</p> <h2>TEXT CHUNK FORMATTING METHOD</h2>
<p>The following method is used to handle formatted text. Each call is passed a plain string value from the input content.</p> <h3>chunk</h3>
<pre>   $parser-&gt;chunk( $text, %opts )
</pre>
<p>The %opts hash contains the following options:</p>
<dl> 
<dt>font =&gt; STRING</dt> 
<dd>The name of the current font (&quot;R&quot;, &quot;B&quot;, etc..)</dd> 
<dt>size =&gt; INT</dt> 
<dd>The current text size, relative to a paragraph base of 0.</dd>
</dl>
<p>Other font requests that are found in &quot;\fX&quot; or &quot;\f(AB&quot; requests are handled by similarly-named methods.</p> <h2>PARAGRAPH HANDLING METHODS</h2>
<p>The following methods are used to form paragraphs out of formatted text chunks. Their return values are ignored.</p> <h3>para_TH</h3>
<pre>   $parser-&gt;para_TH( $name, $section )
</pre>
<p>Handles the &quot;.TH&quot; paragraph which gives the page title and section number.</p> <h3>para_SH</h3>
<pre>   $parser-&gt;para_SH( $title )
</pre>
<p>Handles the &quot;.SH&quot; paragraph, which gives a section header.</p> <h3>para_SS</h3>
<pre>   $parser-&gt;para_SS( $title )
</pre>
<p>Handles the &quot;.SS&quot; paragraph, which gives a sub-section header.</p> <h3>para_TP</h3>
<pre>   $parser-&gt;para_TP( $opts )
</pre>
<p>Handles a &quot;.TP&quot; paragraph, which gives a term definition.</p> <h3>para_IP</h3>
<pre>   $parser-&gt;para_IP( $opts )
</pre>
<p>Handles a &quot;.IP&quot; paragraph, which is indented like the definition part of a &quot;.TP&quot; paragraph.</p> <h3>para_P</h3>
<pre>   $parser-&gt;para_P( $opts )
</pre>
<p>Handles the &quot;.P&quot;, &quot;.PP&quot; or &quot;.LP&quot; paragraphs, which are all synonyms for a plain paragraph content.</p> <h3>para_EX</h3>
<pre>   $parser-&gt;para_EX( $opts )
</pre>
<p>Handles the &quot;.EX&quot; paragraph, which is example text; intended to be rendered in a fixed-width font without filling.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
