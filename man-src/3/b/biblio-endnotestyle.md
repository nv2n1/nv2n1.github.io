---
title: "Biblio::EndnoteStyle(3)"
name: "biblio-endnotestyle"
section: "3"
letter: "b"
url: "/docs/linux/man/3-biblio-endnotestyle/"
description: "Biblio::EndnoteStyle – reference formatting using Endnote-like templates"
---

<p>Biblio::EndnoteStyle – reference formatting using Endnote-like templates</p> <h2>SYNOPSIS</h2>
<pre><code> use Biblio::EndnoteStyle;
 $style = new Biblio::EndnoteStyle();
 ($text, $errmsg) = $style-&gt;format($template, \%fields);</code></pre><h2>DESCRIPTION</h2>
<p>This small module provides a way of formatting bibliographic references using style templates similar to those used by the popular reference management software Endnote (http://www.endnote.com/). The API is embarrassingly simple: a formatter object is made using the class's constructor, the &quot;new()&quot; method; &quot;format()&quot; may then be repeatedly called on this object, using the same or different templates.</p>
<p>(The sole purpose of the object is to cache compiled templates so that multiple &quot;format()&quot; invocations are more efficient than they would otherwise be. Apart from that, the API might just as well have been a single function.)</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<pre> $style = new Biblio::EndnoteStyle();
</pre>
<p>Creates a new formatter object. Takes no arguments.</p> <h3><b>debug()</b></h3>
<pre> $olddebug = $style-&gt;debug(1);
</pre>
<p>Turns debugging on or off and returns the old debugging status. If an argument is provided, then debugging is turned either on or off according to whether then argument is true or false. In any case, the old value of the debugging status is returned, so that a call with no argument is a side-effect-free inquiry.</p>
<p>When debugging is turned on, compiled templates are dumped to standard error. It is not pretty.</p> <h3><b>format()</b></h3>
<pre> ($text, $errmsg) = $style-&gt;format($template, \%fields);
</pre>
<p>Formats a reference, consisting of a hash of fields, according to an Endnote-like template. The template is a string essentially the same as those used in Endnote, as documented in the Endnote X User Guide at http://www.endnote.com/support/helpdocs/EndNoteXWinManual.pdf pages 390ff. In particular, pages 415-210 have details of the recipe format. Because the templates used in this module are plain text, a few special characters are used:</p>
<dl> 
<dt>¬</dt> 
<dd>Link adjacent words. This is the &quot;non-breaking space&quot; described on page 418 of the EndNote X</dd> 
<dt>|</dt> 
<dd>Forced Separation of elements that would otherwise be dependent.</dd> 
<dt>^</dt> 
<dd>Separator for singular/plural aternatives.</dd> 
<dt>`</dt> 
<dd>Used to prevent literal text from being interpreted as a fieldname.</dd>
</dl>
<p>The hash of fields is passed by reference: keys are fieldnames, and the corresponding values are the data. PLEASE NOTE AN IMPORTANT DIFFERENCE. Keys that do not appear in the hash at all are not considered to be fields, so that if they appear in the template, they will be interpreted as literal text; keys that appear in the hash but whose values are undefined or empty are considered to be fields with no value, and will be formatted as empty with dependent text omitted. So for example:</p>

<pre> $style-&gt;format(&quot;;Author: &quot;, { Author =&gt; &quot;Taylor&quot; }) eq &quot;:Taylor: &quot;
 $style-&gt;format(&quot;;Author: &quot;, { Author =&gt; &quot;&quot; }) eq &quot;;&quot;
 $style-&gt;format(&quot;;Author: &quot;, { xAuthor =&gt; &quot;&quot; }) eq &quot;;Author: &quot;
</pre>
<p>&quot;format()&quot; returns two values: the formatted reference and an error-message. The error message is defined if and only if the formatted reference is not.</p> <h2>AUTHOR</h2>
<p>Mike Taylor, &lt;mike@miketaylor.org.uk&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2007 by Mike Taylor.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
