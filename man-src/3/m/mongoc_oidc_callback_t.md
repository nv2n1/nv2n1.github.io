---
title: "mongoc_oidc_callback_t(3)"
name: "mongoc_oidc_callback_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_t/"
description: "mongoc_oidc_callback_t represents a user-defined callback function mongoc_oidc_callback_fn_t that returns an OIDC access token."
---

<pre><code>typedef struct _mongoc_oidc_callback_t mongoc_oidc_callback_t;</code></pre><p>mongoc_oidc_callback_t represents a user-defined callback function mongoc_oidc_callback_fn_t that returns an OIDC access token.</p><p>The callback may be used to integrate with OIDC providers that are not supported by the built-in provider integrations (Authentication Mechanism Properties).</p><h2>LIFECYCLE</h2>
<p>The function and optional user data stored by mongoc_oidc_callback_t must outlive any associated client or client pool object which may invoke the stored callback function.</p> <h2>THREAD SAFETY</h2>
<p>The callback function stored by a mongoc_oidc_callback_t object will be invoked by at most one thread at a time for an associated mongoc_client_t or mongoc_client_pool_t object:</p> 
<pre>static mongoc_oidc_credential_t *
single_thread_only (mongoc_oidc_callback_params_t *params)
{
   // This function does not need to support invocation by more than thread at a time.
   // ...
}
void
with_single_client (void)
{
   mongoc_client_t *client = /* ... */;
   {
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new (&amp;single_thread_only);
      BSON_ASSERT (mongoc_client_set_oidc_callback (client, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   // ... client operations ...
   mongoc_client_destroy (client);
}
void
with_single_pool (void)
{
   mongoc_client_pool_t *pool = /* ... */;
   {
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new (&amp;single_thread_only);
      BSON_ASSERT (mongoc_client_pool_set_oidc_callback (pool, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   // ... client pool operations ...
   mongoc_client_pool_destroy (pool);
}
</pre>
<p>If the callback is associated with more than one mongoc_client_t object (in multiple threads), or with more than one mongoc_client_pool_t object (even in a single thread), the callback function MUST support invocation by more than one thread at a time:</p> 
<pre>static mongoc_oidc_credential_t *
many_threads_possible (mongoc_oidc_callback_params_t *params)
{
   // This function MUST support invocation by more than one thread at a time.
   // ...
}
void
with_many_clients (void)
{
   mongoc_client_t *client_a = /* ... */;
   mongoc_client_t *client_b = /* ... */;
   {
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new (&amp;many_threads_possible);
      BSON_ASSERT (mongoc_client_set_oidc_callback (client_a, callback));
      BSON_ASSERT (mongoc_client_set_oidc_callback (client_b, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   pthread_t thread_a;
   pthread_t thread_b;
   if (pthread_create (&amp;thread_a, NULL, /* thread_a_fn */, client_a) != 0) { /* ... */ }
   if (pthread_create (&amp;thread_b, NULL, /* thread_b_fn */, client_b) != 0) { /* ... */ }
   // ... client operations using multiple threads ...
   if (pthread_join (&amp;thread_a, NULL) != 0) { /* ... */ }
   if (pthread_join (&amp;thread_b, NULL) != 0) { /* ... */ }
   mongoc_client_destroy (client_a);
   mongoc_client_destroy (client_b);
}
void
with_many_pools (void)
{
   mongoc_client_pool_t *pool_a = /* ... */;
   mongoc_client_pool_t *pool_b = /* ... */;
   {
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new (&amp;many_threads_possible);
      BSON_ASSERT (mongoc_client_pool_set_oidc_callback (pool_a, callback));
      BSON_ASSERT (mongoc_client_pool_set_oidc_callback (pool_b, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   // ... client operations using multiple client pools ...
   mongoc_client_pool_destroy (pool_a);
   mongoc_client_pool_destroy (pool_b);
}
</pre>
<p><b>See also:</b></p> <ul> <li>mongoc_client_t</li> <li>mongoc_client_pool_t</li> <li>mongoc_oidc_callback_fn_t</li> <li>mongoc_oidc_callback_params_t</li> <li>mongoc_oidc_credential_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
