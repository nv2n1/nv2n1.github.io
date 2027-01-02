---
title: "wml_p6_asubst(1)"
name: "wml_p6_asubst"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wml_p6_asubst/"
description: "asubst – Area Substitution"
---

<p>asubst – Area Substitution</p> <h2>SYNOPSIS</h2>
<pre><code>asubst [-o outputfile] [-v] [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>asubst</i> program reads <i>inputfile</i> or from &quot;stdin&quot; and performs the following action: Characters and substrings are substituted according to Perl-like substitution commands enclosed by surrounding area delimiters. The substitution commands recognized are</p>

<pre>   [[s/pattern/string/options]]
   [[tr/input/output/options]]
</pre>
<p>and the areas are defined by blocks delimited via</p>

<pre>  {: ... :}
</pre> <h2>EXAMPLE</h2>
<pre>  {: [[s/�/&amp;auml;/]] [[s/�/&amp;uuml;/]]
  Foo Bar Baz Quux with Umlauts � and �
  :}
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>outputfile</i></dt> 
<dd>This redirects the output to <i>outputfile</i>. Usually the output will be send to &quot;stdout&quot; if no such option is specified or <i>outputfile</i> is &quot;&quot;-&quot;&quot;.</dd> 
<dt><b>-v</b></dt> 
<dd>This sets verbose mode where some processing information will be given on the console.</dd>
</dl> <h2>AUTHOR</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
</pre>
