---

title: "globus_list_copy_reverse(3)"
name: "globus_list_copy_reverse"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_list_copy_reverse/"
description: "globus_rsl_list – List Functions"
---

<p>globus_rsl_list – List Functions</p>
<p> <br/> - List Functions.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>globus_list_t * globus_list_copy_reverse (globus_list_t *orig) Create a reverse-order copy of a list.</p><h2>Detailed Description</h2>
<p>List Functions.</p>

 <h2>Function Documentation</h2> <h3>globus_list_t * globus_list_copy_reverse (globus_list_t * orig)</h3>
<p>Create a reverse-order copy of a list. The <b>globus_list_copy_reverse()</b> function creates and returns a copy of its input parameter, with the order of the list elements reversed. This copy is a shallow copy of list nodes, so both the list pointed to by <i>orig</i> and the returned list point to the same list element data.</p>

<p><b>Parameters</b></p>
<p><i>orig</i> A pointer to the list to copy.</p>
<p><b>Returns</b></p>
<p>Upon success, <b>globus_list_copy_reverse()</b> returns a new list containing the same elements as the list pointed to by <i>orig</i> in reverse order. If an error occurs, <b>globus_list_copy_reverse()</b> returns NULL.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_rsl from the source code.</p>
