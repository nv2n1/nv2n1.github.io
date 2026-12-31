---

title: "auparse_interpret_field(3)"
name: "auparse_interpret_field"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auparse_interpret_field/"
description: "auparse_interpret_field allows access to the interpreted value in the current field of the current record in the current event."
---

<pre>auparse_interpret_field, auparse_interpret_realpath,auparse_interpret_sock_family,auparse_interpret_sock_port,auparse_interpret_sock_address - get current field's interpreted value</pre> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;auparse.h&gt;
const char *auparse_interpret_field(const auparse_state_t *au);
const char *auparse_interpret_realpath(const auparse_state_t *au);
const char *auparse_interpret_sock_family(auparse_state_t *au);
const char *auparse_interpret_sock_port(auparse_state_t *au);
const char *auparse_interpret_sock_address(const auparse_state_t *au);</code></pre><h2>DESCRIPTION</h2>
<p><b>auparse_interpret_field</b> allows access to the interpreted value in the current field of the current record in the current event. The returned string is escaped using the chosen method. The returned value will be destroyed if you call this function again. If you need to interpret another field and keep this value, you will have to copy it for later use.</p>
<p>Examples of things that could be interpreted are: uid, gid, syscall numbers, exit codes, file paths, socket addresses, permissions, modes, and capabilities. There are likely to be more in the future. If a value cannot be interpreted, its original value is returned.</p>
<p><b>auparse_interpret_realpath</b> is like auparse_interpret_field except that it will call realpath on the results of gluing the cwd and file together. This also implies that it only valid to be called for the file name given in a PATH record.</p>
<p><b>auparse_interpret_sock_family</b> will only return the socket family portion of a socket address.</p>
<p><b>auparse_interpret_sock_port</b> will only return the port portion of a socket address. Not all socket families have a port. If that is the case, you will get a NULL value in which case your best option is to use the normal interpretation function.</p>
<p><b>auparse_interpret_sock_address</b> will only return the address portion of a socket address. Not all socket families have an ip address. If that is the case, you will get a NULL value in which case your best option is to use the normal interpretation function.</p>
 <h2>RETURN VALUE</h2>
<p>Returns NULL if there is an error otherwise a pointer to the interpreted value.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-auparse_get_field_int/">auparse_get_field_int</a></b>(3), <b><a href="/docs/linux/man/3-auparse_get_field_str/">auparse_get_field_str</a></b>(3), <b><a href="/docs/linux/man/3-auparse_set_escape_mode/">auparse_set_escape_mode</a></b>(3).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
