---
title: "mongoc_auto_encryption_opts_set_kms_credential_provider_callback(3)"
name: "mongoc_auto_encryption_opts_set_kms_credential_provider_callback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_auto_encryption_opts_set_kms_credential_provider_callback/"
description: "Added in version 1.23.0."
---

<p>Added in version 1.23.0.</p>
 <h2>SYNOPSIS</h2>
<pre><code>void
mongoc_auto_encryption_opts_set_kms_credential_provider_callback(
  mongoc_auto_encryption_opts_t *opts,
  mongoc_kms_credentials_provider_callback_fn fn,
  void *userdata);</code></pre><p>Set the user-provided callback to provide KMS credentials on-demand when they are needed.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b> - The options object to update.</li> <li><b>fn</b> - The provider callback to set on the options object. May be <b>NULL</b> to clear the callback. Refer to: <b>mongoc_kms_credentials_provider_callback_fn</b></li> <li><b>userdata</b> - An arbitrary pointer that will be passed along to the callback function when it is called by libmongoc.</li>
</ul><p><b>See also:</b></p> <p>mongoc_client_encryption_opts_set_kms_credential_provider_callback ()</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
