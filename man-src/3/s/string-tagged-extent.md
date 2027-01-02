---
title: "String::Tagged::Extent(3)"
name: "string-tagged-extent"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-tagged-extent/"
description: "\"String::Tagged::Extent\" – represents a range within a \"String::Tagged\""
---

<p>&quot;String::Tagged::Extent&quot; – represents a range within a &quot;String::Tagged&quot;</p> <h2>DESCRIPTION</h2>
<p>These objects represent a range of characters within the containing String::Tagged object. The range they represent is fixed at the time of creation. If the containing string is modified by a call to &quot;set_substr&quot; then the effect on the extent object is not defined. These objects should be considered as relatively short-lived - used briefly for the purpose of querying the result of an operation, then discarded soon after.</p> <h2>METHODS</h2> <h3>string</h3>
<pre>   $extent-&gt;string;
</pre>
<p>Returns the containing String::Tagged object.</p> <h3>start</h3>
<pre>   $extent-&gt;start;
</pre>
<p>Returns the start index of the extent. This is the index of the first character within the extent.</p> <h3>end</h3>
<pre>   $extent-&gt;end;
</pre>
<p>Returns the end index of the extent. This is the index of the first character beyond the end of the extent.</p> <h3>anchor_before</h3>
<pre>   $extent-&gt;anchor_before;
</pre>
<p>True if this extent begins &quot;before&quot; the start of the string. Only certain methods return extents with this flag defined.</p> <h3>anchor_after</h3>
<pre>   $extent-&gt;anchor_after;
</pre>
<p>True if this extent ends &quot;after&quot; the end of the string. Only certain methods return extents with this flag defined.</p> <h3>length</h3>
<pre>   $extent-&gt;length;
</pre>
<p>Returns the number of characters within the extent.</p> <h3>substr</h3>
<pre>   $extent-&gt;substr;
</pre>
<p>Returns the substring contained by the extent, as a String::Tagged complete with all the relevant tag values.</p> <h3>plain_substr</h3>
<pre>   $extent-&gt;plain_substr;
</pre>
<p>Returns the substring of the underlying plain string buffer contained by the extent, as a plain Perl string.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
