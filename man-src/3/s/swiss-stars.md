---
title: "SWISS::Stars(3)"
name: "swiss-stars"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swiss-stars/"
description: "SWISS::Stars.pm"
---

<p>SWISS::Stars.pm</p> <h2>DESCRIPTION</h2>
<p><b>SWISS::Stars</b> represents the ** lines within an SWISS-PROT + TrEMBL entry. These are the lines with the line tag ** which are normally not publicly visible.</p>
<p><b>SWISS::Stars</b> is a master object like SWISS::Entry. It contains subobjects which represent the different line types in the ** section. Each line type has a two letter tag in addition to the ** line tag. This module has been written to allow easy addition of new ** line types. To use a new ** line tag, just use the tag as an object dereference. Example:</p>

<pre> $entry-&gt;Stars-&gt;XX-&gt;add(&quot;New XX tag line.&quot;,&quot;Second new XX tag line.&quot;);
</pre>
<p>If there is no class SWISS::Stars::XX, the class of the new object will be SWISS::Stars::default, which handles lines with the corresponding tag as an array of lines. If more specific handling is required, a new class SWISS::Stars::XX can be created following the template of SWISS::Stars::default. An example is SWISS::Stars::aa.</p>
<p>Subclass names and new line tags have to be two-letter-tags. <b>No checks are made wheter the dereferenced tag is allowed.</b></p>
<p>Access to the (old) unstructured ANNOTATOR'S SECTION is provided by the line tag 'aa'.</p>

<pre> $entry-&gt;Stars-&gt;aa-&gt;add(&quot;Testline 1.&quot;,&quot;Second new test line.&quot;);
</pre>
<p>will add these two lines to the ANNOTATOR'S SECTION.</p> <h2>Inherits from</h2>
<p>SWISS::BaseClass.pm</p> <h2>Attributes</h2>
<p>No public attributes apart from the subclasses.</p> <h2>Methods</h2> <h3>Standard methods</h3>
<dl> 
<dt>new</dt> 
 
<dt>fromText</dt> 
 
<dt>toText</dt> 
 
<dt>update</dt> 

</dl>
