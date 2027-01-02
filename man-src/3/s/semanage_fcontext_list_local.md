---
title: "semanage_fcontext_list_local(3)"
name: "semanage_fcontext_list_local"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_fcontext_list_local/"
description: "semanage_list – SELinux Lists Management API"
---

<p>semanage_list – SELinux Lists Management API</p>
 <h2>SYNOPSIS</h2>
<p>The following list function is supported for any SELinux managent record. Replace the function and object name as necessary.</p><pre><code>extern int LIST_FUNCTION (
semanage_handle_t *handle,
semanage_OBJECT_t ***objects,
unsigned int* count);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>Behavior:</b></dt> 
<dd>The list function will return an array of all the objects in the selected location.  </dd> 
<dt><b>Parameters:</b></dt> 
<dd>The <i>handle</i> is used to track persistent state across semanage calls, and for error reporting. The function will allocate and populate the array of objects, and store it at the location pointed by <i>objects.</i> It will write the number of objects at the location pointed by <i>count.</i> The array, and all its objects become property of the caller. Each object must be freed with <b>semanage_OBJECT_free.</b>  </dd> 
<dt><b>Requirements:</b></dt> 
<dd>This function requires an semanage connection to be established (see <b>semanage_connect</b>(3) )  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise a non-negative integer is returned (a commit number). The same number will be returned by all other semanage object read calls until the next commit.</p>
 <h2>SEE ALSO</h2>
<p><b>semanage_handle_create</b>(3), <b>semanage_connect</b>(3), </p>
