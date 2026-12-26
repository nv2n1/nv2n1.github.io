---

title: "hashkit_is_allocated(3)"
name: "hashkit_is_allocated"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hashkit_is_allocated/"
description: "hashkit_is_allocated – libhashkit Documentation"
---

<p>hashkit_is_allocated – libhashkit Documentation</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>#include &lt;libhashkit-1.0/hashkit.h&gt;</b></dt> 
<dd>Compile and link with -lhashkit</dd>
</dl><dl> 
<dt><b>typedef struct hashkit_st hashkit_st</b></dt> 

</dl><dl> 
<dt><b>hashkit_st *hashkit_create(hashkit_st *hash)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- memory address of a <b>hashkit_st</b> struct; if a nullptr is passed, the struct will be dynamically allocated by libhashkit</dd> 
<dt><b>Returns</b></dt> 
<dd>pointer to initialized <b>hashkit_st</b> structure</dd>
</dl><dl> 
<dt><b>hashkit_st *hashkit_clone(hashkit_st *destination, const hashkit_st *ptr)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 

</dl><ul> <li><b>destination</b> -- memory address of a <b>hashkit_st</b> struct; if a nullptr is passed, the struct will be dynamically allocated by libhashkit</li> <li><b>ptr</b> -- pointer of the <b>hashkit_st</b> struct to copy</li>
</ul><dl> 
<dt><b>Returns</b></dt> 
<dd>pointer to a <b>hashkit_st</b> structure (<b>destination</b>, if not nullptr), initialized from <b>ptr</b></dd>
</dl><dl> 
<dt><b>void hashkit_free(hashkit_st *hash)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> struct</dd>
</dl><dl> 
<dt><b>bool hashkit_is_allocated(const hashkit_st *hash)</b></dt> 

</dl><dl> 
<dt><b>Parameters</b></dt> 
<dd><b>hash</b> -- pointer to an initialized <b>hashkit_st</b> struct</dd> 
<dt><b>Returns</b></dt> 
<dd>bool, whether the <b>hash</b> struct was dynamically allocated</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>hashkit_create()</b> function initializes a hashkit object for use. If you pass a nullptr argument for hash, then the memory for the object is allocated. If you specify a pre-allocated piece of memory, that is initialized for use.</p>
<p>The <b>hashkit_clone()</b> function initializes a hashkit object much like <b>hashkit_create()</b>, but instead of using default settings it will use the settings of the ptr hashkit object.</p>
<p>The <b>hashkit_free()</b> frees any resources being consumed by the hashkit objects that were initialized with <b>hashkit_create()</b> or <b>hashkit_clone()</b>.</p>
<p>The <b>hashkit_is_allocated()</b> reports whether the memory was allocated for a hashkit object.</p> <h2>RETURN VALUE</h2>
<p><b>hashkit_create()</b> and <b>hashkit_clone()</b> will return nullptr on failure or pointer to <b>hashkit_st</b> on success.</p>
<p><b>hashkit_is_allocated()</b> returns true if the memory for the hashkit object was allocated inside of <b>hashkit_create()</b> or <b>hashkit_clone()</b>, otherwise it is false and was user-supplied memory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libhashkit/">libhashkit</a>(3) &lt;https://linux.die.net/man/3/libhashkit&gt;</b> <b><a href="/docs/linux/man/3-hashkit_value/">hashkit_value</a>(3) &lt;https://linux.die.net/man/3/hashkit_value&gt;</b> <b>hashkit_function3) &lt;https://linux.die.net/man//hashkit_function3)&gt;</b></p>
