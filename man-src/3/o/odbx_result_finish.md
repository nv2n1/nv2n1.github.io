---
title: "odbx_result_finish(3)"
name: "odbx_result_finish"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbx_result_finish/"
description: "odbx_result_finish, odbx_result_free – Closes the result set and frees its allocated memory"
---

<p>odbx_result_finish, odbx_result_free – Closes the result set and frees its allocated memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;opendbx/api.h&gt;
int odbx_result_finish
(odbx_result_t* result);
void odbx_result_free
(odbx_result_t* result);</code></pre><h2>DESCRIPTION</h2>
<p><b>odbx_result_finish</b>() closes the result set which may also include dropping the non-fetched rows sent by the server. It releases all resources allocated by <b>odbx_result</b>() and by the native database library which are attached to result as well as the memory the first parameter is pointing to. Trying to free result manually using free() will create memory leaks because it contains more dynamically allocated structures and also the memory of the result set allocated by the native database library. <b>odbx_result_finish</b>() must be called even if the statement was not a SELECT-like statement which returned now rows as it may be necessary to commit the changes done by the statement.</p>
<p><b>odbx_result_free</b>() performs the same tasks as <b>odbx_result_finish</b>() but is unable to return an error if the task couln't be completed. It shouldn't be used in applications linking to the OpenDBX library version 1.3.8 or later and it will be removed from the library at a later stage.</p>
<p>result must be valid a result set created by <b>odbx_result</b>() which is returned via its second parameter. After feeding it to <b>odbx_result_finish</b>() it becomes invalid and must not be feed to it again. Otherwise a &quot;double free&quot; may occur and the application may be terminated.</p> <h2>RETURN VALUE</h2>
<p><b>odbx_result_finish</b>() returns ODBX_ERR_SUCCESS, or an error code whose value is less than zero if one of the operations couldn't be completed successfully. Possible error codes are listed in the error section and they can be feed to <b>odbx_error</b>() and <b>odbx_error_type</b>() to get further details.</p> <h2>ERRORS</h2>
<dl> 
<dt>-ODBX_ERR_BACKEND</dt> 
<dd>The native database library returned an error</dd> 
<dt>-ODBX_ERR_PARAM</dt> 
<dd>The result parameter is invalid</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>odbx_result</b>()</p>
