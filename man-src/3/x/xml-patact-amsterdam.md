---
title: "XML::PatAct::Amsterdam(3)"
name: "xml-patact-amsterdam"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-patact-amsterdam/"
description: "XML::PatAct::Amsterdam – An action module for simplistic style-sheets"
---

<p>XML::PatAct::Amsterdam – An action module for simplistic style-sheets</p> <h2>SYNOPSIS</h2>
<pre><code> use XML::PatAct::Amsterdam;
 my $patterns = [ PATTERN =&gt; { Before =&gt; 'before',
                               After =&gt; 'after' },
                  ... ];
 my $matcher = XML::PatAct::Amsterdam-&gt;new( I&lt;OPTIONS&gt; );</code></pre><h2>DESCRIPTION</h2>
<p>XML::PatAct::Amsterdam is a PerlSAX handler for applying pattern-action lists to XML parses or trees. XML::PatAct::Amsterdam applies a very simple style sheet to an instance and outputs the result. Amsterdam gets it's name from the Amsterdam SGML Parser (ASP) which inspired this module.</p>
<p>CAUTION: Amsterdam is a very simple style module, you will run into it's limitations quickly with even moderately complex XML instances, be aware of and prepared to switch to more complete style modules.</p>
<p>New XML::PatAct::Amsterdam instances are creating by calling `<b>new()</b>'. Parameters can be passed as a list of key, value pairs or a hash. A Patterns and Matcher options are required. The following <i>OPTIONS</i> are supported:</p>
<dl> 
<dt>Patterns</dt> 
<dd>The pattern-action list to apply. The list is an anonymous array of pattern, action pairs. Each action in the list contains either or both a Before and an After string to copy to the output before and after processing an XML element. The Before and After strings may contain attribute names enclosed in square brackets (`&quot;[&quot;' <i>NAME</i> `&quot;]&quot;'), these are replaced with the value of the attribute with that name. The special <i>NAME</i> `&quot;_element&quot;' will be replaced with the element's name.</dd> 
<dt>Matcher</dt> 
<dd>An instance of the pattern or query matching module.</dd> 
<dt>Output</dt> 
<dd>An IO::Handle or one of it's subclasses (such as IO::File), if this parameter is not present and the AsString option is not used, the module will write to standard output.</dd> 
<dt>AsString</dt> 
<dd>Return the generated output as a string from the `&quot;parse()&quot;' method of the PerlSAX event generator.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ken MacLeod, ken@bitsko.slc.ut.us</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
<p>``Using PatAct Modules'' and ``Creating PatAct Modules'' in libxml-perl.</p>
