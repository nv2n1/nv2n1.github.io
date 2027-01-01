---
title: "PMIx_Value_unload(3)"
name: "pmix_value_unload"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmix_value_unload/"
description: "PMIx_Value_unload – Unload the contents of a pmix_value_t(5)"
---

<p><i>PMIx_Value_unload</i> – Unload the contents of a pmix_value_t(5)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pmix.h&gt;
pmix_status_t PMIx_Value_unload(pmix_value_t *val,
                                void **data,
                                size_t *sz);</code></pre><h3>Python Syntax</h3><p>No Python equivalent - the pmix_value_t equivalent in Python is a dictionary containing a value and type field. It is therefore unnecessary to provide an equivalent “unload” function.</p><h2>INPUT PARAMETERS</h2> <ul> <li><b>val</b>: Pointer to a pmix_value_t(5) struct containing the value to be unloaded.</li> <li><b>data</b>: Pointer to the location where the data value is to be returned</li> <li><b>sz</b>: Pointer to return the size of the unloaded value</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>PMIx_Value_unload</b> function follows the format of the data in the <i>pmix_value_t</i> structure. If the data type in the pmix_value_t(5) is:</p> <ul> <li>a standard datatype (e.g., a <i>size_t</i>) or a PMIx abstraction of a standard datatype (e.g., a pmix_status_t(5), then the function just copies the data across. The caller needs to provide the storage for the data.</li> <li>a pointer (e.g., the <i>(void*)ptr</i> field) or a PMIx defined structure (e.g., the pmix_byte_object_t(5)), then the function malloc’s the storage for the value, copies the fields into the new storage, and returns that storage to the caller. The caller needs to provide storage for the pointer to the returned value.</li>
</ul>
<p>So in other words, the caller needs to provide storage (and a pointer to) the place where the final data is to be put. If it’s a statndard data field, the value will be placed in the provided storage. If it’s a PMIx-defined struct, then the function will place the pointer to that malloc’d data in the provided storage.</p>
<p>The source <i>pmix_value_t</i> will not be altered in any way, and it can be modified or free’d without affecting the unloaded data once the function has completed.</p>
<p>Note that this has an unusual side effect. For example, consider the case where the <b>pmix_value_t</b> contains a <b>pmix_byte_object_t</b>. In this case, the caller would need to pass the address of a pointer to a <b>pmix_byte_object_t</b> to the <i>PMIx_Value_unload</i> function since the byte object (and not its internal data) is what is being unloaded. The returned size, therefore, is the size of a <b>pmix_byte_object_t</b>, <i>not</i> the number of bytes in the <b>bytes</b> field of the object.</p> <h2>RETURN VALUE</h2>
<p>Returns <b>PMIX_SUCCESS</b> on success. On error, a negative value corresponding to a PMIx <b>errno</b> is returned.</p> <h2>EXAMPLES</h2>
<p>Unloading a string:</p> 
<pre>pmix_value_t val;
char *str;
size_t sz;
pmix_status_t rc;
val.type = PMIX_STRING;
val.data.string = &quot;this is a string&quot;;
rc = PMIx_Value_unload(&amp;val, (void**)&amp;str, &amp;sz);
</pre>
<p>On return of <b>PMIX_SUCCESS</b>, the variable <i>str</i> will point to a new copy of the string “this is a string”, and <i>sz</i> will equal the length of that string. Note that the function placed the location of the string into the provided <i>str</i> location as the <b>char*</b> datatype is a standard one. Similarly:</p> 
<pre>pmix_value_t val;
uint32_t u32, *uptr;
pmix_status_t rc;
val.type = PMIX_UINT32;
val.data.u32 = 1234;
uptr = &amp;u32;
rc = PMIx_Value_unload(&amp;val, (void**)&amp;uptr, &amp;sz);
</pre>
<p>On return of <b>PMIX_SUCCESS</b>, the variable <i>u32</i> will contain a value of <i>1234</i> and <i>sz</i> will equal 4. However:</p> 
<pre>pmix_value_t val;
pmix_byte_object_t *bo;
pmix_status_t rc;
val.type = PMIX_BYTE_OBJECT;
val.data.bo.bytes = malloc(32);
val.data.bo.size = 32;
rc = PMIx_Value_unload(&amp;val, (void**)&amp;bo, &amp;sz);
</pre>
<p>On return of <b>PMIX_SUCCESS</b>, the variable <i>bo</i> will point to a newly allocated pmix_byte_object_t(5) struct containing a <i>bytes</i> field of 32 bytes and a <i>size</i> of 32 because this is a PMIx-defined data structure. The <i>sz</i> parameter will equal 16 as that is the size of the structure.</p>
<p><b>See also:</b></p> <p>pmix_value_t(5)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
