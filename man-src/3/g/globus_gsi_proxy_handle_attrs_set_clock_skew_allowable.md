---

title: "globus_gsi_proxy_handle_attrs_set_clock_skew_allowable(3)"
name: "globus_gsi_proxy_handle_attrs_set_clock_skew_allowable"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_gsi_proxy_handle_attrs_set_clock_skew_allowable/"
description: "globus_gsi_proxy_handle_attrs – Handle Attributes"
---

<p>globus_gsi_proxy_handle_attrs – Handle Attributes</p>
<p> <br/> - Handle Attributes.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct globus_l_gsi_proxy_handle_attrs_s * globus_gsi_proxy_handle_attrs_t
Handle Attributes.</code></pre><h3>Functions</h3><p>globus_result_t globus_gsi_proxy_handle_attrs_init (globus_gsi_proxy_handle_attrs_t *handle_attrs) Initialize Attributes. globus_result_t globus_gsi_proxy_handle_attrs_destroy (globus_gsi_proxy_handle_attrs_t handle_attrs) Destroy attributes. globus_result_t globus_gsi_proxy_handle_attrs_set_keybits (globus_gsi_proxy_handle_attrs_t handle_attrs, int bits) Set Key Bits. globus_result_t globus_gsi_proxy_handle_attrs_get_keybits (globus_gsi_proxy_handle_attrs_t handle_attrs, int *bits) Get Key Bits. globus_result_t globus_gsi_proxy_handle_attrs_set_init_prime (globus_gsi_proxy_handle_attrs_t handle_attrs, int prime) Set Initial Prime Number. globus_result_t globus_gsi_proxy_handle_attrs_get_init_prime (globus_gsi_proxy_handle_attrs_t handle_attrs, int *prime) Get Initial Prime Number. globus_result_t globus_gsi_proxy_handle_attrs_set_signing_algorithm (globus_gsi_proxy_handle_attrs_t handle_attrs, const EVP_MD *algorithm) Set Signing Algorithm. globus_result_t globus_gsi_proxy_handle_attrs_get_signing_algorithm (globus_gsi_proxy_handle_attrs_t handle_attrs, const EVP_MD **algorithm) Get Signing Algorithm. globus_result_t globus_gsi_proxy_handle_attrs_set_clock_skew_allowable (globus_gsi_proxy_handle_attrs_t handle_attrs, int skew) Set Clock Skew Allowable. globus_result_t globus_gsi_proxy_handle_attrs_get_clock_skew_allowable (globus_gsi_proxy_handle_attrs_t handle_attrs, int *skew) Get Clock Skew Allowable. globus_result_t globus_gsi_proxy_handle_attrs_get_key_gen_callback (globus_gsi_proxy_handle_attrs_t handle_attrs, void(**callback)(int, int, void *)) Get Key Gen Callback. globus_result_t globus_gsi_proxy_handle_attrs_set_key_gen_callback (globus_gsi_proxy_handle_attrs_t handle_attrs, void(*callback)(int, int, void *)) Set Key Gen Callback. globus_result_t globus_gsi_proxy_handle_attrs_copy (globus_gsi_proxy_handle_attrs_t a, globus_gsi_proxy_handle_attrs_t *b) Copy Attributes.</p><h2>Detailed Description</h2>
<p>Handle Attributes.</p>
<p>Handle attributes are used to control additional features of the GSI Proxy handle. These features are operation independent.</p>

<p>Currently there are no attributes.</p>

<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_t</b></p> <h2>Typedef Documentation</h2> <h3>typedef struct globus_l_gsi_proxy_handle_attrs_s* <b>globus_gsi_proxy_handle_attrs_t</b></h3>
<p>Handle Attributes. A GSI Proxy handle attributes type is used to associate immutable parameter values with a <b>Handle Management</b> handle. A handle attributes object should be created with immutable parameters and then passed to the proxy handle init function <b>globus_gsi_proxy_handle_init()</b>.</p>

<p><b>See also</b></p>
<p><b>Handle Management</b></p> <h2>Function Documentation</h2> <h3>globus_result_t globus_gsi_proxy_handle_attrs_copy (<b>globus_gsi_proxy_handle_attrs_t</b> a, <b>globus_gsi_proxy_handle_attrs_t</b> * b)</h3>
<p>Copy Attributes. Make a copy of GSI Proxy handle attributes</p>

<p><b>Parameters</b></p>
<p><i>a</i> The handle attributes to copy
<br/>
<i>b</i> The copy</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_destroy (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs)</h3>
<p>Destroy attributes. Destroy the GSI Proxy handle attributes</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The handle attributes to be destroyed.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_attrs_init()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_get_clock_skew_allowable (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, int * skew)</h3>
<p>Get Clock Skew Allowable. Get the allowable clock skew for the proxy certificate</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The handle_attrs to get the clock skew from
<br/>
<i>skew</i> The allowable clock skew (in seconds) to get from the proxy certificate request. This value gets set by the function, so it needs to be a pointer.</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle_attrs is valid, otherwise an error is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_get_init_prime (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, int * prime)</h3>
<p>Get Initial Prime Number. Get the initial prime number used for generating the public key pair in the RSA algorithm</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The attributes to get the initial prime number from
<br/>
<i>prime</i> The initial prime number taken from the attributes</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_get_key_gen_callback (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, void(** callback )(int, int, void *))</h3>
<p>Get Key Gen Callback. Get the public/private key generation callback that provides status during the generation of the keys</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The handle_attrs to get the callback from
<br/>
<i>callback</i> The callback from the handle attributes</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle_attrs is valid, otherwise an error is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_get_keybits (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, int * bits)</h3>
<p>Get Key Bits. Gets the length of the public key pair used by the proxy certificate</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> the attributes to get the key length from
<br/>
<i>bits</i> the length of the key pair in bits</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_get_signing_algorithm (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, const EVP_MD ** algorithm)</h3>
<p>Get Signing Algorithm. Gets the Signing Algorithm to used to sign the certificate request. In most cases, the signing party will ignore this value, and sign with an algorithm of its choice.</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The proxy handle_attrs to get the signing algorithm of
<br/>
<i>algorithm</i> Parameter used to return the signing algorithm used</p>
<p><b>Returns</b></p>
<p>Returns GLOBUS_SUCCESS if the handle is valid, otherwise an error object is returned.</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_init (<b>globus_gsi_proxy_handle_attrs_t</b> * handle_attrs)</h3>
<p>Initialize Attributes. Initialize GSI Proxy Handle Attributes.</p>

<p>Initialize proxy handle attributes, which can (and should) be associated with a proxy handle. For most purposes, these attributes should primarily be used by the proxy handle.</p>

<p>Currently, no attribute values are initialized.</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The handle attributes structure to be initialized</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS unless an error occurred, in which case, a globus error object ID is returned</p>
<p><b>See also</b></p>
<p><b>globus_gsi_proxy_handle_attrs_destroy()</b></p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_set_clock_skew_allowable (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, int skew)</h3>
<p>Set Clock Skew Allowable. Sets the clock skew in minutes of the proxy cert request so that time differences between hosts won't cause problems. This value defaults to 5 minutes.</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> the handle_attrs containing the clock skew to be set
<br/>
<i>skew</i> the amount to skew by (in seconds)</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle_attrs is valid - otherwise an error is returned.</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_set_init_prime (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, int prime)</h3>
<p>Set Initial Prime Number. Set the initial prime number used for generating public key pairs in the RSA algorithm</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The attributes to set
<br/>
<i>prime</i> The prime number to set it to This value needs to be a prime number</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_set_key_gen_callback (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, void(* callback )(int, int, void *))</h3>
<p>Set Key Gen Callback. Set the public/private key generation callback that provides status during the generation of the keys</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The handle_attrs to get the callback from
<br/>
<i>callback</i> The callback from the handle attributes</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS if the handle_attrs is valid, otherwise an error is returned</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_set_keybits (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, int bits)</h3>
<p>Set Key Bits. Set the length of the public key pair used by the proxy certificate</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> the attributes to set
<br/>
<i>bits</i> the length to set it to (usually 1024)</p>
<p><b>Returns</b></p>
<p>GLOBUS_SUCCESS</p> <h3>globus_result_t globus_gsi_proxy_handle_attrs_set_signing_algorithm (<b>globus_gsi_proxy_handle_attrs_t</b> handle_attrs, const EVP_MD * algorithm)</h3>
<p>Set Signing Algorithm. Sets the Signing Algorithm to be used to sign the certificate request. In most cases, the signing party will ignore this value, and sign with an algorithm of its choice.</p>

<p><b>Parameters</b></p>
<p><i>handle_attrs</i> The proxy handle to set the signing algorithm of
<br/>
<i>algorithm</i> The signing algorithm to set</p>
<p><b>Returns</b></p>
<p>Returns GLOBUS_SUCCESS if the handle is valid, otherwise an error object is returned.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_gsi_proxy_core from the source code.</p>
