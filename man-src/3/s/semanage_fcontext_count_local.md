---
title: "semanage_fcontext_count_local(3)"
name: "semanage_fcontext_count_local"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_fcontext_count_local/"
description: "semanage_count – SELinux Management API"
---

<p>semanage_count – SELinux Management API</p>
 <h2>SYNOPSIS</h2>
<p>The following count function is supported for any semanage record. Replace the function and object name as necessary.</p><pre><code>extern int COUNT_FUNCTION (
semanage_handle_t *handle,
unsigned int* response);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>Behavior:</b></dt> 
<dd>The count function will return the number of all objects in the selected location.  </dd> 
<dt><b>Parameters:</b></dt> 
<dd>The <i>handle</i> is used to track persistent state across semanage calls, and for error reporting. The number of objects will be stored at the location pointed by <i>response.</i>  </dd> 
<dt><b>Requirements:</b></dt> 
<dd>This function requires an semanage connection to be established (see <b>semanage_connect</b>(3) )  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise a non-negative integer is returned (a commit number). The same number will be returned by all other semanage object read calls until the next commit.</p>
 <h2>SEE ALSO</h2>
<p><b>semanage_handle_create</b>(3), <b>semanage_connect</b>(3), </p>
