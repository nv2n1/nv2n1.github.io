---
title: "XML::PatAct::PatternTempl(3)"
name: "xml-patact-patterntempl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-patact-patterntempl/"
description: "XML::PatAct::PATTERN – A pattern module for"
---

<p>XML::PatAct::PATTERN – A pattern module for</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::PatAct::PATTERN;
 my $patterns = [ PATTERN =&gt; ACTION,
                  ... ]
 my $matcher = XML::PatAct::PATTERN-&gt;new( Patterns =&gt; $patterns );</code></pre><h2>DESCRIPTION</h2>
<p>XML::PatAct::PATTERN is a pattern module for use with PatAct action modules for applying pattern-action lists to XML parses or trees. XML::PatAct::PATTERN ...</p>
<p>Parameters can be passed as a list of key, value pairs or a hash.</p>
<p>DESCRIBE THE FORMAT OR LANGUAGE OF YOUR PATTERNS HERE</p> <h2>AUTHOR</h2>
<p>This template file was written by Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>``Using PatAct Modules'' and ``Creating PatAct Modules'' in libxml-perl.</p>
