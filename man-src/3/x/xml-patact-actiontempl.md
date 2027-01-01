---
title: "XML::PatAct::ActionTempl(3)"
name: "xml-patact-actiontempl"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-patact-actiontempl/"
description: "XML::PatAct::ACTION – An action module for"
---

<p>XML::PatAct::ACTION – An action module for</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::PatAct::ACTION;
 my $patterns = [ PATTERN =&gt; ACTION,
                  ... ];
 my $matcher = XML::PatAct::ACTION-&gt;new(Patterns =&gt; $patterns,
                                        Matcher =&gt; $matcher );</code></pre><h2>DESCRIPTION</h2>
<p>XML::PatAct::ACTION is a PerlSAX handler for applying pattern-action lists to XML parses or trees. XML::PatAct::ACTION ...</p>
<p>New XML::PatAct::ACTION instances are creating by calling `<b>new()</b>'. A Parameters can be passed as a list of key, value pairs or a hash. Patterns and Matcher options are required. Patterns is the pattern-action list to apply. Matcher is an instance of the pattern or query matching module.</p>
<p>DESCRIBE THE FORMAT OF YOUR ACTIONS HERE</p> <h2>AUTHOR</h2>
<p>This template file was written by Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>``Using PatAct Modules'' and ``Creating PatAct Modules'' in libxml-perl.</p>
