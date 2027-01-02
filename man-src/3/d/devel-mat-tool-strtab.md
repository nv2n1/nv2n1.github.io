---
title: "Devel::MAT::Tool::Strtab(3)"
name: "devel-mat-tool-strtab"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-tool-strtab/"
description: "\"Devel::MAT::Tool::Strtab\" – show information about the shared string table"
---

<p>&quot;Devel::MAT::Tool::Strtab&quot; – show information about the shared string table</p> <h2>DESCRIPTION</h2>
<p>This &quot;Devel::MAT&quot; tool provides a command for listing entries from the shared string table, and identifying places where those strings are used.</p> <h2>COMMANDS</h2> <h3>strtab</h3>
<pre>   pmat&gt; strtab
   ...
</pre>
<p>Prints a list of the keys from the shared string table. For each entry, it attempts to identify other places where the string is shared.</p>
<p>Takes the following named options:</p>
<dl> 
<dt>--count, -c MAX</dt> 
<dd>Show at most this number of values (default 10).</dd> 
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
