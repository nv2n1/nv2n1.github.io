---
title: "pkcs11sign.cnf(5)"
name: "pkcs11sign-cnf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pkcs11sign-cnf/"
description: "pkcs11sign.cnf – Configuration for OpenSSL PKCS#11 sign provider module"
---

<p>pkcs11sign.cnf – Configuration for OpenSSL PKCS#11 sign provider module</p> <h2>DESCRIPTION</h2>
<p>The pkcs11-sign-provider implements the OpenSSL 3.0 provider interface and provides cryptographic operation on asymmetric key material, available in PKCS#11 infrastructure (e.g. opencryptoki). For more information see pkcs11sign(7).</p> <h2>CONFIGURATION</h2> <h3>OpenSSL Configuration</h3>
<p>The pkcs11-sign-provider can be configured application-specific or system-wide. In both cases, the configuration file need to define and reference a section for the pkcs11-sign-provider, following the OpenSSL configuration syntax (config(5)).</p>
<p>The pkcs11-sign-provider section specifies the shared library of the provider itself (mandatory), the shared library of the Cryptoki implementation (mandatory) and initialization parameters for the Cryptoki implementation (optional). It is also possible to specify a forward provider. If no forward provider is specified, the OpenSSL built-in default-provider is selected.</p>
<p>The pkcs11-sign-provider must also be preferred in the algorithm-properties, so that all requests are directed to the pkcs11-sign-provider. This can either be done in the application or in the configuration file (recommended).</p> <h3>Provider Section</h3>
<p>A provider section in the OpenSSL configuration define generic parameters, as well as provider-specific parameters. Each provider section can be references in a providers sections. The pkcs11-sign-provider requires at least the generic provider section parameters <i>module</i>, <i>identity</i>, and <i>activate</i>. For more details about the generic provider parameters, see config(5).</p>
<dl> 
<dt><b>module</b> (mandatory)</dt> 
<dd>This parameter takes a path to the provider shared object file. For the pkcs11-sign-provider, use the path to the installation location of <i>pkcs11sign.so</i> (provider shared object).</dd> 
<dt><b>identity</b> (optional)</dt> 
<dd>This parameter specifies an alias name for the provider and overrides the provider name in the providers section. It is recommended to use the same name as in the providers.</dd> 
<dt><b>activate</b> (optional)</dt> 
<dd>If present, this parameter activates the provider section.</dd>
</dl>
<p>The pkcs11-sign-provider defines the provider specific parameters <i>pkcs11sign-module-path</i>, <i>pkcs11sign-module-init-args</i>, and <i>pkcs11sign-forward</i>.</p>
<dl> 
<dt><b>pkcs11sign-module-path</b> (mandatory)</dt> 
<dd>This parameter takes the path to the shared object file of a PKCS#11 Cryptoki module implementation. The provider can be used with PKCS#11 Cryptoki modules, implementing the PKCS#11 standard version 3.0 (or compatible).</dd> 
<dt><b>pkcs11sign-forward</b> (optional)</dt> 
<dd>The pkcs11sign-forward parameter takes the name of a provider, to which all operations are forwarded, which are not handled by the pkcs11-sign-provider itself, e.g. key derivation for ECDHE. If this parameter is not specified in the provider section, the pkcs11-sign-provider will use the built-in OpenSSL default provider as forward.</dd>
<dd>The syntax for this parameter is &quot;provider=&lt;name_of_forward_provider&gt;&quot;. See the configuration example for more details.</dd></dl>
<dl> 
<dt><b>pkcs11sign-module-init-args</b> (optional, not PKCS#11-3.0 conform)</dt> 
<dd>The pkcs11sign-module-init-args takes a parameter string whose reference is passed to the Cryptoki module as <i>pReserved</i> in <i>CK_C_INITIALIZE_ARGS</i> during initialization.</dd>
<dd>Note: The PKCS#11 standard v3.0 specifies that the initialization of a Cryptoki module fails if <i>pReserved</i> is not a NULL_PTR. This parameter will only work with Cryptoki modules (e.g. libnss) which do not implement this strict behavior. A Cryptoki module, which strictly implements the PKCS#11 standard v3.0 will fail on <i>C_Initialize()</i> with <i>CKR_ARGUMENTS_BAD</i> if this parameter is set.</dd></dl> <h3>EVP Configuration (alg_section)</h3>
<p>This section configures the algorithm-properties for the EVP API. The pkcs11-sign-provider should be set as the preferred provider for all EVP algorithms by adding the expression &quot;?provider=pkcs11sign&quot; to the <i>default_properties</i>.</p> <h3>Configuration example</h3>
<p>This example shows a pkcs11-sign-provider configuration for opencryptoki. <br/>
</p>
<pre>openssl_conf = openssl_init
[openssl_init]
providers = provider_sect
alg_section = evp_properties
[provider_sect]
default = default_sect
base = base_sect
pkcs11sign = pkcs11sign_sect
[evp_properties]
default_properties = ?provider=pkcs11sign
[pkcs11sign_sect]
module = /path/to/pkcs11sign.so
identity = pkcs11sign
pkcs11sign-module-path = /path/to/libopencryptoki.so.0
pkcs11sign-forward = provider=default
activate = 1
</pre><h2>ENVIRONMENT</h2>
<p>The pkcs11-sign-provider allows to generate a detailed log-file. The log-file generation can be enabled by setting the environment variable <i>PKCS11SIGN_DEBUG</i> and <i>PKCS11SIGN_DEBUG_LEVEL</i>. The internal logging is disabled, until the environment variables are set.</p>
<dl> 
<dt><b>PKCS11SIGN_DEBUG</b></dt> 
<dd>This variable specifies the path to the log-file. If specified, it will enable the logging. The pkcs11-sign-provider will override an existing file in this location.</dd> 
<dt><b>PKCS11SIGN_DEBUG_LEVEL</b></dt> 
<dd>This variable specifies the debugging level. Supported values are <i>error</i> (0), <i>warning</i> (1), <i>info</i> (2), and <i>debug</i> (3).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>config</b>(5), <b>pkcs11sign</b>(7)</p> <h2>Copyright</h2>
<p>Copyright © International Business Machines Corp. 2022, 2023</p>
