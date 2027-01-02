---
title: "Devel::MAT::Tool::Show(3)"
name: "devel-mat-tool-show"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-show/"
description: "\"Devel::MAT::Tool::Show\" – show information about a given SV"
---

<p>&quot;Devel::MAT::Tool::Show&quot; – show information about a given SV</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool provides a command that prints interesting information from within an SV. Its exact output will depend on the type of SV it is applied to.</p> <h2>COMMANDS</h2> <h3>show</h3>
<pre>   pmat&gt; show 0x1bbf598
   IO() at 0x1bbf598 with refcount 2
     blessed as IO::File
     ifileno=2
     ofileno=2
</pre>
<p>Prints information about the given SV.</p> <h3>elems</h3>
<pre>   pmat&gt; elems endav
     [0] CODE(PP) at 0x562e93222dc8
</pre>
<p>Prints elements of an ARRAY SV.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--count, -c MAX</dt> 
<dd>Show at most this number of elements (default 50).</dd> 
<dt>--start, -s COUNT</dt> 
<dd>Start at the given index.</dd>
</dl> <h3>values</h3>
<pre>   pmat&gt; values defstash
     {&quot;\b&quot;}                GLOB($%*) at 0x562e93114eb8
     {&quot;\017&quot;}              GLOB($*) at 0x562e9315a428
     ...
</pre>
<p>Prints values of a HASH or STASH SV.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--count, -c MAX</dt> 
<dd>Show at most this number of values (default 50).</dd> 
<dt>--skip, -s COUNT</dt> 
<dd>Skip over this number of keys initially before starting to print.</dd> 
<dt>--no-sort, -n</dt> 
<dd>Don't bother to sort keys before printing. Keys will be printed in no particular order (though the order will at least be stable between successive invocations of the command during the same session).</dd>
</dl>
<p>Takes the following positional arguments:</p>
<dl> 
<dt>•</dt> 
<dd>Optional filter pattern. If present, will only count and display keys matching the given regexp. Must be specified in the form &quot;/PATTERN/&quot; with optional trailing flags. The only permitted flags are &quot;adilmsux&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
