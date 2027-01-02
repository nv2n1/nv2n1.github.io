---
title: "nokogiri(1)"
name: "nokogiri"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nokogiri/"
description: "nokogiri – an HTML, XML, SAX, and Reader parser"
---

<p>nokogiri – an HTML, XML, SAX, and Reader parser</p> <h2>DESCRIPTION</h2>
<p>Nokogiri (鋸) is an HTML, XML, SAX, and Reader parser. Among Nokogiri’s many features is the ability to search documents via XPath or CSS3 selectors. The <b>nokogiri</b> command parses a document, and launches an interactive ruby session (<b><a href="/docs/linux/man/1-irb/">irb</a></b>(1)), allowing one to analysing the result interactively.</p> <h2>SYNOPSYS</h2>
<p><b>nokogiri</b> &lt;<i>uri</i>|<i>path</i>&gt; [<i>options</i>]</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--type</b> [<i>TYPE</i>]</dt> 
<dd>Set the type of the document to be parsed</dd> 
<dt><b>-E</b>, <b>--encoding</b> <i>encoding</i></dt> 
<dd>Set the encoding of the document</dd> 
<dt><b>-e</b> <i>command</i></dt> 
<dd>Specifies script from command-line</dd> 
<dt><b>--rng</b> &lt;<i>uri</i>|<i>path</i>&gt;</dt> 
<dd>Validate using this rng file</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Show a message very similar to this man page</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the version of the program</dd>
</dl> <h2>EXAMPLES</h2>
<p>nokogiri http://www.ruby-lang.org/</p>
<p>nokogiri ./public/index.html</p>
<p>curl -s http://nokogiri.org | nokogiri -e'p $_.css(&quot;h1&quot;).length'</p>
