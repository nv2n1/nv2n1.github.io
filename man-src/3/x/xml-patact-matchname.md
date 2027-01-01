---
title: "XML::PatAct::MatchName(3)"
name: "xml-patact-matchname"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-patact-matchname/"
description: "XML::PatAct::MatchName – A pattern module for matching element names"
---

<p>XML::PatAct::MatchName – A pattern module for matching element names</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::PatAct::MatchName;
 my $matcher = XML::PatAct::MatchName-&gt;new();
 my $patterns = [ 'foo' =&gt; ACTION,
                  'bar/foo' =&gt; ACTION,
                  ... ];</code></pre><h2>DESCRIPTION</h2>
<p>XML::PatAct::MatchName is a pattern module for use with PatAct drivers for applying pattern-action lists to XML parses or trees. XML::PatAct::MatchName is a simple pattern module that uses just element names to match on. If multiple names are supplied separated by `&quot;/&quot;' characters, then all of the parent element names must match as well.</p>
<p>The order of patterns in the list is not significant. XML::PatAct::MatchName will use the most specific match. Using the synopsis above as an example, if you have an element `&quot;foo&quot;', `&quot;bar/foo&quot;' will match if `&quot;foo&quot;' is in an element `&quot;bar&quot;', otherwise just the pattern with `&quot;foo&quot;' will match.</p> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>``Using PatAct Modules'' and ``Creating PatAct Modules'' in libxml-perl.</p>
