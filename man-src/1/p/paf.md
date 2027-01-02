---
title: "paf(1)"
name: "paf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-paf/"
description: "paf – Pod Abstract Filter. Transform Pod documents from the command line."
---

<p>paf – Pod Abstract Filter. Transform Pod documents from the command line.</p> <h2>SYNOPSIS</h2>
<pre><code> sh$&gt;
  paf summary /usr/bin/paf
  paf add_podcmds SomeModule.pm
  paf sort -heading=METHODS Pod/Abstract/Node.pm # METHODS is default
  paf sort summary Pod/Abstract/Node.pm
  
  # See Pod::Abstract::Filter::overlay
  paf overlay sort cut clear_podcmds SomeClass.pm
  
  # -p will emit pod source, instead of spawning perldoc.
  paf -p sort Pod::Abstract::Node
  paf -p find hoist Pod::Abstract::Node</code></pre><h2>DESCRIPTION</h2>
<p>Paf is a small but powerful, modular Pod filter and transformation tool. It allows full round-trip transformation of Pod documents using the Pod::Abstract library, with multiple filter chains without having to serialise/re-parse the document at each step.</p>
<p>Paf comes with a small set of useful filters, but can be extended by simply writing new classes in the &quot;Pod::Abstract::Filter&quot; namespace.</p> <h2>FILTERS</h2> <h3>add_podcmds</h3>
<p>Add explicit =pod commands at the end of each cut section, so that all pod sections are started with an =pod command.</p> <h3>clear_podcmds</h3>
<p>Remove all =pod commands that are not ending cut blocks. This will clean up documents that have been reduced using the &quot;cut&quot; filter too.</p> <h3>cut</h3>
<p>Remove all cut nodes, so that only the pod remains.</p> <h3>overlay</h3>
<pre> paf overlay Source.pm
</pre>
<p>For overlay to work, there must be a &quot;begin :overlay/end :overlay&quot; section in the Source file, with &quot;=overlay SECTION Module&quot; definitions inside. The net effect is that any missing subheadings in SECTION are added from the same section in the specified Modules.</p>
<p>Note that this will overlay the whole subheading, INCLUDING CUT NODES, so it can add code to the source document. Use &quot;cut&quot; if you don't want this.</p>
<p>Each overlaid section will include a &quot;=for overlay from&quot; marker, so that it can be replaced by a subsequent overlay from the same file/module. These sections will be replaced in-place, so ordering of sections once first overlaid will be preserved.</p> <h3>unoverlay</h3>
<pre> paf unoverlay Source.pm
</pre>
<p>Strips <b>all</b> sections marked as overlaid and matching the overlay spec from the source.</p> <h3>sort</h3>
<pre> paf sort [-heading=METHODS] Source.pm
</pre>
<p>Sort all of the subheadings in the named heading (METHODS if not provided).</p>
<p>This will move cut nodes around with their headings, so your code will mutate. Use &quot;cut&quot; if you only want pod in the output.</p>
<p>Alternatively, you can also cause sorting of headings to occur by including &quot;=for sorting&quot; at the start of your section (before the first subheading).</p> <h3>summary</h3>
<p>Provide an abbreviated summary of the document. If there is a verbatim node in the body of a heading containing the heading name, it will be considered an example and expanded as part of the summary.</p> <h3>find</h3>
<pre> paf find [-f=]name Source.pm
</pre>
<p>Find specific sub-sections or list items mentioning name. Used to restrict a larger document down to a smaller set that you're interested in. If no -f is specified, then the word following find will be the search term.</p> <h3>uncut</h3>
<pre> paf uncut Source.pm
</pre>
<p>Convert cut nodes in the source into verbatim text. Not the inverse of cut!</p> <h3>number_sections</h3>
<pre> paf number_sections Source.pm
</pre>
<p>Applies simple multipart (3.1.2) section numbering to head1 through head4 headings.</p>
<p>Note that number_sections will currently stuff up some of the cleverness in things like summary, as the section names won't match function names any more.</p>
