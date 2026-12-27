---
title: "mongoc_oidc_callback_params_t(3)"
name: "mongoc_oidc_callback_params_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_callback_params_t/"
description: "mongoc_oidc_callback_params_t – Represents the in/out parameters of a mongoc_oidc_callback_t."
---

<pre><code>typedef struct _mongoc_oidc_callback_params_t mongoc_oidc_callback_params_t;</code></pre><p>Represents the in/out parameters of a mongoc_oidc_callback_t.</p><p>The parameters will be passed to the mongoc_oidc_callback_fn_t stored in an mongoc_oidc_callback_t object when it is invoked by an mongoc_client_t or mongoc_client_pool_t object.</p><h2>PARAMETERS</h2>
<p>The list of currently supported parameters are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Parameter</td> <td style="border-right-style: solid;">Versions</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>version</b></td> <td style="border-right-style: solid;">1</td> <td>The current OIDC callback API version number.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>user_data</b></td> <td style="border-right-style: solid;">1</td> <td>A pointer to data provided by the user.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>timeout</b></td> <td style="border-right-style: solid;">1</td> <td>The timestamp after which the callback function must report a timeout.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>username</b></td> <td style="border-right-style: solid;">1</td> <td>The username specified by the URI of the associated client object.</td> </tr> <tr> <td style="border-right-style: solid;"><b>cancel_with_timeout</b></td> <td style="border-right-style: solid;">1</td> <td>An out parameter indicating cancellation of the callback function due to a timeout instead of an error.</td> </tr>
</table>
<p>The &quot;Version&quot; column indicates the OIDC callback API versions for which the parameter is applicable.</p> <h3>Version</h3>
<p>The <b>version</b> parameter is used to communicate backward compatible changes to the OIDC callback API (i.e. the addition of a new parameter).</p>
<p>This parameter may be used to detect when existing usage of mongoc_oidc_callback_t or a relevant callback function may need to be reviewed.</p>
<p>For example, users may add the following check to their callback function:</p> 
<pre>mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params)
{
   // A runtime message that new features are available in the OIDC Callback API.
   if (mongoc_oidc_callback_params_get_version (params) &gt; 1) {
      printf (&quot;OIDC Callback API has been updated to a new version!&quot;);
   }
   // ...
}
</pre>
<h3>User Data</h3>
<p>The <b>user_data</b> parameter may be used to pass additional arguments to the callback function or to return additional values out of the callback function.</p>
<p>This parameter must be set in advance via mongoc_oidc_callback_set_user_data() before the mongoc_oidc_callback_t object is associated with a mongoc_client_t or mongoc_client_pool_t object.</p>
<p><b>Warning:</b></p> <p>The lifetime of the object pointed to by <b>user_data</b> is managed the user, not by mongoc_oidc_callback_t!</p>
<pre>typedef struct {
   int counter;
   const char *error_message;
} user_data_t;
mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params)
{
   user_data_t *user_data = (user_data_t *) mongoc_oidc_callback_params_get_user_data (params);
   user_data-&gt;counter += 1;
   // ...
   if (/* ... */) {
      user_data-&gt;error_message = &quot;OIDC callback failed due to ...&quot;;
      return NULL;
   }
   // ...
}
void
example (void)
{
   mongoc_client_t *client = /* ... */;
   bson_error_t error;
   {
      user_data_t *user_data = malloc (sizeof (*user_data));
      *user_data = (user_data_t){.counter = 0, .error_message = NULL};
      mongoc_oidc_callback_t *callback = mongoc_oidc_callback_new_with_user_data (&amp;example_callback_fn, (void *) user_data);
      BSON_ASSERT (mongoc_client_set_oidc_callback (client, callback));
      mongoc_oidc_callback_destroy (callback);
   }
   // ... client operations ...
   {
      const mongoc_oidc_callback_t *callback = mongoc_client_get_oidc_callback (client);
      user_data_t *user_data = (user_data_t *) mongoc_oidc_callback_get_user_data (callback);
      if (error.code != 0) {
         printf (&quot;client error message: %s\n&quot;, error.message);
      }
      if (user_data-&gt;error_message) {
         printf (&quot;custom error message: %s\n&quot;, user_data-&gt;error_message);
      }
      printf (&quot;The callback function was invoked %d times!&quot;, user_data-&gt;counter);
      free (user_data);
   }
   mongoc_client_destroy (client);
}
</pre>
<h3>Timeout</h3>
<p>The <b>timeout</b> parameter is used to determine when the callback function should report cancellation due to a timeout.</p>
<p>When <b>System Clock</b> &lt;https://www.mongoc.org/libbson/current/bson_get_monotonic_time.html&gt; is greater than <b>timeout</b>, the callback function must invoke mongoc_oidc_callback_params_cancel_with_timeout() and return <b>NULL</b>.</p> <h3>Username</h3>
<p>The <b>username</b> parameter is the value of the username component of the URI of the associated mongoc_client_t or mongoc_client_pool_t object from which the callback function is invoked.</p> <h3>Cancel With Timeout</h3>
<p>The <b>cancel_with_timeout</b> out parameter indicates cancellation of the callback function due to a timeout instead of an error.</p>
<p><b>Important:</b></p> <p>The callback function MUST return <b>NULL</b>, otherwise the invocation will be interpreted as a success even when <b>cancel_with_timeout</b> is set.</p>
<pre>mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params) {
   const int64_t *timeout = mongoc_oidc_callback_params_get_timeout (params);
   // NULL means &quot;infinite&quot; timeout.
   if (timeout &amp;&amp; bson_get_monotonic_time () &gt; *timeout) {
      return mongoc_oidc_callback_params_cancel_with_timeout (params);
   }
   // ...
}
</pre>
<h3>Error Handling</h3>
<p>A <b>NULL</b> return value (without setting <b>cancel_with_timeout</b>) indicates failure to provide an access token due to an error.</p>
<p><b>Important:</b></p> <p>The callback function MUST return <b>NULL</b>, otherwise the invocation will be interpreted as a success.</p>
<pre>mongoc_oidc_credential_t *
example_callback_fn (mongoc_oidc_callback_params_t *params) {
   // ...
   if (/* ... */) {
      // The OIDC callback function could not provide an access token due to an error.
      return NULL;
   }
   // ...
}
</pre>
<p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_fn_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
