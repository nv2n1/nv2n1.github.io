---
title: "mdfind(1)"
name: "mdfind"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdfind/"
description: "mdfind – search files matching a query in GWMetadata's database"
---

<p>mdfind – search files matching a query in GWMetadata's database</p> <h2>SYNOPSIS</h2>
<pre><code>mdfind [options] query</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>mdfind</b> command.</p>
<p><b>mdfind</b> is a tool to search for files matching a given query. It is part of GWMetadata, a desktop search and indexing system for GNUstep.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-onlyin</b><i> 'directory'</i></dt> 
<dd>limits the search to “directory”</dd> 
<dt><b>-s</b></dt> 
<dd>reports also the score for each found path</dd> 
<dt><b>-c</b></dt> 
<dd>reports only the count of each found path</dd> 
<dt><b>-a</b><i> [attribute]</i></dt> 
<dd>if “attribute” is supplied, prints the attribute description, otherwise prints the attributes list</dd> 
<dt><b>-h</b></dt> 
<dd>prints a help message and exits</dd>
</dl>
<p>The <i>query</i> has the format: <b>attribute operator value</b>, where “attribute” is one of the attributes used by the <b>mdextractor</b>(1) tool when indexing (type <b>mdfind -a</b> for the attributes list), and “operator” is one of the following:</p> <dl> 
<dt>==</dt> 
<dd>equal</dd> 
<dt>!=</dt> 
<dd>not equal</dd> 
<dt>&lt;</dt> 
<dd>less than (only for numeric values and dates)</dd> 
<dt>&lt;=</dt> 
<dd>less than or equal (only for numeric values and dates)</dd> 
<dt>&gt;</dt> 
<dd>greater than (only for numeric values and dates)</dd> 
<dt>&gt;=</dt> 
<dd>greather than or equal (only for numeric values and dates)</dd>
</dl> <p>Value comparison modifiers for string values: <br/>
</p>
<p>Appending the ‘c’ character to the search value (&quot;value&quot;c) makes the query case insensitive.
<br/>
The ‘*’ wildcard can be used to match substrings anywhere in the search value.</p>
<p>Combining queries: <br/>
</p>
<p>Queries can be combined using the ‘&amp;&amp;’ for <i>AND</i>, ‘||’ for <i>OR</i> and parentheses to define nesting criteria.</p> <h2>SEE ALSO</h2>
<p><b>MDFinder</b>(1), <b>GWorkspace</b>(1), <b><a href="/docs/linux/man/7-gnustep/">GNUstep</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>mdfind</b> and GWMetadata were written by Enrico Sersale.</p>
<p>This manual page was added by Yavor Doganov &lt;yavor@gnu.org&gt; for the Debian distribution because the original program does not have one.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 Free Software Foundation, Inc.</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved.</p>
