---
title: "OSSL_ERR_STATE_save_to_mark(3)"
name: "ossl_err_state_save_to_mark"
section: "3"
letter: "o"
url: "/docs/linux/man/3-ossl_err_state_save_to_mark/"
description: "OSSL_ERR_STATE_new, OSSL_ERR_STATE_save, OSSL_ERR_STATE_save_to_mark, OSSL_ERR_STATE_restore, OSSL_ERR_STATE_free – saving and restoring error state"
---

<p>OSSL_ERR_STATE_new, OSSL_ERR_STATE_save, OSSL_ERR_STATE_save_to_mark, OSSL_ERR_STATE_restore, OSSL_ERR_STATE_free – saving and restoring error state</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/err.h&gt;
 ERR_STATE *OSSL_ERR_STATE_new(void);
 void OSSL_ERR_STATE_save(ERR_STATE *es);
 void OSSL_ERR_STATE_save_to_mark(ERR_STATE *es);
 void OSSL_ERR_STATE_restore(const ERR_STATE *es);
 void OSSL_ERR_STATE_free(ERR_STATE *es);</code></pre><h2>DESCRIPTION</h2>
<p>These functions save and restore the error state from the thread local error state to a preallocated error state structure.</p>
<p><b>OSSL_ERR_STATE_new()</b> allocates an empty error state structure to be used when saving and restoring thread error state.</p>
<p><b>OSSL_ERR_STATE_save()</b> saves the thread error state to <i>es</i>. It subsequently clears the thread error state. Any previously saved state in <i>es</i> is cleared prior to saving the new state.</p>
<p><b>OSSL_ERR_STATE_save_to_mark()</b> is similar to <b>OSSL_ERR_STATE_save()</b> but only saves ERR entries up to the most recent mark on the ERR stack. These entries are moved to <i>es</i> and removed from the thread error state. However, the most recent marked ERR and any ERR state before it remains part of the thread error state and is not moved to the ERR_STATE. The mark is not cleared and must be cleared explicitly after a call to this function using <b>ERR_pop_to_mark</b>(3) or <b>ERR_clear_last_mark</b>(3). (Since a call to <b>OSSL_ERR_STATE_save_to_mark()</b> leaves the marked ERR as the top error, either of these functions will have the same effect.) If there is no marked ERR in the thread local error state, all ERR entries are copied and the effect is the same as for a call to <b>OSSL_ERR_STATE_save()</b>.</p>
<p><b>OSSL_ERR_STATE_restore()</b> adds all the error entries from the saved state <i>es</i> to the thread error state. Existing entries in the thread error state are not affected if there is enough space for all the added entries. Any allocated data in the saved error entries is duplicated on adding to the thread state.</p>
<p><b>OSSL_ERR_STATE_free()</b> frees the saved error state <i>es</i>. If the argument is NULL, nothing is done.</p> <h2>RETURN VALUES</h2>
<p><b>OSSL_ERR_STATE_new()</b> returns a pointer to the allocated ERR_STATE structure or NULL on error.</p>
<p><b>OSSL_ERR_STATE_save()</b>, <b>OSSL_ERR_STATE_save_to_mark()</b>, <b>OSSL_ERR_STATE_restore()</b>, <b>OSSL_ERR_STATE_free()</b> do not return any values.</p> <h2>NOTES</h2>
<p><b>OSSL_ERR_STATE_save()</b> and <b>OSSL_ERR_STATE_save_to_mark()</b> cannot fail as it takes over any allocated data from the thread error state.</p>
<p><b>OSSL_ERR_STATE_restore()</b> is a best effort function. The only failure that can happen during its operation is when memory allocation fails. Because it manipulates the thread error state it avoids raising memory errors on such failure. At worst the restored error entries will be missing the auxiliary error data.</p> <h2>SEE ALSO</h2>
<p><b>ERR_raise</b>(3), <b>ERR_get_error</b>(3), <b>ERR_clear_error</b>(3)</p> <h2>HISTORY</h2>
<p>All of these functions were added in OpenSSL 3.2.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2023-2024 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
