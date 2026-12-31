---

title: "keyctl(3)"
name: "keyctl"
section: "3"
letter: "k"
url: "/docs/linux/man/3-keyctl/"
description: "keyctl_*() – key management function wrappers"
---

<p>keyctl_*() – key management function wrappers</p> <h2>DESCRIPTION</h2>
<p>The <b>keyctl</b>() system call is a multiplexor for a number of key management functions. These should be called via the wrappers in the libkeyutils library.</p>
<p>The functions can be compiled in by including the <b>keyutils</b> header file:</p>
 <pre><b>#include &lt;keyutils.h&gt;</b></pre> <pre>and then telling the linker it should link in the library:

</pre> <pre><b>-lkeyutils</b></pre> <h2>KEYCTL FUNCTIONS</h2>
<p><b>keyctl_assume_authority</b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_chown/">keyctl_chown</a></b>(3) <br/> <b>keyctl_capabilities</b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_clear/">keyctl_clear</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_describe/">keyctl_describe</a></b>(3) <br/> <b>keyctl_describe_alloc</b>(3) <br/> <b>keyctl_dh_compute</b>(3) <br/> <b>keyctl_dh_compute_alloc</b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_get_keyring_id/">keyctl_get_keyring_ID</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_get_persistent/">keyctl_get_persistent</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_get_security/">keyctl_get_security</a></b>(3) <br/> <b>keyctl_get_security_alloc</b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_instantiate/">keyctl_instantiate</a></b>(3) <br/> <b>keyctl_instantiate_iov</b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_invalidate/">keyctl_invalidate</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_join_session_keyring/">keyctl_join_session_keyring</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_link/">keyctl_link</a></b>(3) <br/> <b>keyctl_move</b>(3) <br/> <b>keyctl_negate</b>(3) <br/> <b>keyctl_pkey_decrypt</b>(3) <br/> <b>keyctl_pkey_encrypt</b>(3) <br/> <b>keyctl_pkey_query</b>(3) <br/> <b>keyctl_pkey_sign</b>(3) <br/> <b>keyctl_pkey_verify</b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_read/">keyctl_read</a></b>(3) <br/> <b>keyctl_read_alloc</b>(3) <br/> <b>keyctl_reject</b>(3) <br/> <b>keyctl_restrict_keyring</b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_revoke/">keyctl_revoke</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_search/">keyctl_search</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_session_to_parent/">keyctl_session_to_parent</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_set_reqkey_keyring/">keyctl_set_reqkey_keyring</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_set_timeout/">keyctl_set_timeout</a></b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_setperm/">keyctl_setperm</a></b>(3) <br/> <b>keyctl_unlink</b>(3) <br/> <b><a href="/docs/linux/man/3-keyctl_update/">keyctl_update</a></b>(3) <br/> <b>keyctl_watch_key</b>(3)</p> <h2>UTILITY FUNCTIONS</h2>
<p><b><a href="/docs/linux/man/3-find_key_by_type_and_name/">find_key_by_type_and_name</a></b>(3) <br/> <b><a href="/docs/linux/man/3-recursive_key_scan/">recursive_key_scan</a></b>(3) <br/> <b>recursive_session_key_scan</b>(3)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-keyctl/">keyctl</a></b>(1), <b><a href="/docs/linux/man/2-add_key/">add_key</a></b>(2), <b><a href="/docs/linux/man/2-keyctl/">keyctl</a></b>(2), <b><a href="/docs/linux/man/2-request_key/">request_key</a></b>(2), <b><a href="/docs/linux/man/7-keyrings/">keyrings</a></b>(7), <b><a href="/docs/linux/man/7-keyutils/">keyutils</a></b>(7)</p>
