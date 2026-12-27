---
title: "mongoc_client_encryption_opts_set_kms_credential_provider_callback(3)"
name: "mongoc_client_encryption_opts_set_kms_credential_provider_callback"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_opts_set_kms_credential_provider_callback/"
description: "Added in version 1.23.0."
---

<p>Added in version 1.23.0.</p>
 <h2>SYNOPSIS</h2>
<pre><code>void
mongoc_client_encryption_opts_set_kms_credential_provider_callback (
  mongoc_client_encryption_opts_t *opts,
  mongoc_kms_credentials_provider_callback_fn fn,
  void *userdata);</code></pre><p>Set the user-provided callback to provide KMS credentials on-demand when they are needed.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b> - The options object to update.</li> <li><b>fn</b> - The provider callback to set on the options object. May be <b>NULL</b> to clear the callback. Refer to: <b>mongoc_kms_credentials_provider_callback_fn</b></li> <li><b>userdata</b> - An arbitrary pointer that will be passed along to the callback function when it is called by libmongoc.</li>
</ul><p><b>See also:</b></p> <p>mongoc_auto_encryption_opts_set_kms_credential_provider_callback()</p><p>Related:</p> <dl> 
<dt><b>type mongoc_kms_credentials_provider_callback_fn</b></dt> 

</dl> 
<pre>typedef
bool (*mongoc_kms_credentials_provider_callback_fn) (void *userdata,
                                                     const bson_t *params,
                                                     bson_t *out,
                                                     bson_error_t *error);
</pre>
<p>The type of a callback function for providing KMS providers data on-demand.</p> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>userdata</b> - The same userdata pointer provided to the <b>userdata</b> parameter when the callback was set.</li> <li><b>params</b> - Parameters for the requested KMS credentials. Currently empty.</li> <li><b>out</b> - The output <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; in which to write the new KMS providers. When passed to the callback, this already points to an empty BSON document which must be populated.</li> <li><b>error</b> - An output parameter for indicating any errors that might occur while generating the KMS credentials.</li>
</ul>
<dl> 
<dt><b>Return value</b></dt> 
<dd>Must return <b>true</b> on success, <b>false</b> on failure.</dd>
</dl>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
