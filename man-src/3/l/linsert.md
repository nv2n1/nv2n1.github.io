---
title: "linsert(3)"
name: "linsert"
section: "3"
letter: "l"
url: "/docs/linux/man/3-linsert/"
description: "linsert – Insert elements into a list"
---

<p>linsert – Insert elements into a list</p> <h2>SYNOPSIS</h2>
<p>linsert list index ?element element ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This command produces a new list from <i>list</i> by inserting all of the <i>element</i> arguments just before the <i>index</i>'th element of <i>list</i>. Each <i>element</i> argument will become a separate element of the new list. If <i>index</i> is less than or equal to zero, then the new elements are inserted at the beginning of the list, and if <i>index</i> is greater or equal to the length of <i>list</i>, it is as if it was <b>end</b>. As with <b>string index</b>, the <i>index</i> value supports both simple index arithmetic and end-relative indexing.</p>
<p>Subject to the restrictions that indices must refer to locations inside the list and that the <i>element</i>s will always be inserted in order, insertions are done so that when <i>index</i> is start-relative, the first <i>element</i> will be at that index in the resulting list, and when <i>index</i> is end-relative, the last <i>element</i> will be at that index in the resulting list.</p> <h2>EXAMPLE</h2>
<p>Putting some values into a list, first indexing from the start and then indexing from the end, and then chaining them together:</p>
 <pre>set oldList {the fox jumps over the dog}
set midList [<b>linsert</b> $oldList 1 quick]
set newList [<b>linsert</b> $midList end-1 lazy]
# The old lists still exist though...
set newerList [<b>linsert</b> [<b>linsert</b> $oldList end-1 quick] 1 lazy]</pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lappend(3tcl), lindex(3tcl), llength(3tcl), lsearch(3tcl), lset(3tcl), lsort(3tcl), lrange(3tcl), lreplace(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>element, insert, list</p>
