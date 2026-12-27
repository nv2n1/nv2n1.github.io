---
title: "mongoc_oidc_credential_t(3)"
name: "mongoc_oidc_credential_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_oidc_credential_t/"
description: "mongoc_oidc_credential_t – Represents the return value of a mongoc_oidc_callback_fn_t."
---

<pre><code>typedef struct _mongoc_oidc_credential_t mongoc_oidc_credential_t;</code></pre><p>Represents the return value of a mongoc_oidc_callback_fn_t.</p><p>The value will be returned by the mongoc_oidc_callback_fn_t stored in an mongoc_oidc_callback_t object when it is invoked by an associated mongoc_client_t or mongoc_client_pool_t object.</p><h2>RETURN VALUES</h2>
<p>The list of currently supported return values are:</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Value</td> <td style="border-right-style: solid;">Versions</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>access_token</b></td> <td style="border-right-style: solid;">1</td> <td>The OIDC access token.</td> </tr> <tr> <td style="border-right-style: solid;"><b>expires_in</b></td> <td style="border-right-style: solid;">1</td> <td>An optional expiration duration (in milliseconds).</td> </tr>
</table>
<p>The &quot;Version&quot; column indicates the OIDC callback API versions for which the parameter is applicable.</p> <h3>Access Token</h3>
<p>An OIDC access token (a signed JWT token).</p>
<p><b>Warning:</b></p> <p><b>access_token</b> is NOT directly validated by the driver.</p><h3>Expiry Duration</h3>
<p>An optional expiry duration (in milliseconds) for the access token.</p>
<p><b>Important:</b></p> <p>An unset value is interpreted as an infinite expiry duration.</p><p><b>See also:</b></p> <ul> <li>mongoc_oidc_callback_t</li> <li>mongoc_oidc_callback_fn_t</li>
</ul>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
