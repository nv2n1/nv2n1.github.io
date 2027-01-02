---
title: "semanage_fcontext_iterate_local(3)"
name: "semanage_fcontext_iterate_local"
section: "3"
letter: "s"
url: "/docs/linux/man/3-semanage_fcontext_iterate_local/"
description: "semanage_iterate – SELinux Management API"
---

<p>semanage_iterate – SELinux Management API</p>
 <h2>SYNOPSIS</h2>
<p>The following iterate function is supported for any semanage record. Replace the function and object name as necessary.</p><pre><code>extern int ITERATE_FUNCTION (
semanage_handle_t *handle,
int (*handler) (
const semanage_OBJECT_t *object,
void *varg),
void *handler_arg);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>Behavior:</b></dt> 
<dd>The iterate function will execute the specified handler over all objects in the selected location. An arbitrary argument can be passed into the handler function along with each object. <p>The object passed in is property of the libsemanage library, and may not be modified or preserved - use <b>semanage_OBJECT_clone</b> if that is necessary.</p> <p>The handler code may not invoke any semanage write requests for the same object type (i.e. modifying the underlying store is not allowed). The iterate function is reentrant only while inside a transaction (see <b>semanage_begin_transaction</b> ). It is not safe to execute other semanage read or write requests within iterate if not inside a transaction. The handler may return -1 to signal error exit, 0 to signal continue, and 1 to signal successful exit early (the iterate function will stop accordingly).</p>  </dd> 
<dt><b>Parameters:</b></dt> 
<dd>The <i>handle</i> is used to track persistent state across semanage calls, and for error reporting. The <i>handler</i> is the function to execute, with <i>handler_arg</i> as its second parameter, and each object as its first parameter.  </dd> 
<dt><b>Requirements:</b></dt> 
<dd>This function requires an semanage connection to be established (see <b>semanage_connect</b>(3) )  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>In case of failure, -1 is returned, and the semanage error callback is invoked, describing the error. Otherwise a non-negative integer is returned (a commit number). The same number will be returned by all other semanage object read calls until the next commit.</p>
 <h2>SEE ALSO</h2>
<p><b>semanage_handle_create</b>(3), <b>semanage_connect</b>(3), </p>
