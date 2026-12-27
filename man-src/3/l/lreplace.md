---
title: "lreplace(3)"
name: "lreplace"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lreplace/"
description: "lreplace – Replace elements in a list with new elements"
---

<p>lreplace – Replace elements in a list with new elements</p> <h2>SYNOPSIS</h2>
<p>lreplace list first last ?element element ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p><b>lreplace</b> returns a new list formed by replacing zero or more elements of <i>list</i> with the <i>element</i> arguments. <i>first</i> and <i>last</i> are index values specifying the first and last elements of the range to replace. The index values <i>first</i> and <i>last</i> are interpreted the same as index values for the command <b>string index</b>, supporting simple index arithmetic and indices relative to the end of the list. 0 refers to the first element of the list, and <b>end</b> refers to the last element of the list.</p>
<p>If either <i>first</i> or <i>last</i> is less than zero, it is considered to refer to before the first element of the list. This allows <b>lreplace</b> to prepend elements to <i>list</i>. If either <i>first</i> or <i>last</i> indicates a position greater than the index of the last element of the list, it is treated as if it is an index one greater than the last element. This allows <b>lreplace</b> to append elements to <i>list</i>.</p>
<p>If <i>last</i> is less than <i>first</i>, then any specified elements will be inserted into the list before the element specified by <i>first</i> with no elements being deleted.</p>
<p>The <i>element</i> arguments specify zero or more new elements to be added to the list in place of those that were deleted. Each <i>element</i> argument will become a separate element of the list. If no <i>element</i> arguments are specified, then the elements between <i>first</i> and <i>last</i> are simply deleted.</p> <h2>EXAMPLES</h2>
<p>Replacing an element of a list with another:</p>
 <pre>% <b>lreplace</b> {a b c d e} 1 1 foo
a foo c d e</pre> <p>Replacing two elements of a list with three:</p>
 <pre>% <b>lreplace</b> {a b c d e} 1 2 three more elements
a three more elements d e</pre> <p>Deleting the last element from a list in a variable:</p>
 <pre>% set var {a b c d e}
a b c d e
% set var [<b>lreplace</b> $var end end]
a b c d</pre> <p>A procedure to delete a given element from a list:</p>
 <pre>proc lremove {listVariable value} {
    upvar 1 $listVariable var
    set idx [lsearch -exact $var $value]
    set var [<b>lreplace</b> $var $idx $idx]
}</pre> <p>Appending elements to the list; note that <b>end+2</b> will initially be treated as if it is <b>6</b> here, but both that and <b>12345</b> are greater than the index of the final item so they behave identically:</p>
 <pre>% set var {a b c d e}
a b c d e
% set var [<b>lreplace</b> $var 12345 end+2 f g h i]
a b c d e f g h i</pre> <h2>SEE ALSO</h2>
<p>list(3tcl), lappend(3tcl), lindex(3tcl), linsert(3tcl), llength(3tcl), lsearch(3tcl), lset(3tcl), lrange(3tcl), lsort(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>element, list, replace</p>
