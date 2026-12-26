---

title: "context_range_get(3)"
name: "context_range_get"
section: "3"
letter: "c"
url: "/docs/linux/man/3-context_range_get/"
description: "context_new, context_str, context_free, context_type_get, context_type_set, context_range_get, context_range_set,context_role_get, context_role_set, context_user_get, context_user_set – Routines to manipulate SELinux security contexts"
---

<p>context_new, context_str, context_free, context_type_get, context_type_set, context_range_get, context_range_set,context_role_get, context_role_set, context_user_get, context_user_set – Routines to manipulate SELinux security contexts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;selinux/context.h&gt;
context_t context_new(const char *context_str);
const char * context_str(context_t con);
void context_free(context_t con);
const char * context_type_get(context_t con);
const char * context_range_get(context_t con);
const char * context_role_get(context_t con);
const char * context_user_get(context_t con);
int context_type_set(context_t con, const char *type);
int context_range_set(context_t con, const char *range);
int context_role_set(context_t con, const char *role);
int context_user_set(context_t con, const char *user);</code></pre><h2>DESCRIPTION</h2>
<p>These functions allow an application to manipulate the fields of a security context string without requiring it to know the format of the string.</p>
<p><b>context_new</b>() returns a new context initialized to a context string.</p>
<p><b>context_str</b>() returns a pointer to the string value of the <b>context_t</b>, valid until the next call to <b>context_str</b>() or <b>context_free</b>() for the same <b>context_t*</b>.</p>
<p><b>context_free</b>() frees the storage used by a context.</p>
<p><b>context_type_get</b>(), <b>context_range_get</b>(), <b>context_role_get</b>(), <b>context_user_get</b>() get a pointer to the string value of a context component.</p>
<p><b>Note:</b> Values returned by the get functions are only valid until the next call to a set function or <b>context_free</b>() for the same <b>context_t</b> structure.</p>
<p><b>context_type_set</b>(), <b>context_range_set</b>(), <b>context_role_set</b>(), <b>context_user_set</b>() set a context component.</p> <h2>RETURN VALUE</h2>
<p>On failure <b>context_*_set</b>() functions return non-zero on failure and 0 on success.</p>
<p>The other functions return NULL on failure and non-NULL on success.</p>
<p>On failure <i>errno</i> is set appropriately.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-selinux/">selinux</a></b>(8)</p>
