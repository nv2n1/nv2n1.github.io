---
title: "p11kmip.conf(5)"
name: "p11kmip-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-p11kmip-conf/"
description: "p11kmip.conf – Configuration file for the p11kmip command."
---

<p>p11kmip.conf – Configuration file for the <b>p11kmip</b> command.</p> <h2>DESCRIPTION</h2>
<p>The <b>p11kmip</b> tool uses the configuration file <b>/etc/opencryptoki/p11kmip.conf</b> to read information about how to connect to a KMIP server and interact with a PKCS #11 token repository.</p>
<p>A custom file path can be set with environment variable <b>P11KMIP_DEFAULT_CONF_FILE</b>. If the environment variable is not set, then the global <b>/etc/opencryptoki/p11kmip.conf</b> config file is read. If this file is unavailable, an error message is displayed.</p> <h2>SYNTAX</h2>
<p>There are two sections in the configuration. Both consist of a title, brackets, and a set of key-value pairs.</p>
<p>The first section configures the connection to the KMIP server. It contains the following keywords: <b>host</b>, <b>tls_client_cert</b>, <b>tls_client_key</b>, <b>wrap_key_format</b>, <b>wrap_key_algorithm</b>, <b>wrap_key_size</b>, <b>wrap_padding_method</b>, <b>wrap_hashing_algorithm</b>.</p>

<p>Example:</p>
<p>kmip { <br/> host = &quot;0.0.0.0:5696&quot; <br/> tls_client_cert = &quot;/tmp/certs/client_certificate_jane_doe.pem&quot; <br/> tls_client_key = &quot;/tmp/certs/client_key_jane_doe.pem&quot;</p>
<p> <br/> wrap_key_format = &quot;PKCS1&quot; <br/> wrap_key_algorithm = &quot;RSA&quot; <br/> wrap_key_size = 2048 <br/> wrap_padding_method = &quot;PKCS1.5&quot; <br/> wrap_hashing_algorithm = &quot;SHA-1&quot; }</p>

<p>The <b>host</b> attribute must be specified in the format &quot;hostname[:port]&quot; when using plain TLS, where &quot;hostname&quot; may be an IPv4 address, IPv6 address, or a symbolical hostname, and &quot;port&quot; may optionally be used to specify a non-standard port number. If &quot;port&quot; is not specified, 5696 is used as the default.</p>
<p>The <b>tls_client_cert</b> attribute must specify the path to a PEM format file containing the client certificate used for TLS authentication to the KMIP server.</p>
<p>The <b>tls_client_key</b> attribute must specify the path to a PEM format file containing the client private key used for TLS authentication to the KMIP server.</p>
<p>The <b>wrap_key_format</b> attribute specifies the format used to transmit the wrapping key, and must be one of &quot;PKCS1&quot;, &quot;PKCS8&quot;, or &quot;TransparentPublicKey&quot;.</p>
<p>The <b>wrap_key_algorithm</b> attribute specifies the algorithm used for key wrapping. Currently only &quot;RSA&quot; is supported.</p>
<p>The <b>wrap_key_size</b> attribute specifies the length of the key used for wrapping. This value must match the length of the actual wrapping and unwrapping key which are provided when the tool is invoked.</p>
<p>The <b>wrap_padding_method</b> attribute specifies padding method used during the key wrap. Currently padding methods &quot;PKCS1.5&quot; and &quot;OAEP&quot; are supported.</p>
<p>The <b>wrap_hashing_algorithm</b> specifies the hashing algorithm used by the padding method. Only the &quot;OAEP&quot; padding method requires a hashing algorithm to be specified. For the &quot;OAEP&quot; padding method, only the &quot;SHA-1&quot; and &quot;SHA-256&quot; hashing algorithms are supported. For all other padding methods this field is ignored, and may be absent.</p>
<p>The second section configures interaction with the PKCS #11 token repository. It contains the following keyword: <b>slot .</b></p>

<p>Example: pkcs11 { <br/> slot = 0 }</p>
<p>The <b>slot</b> attribute must be an integer specifying the slot number to use.</p>
<p>Of these attributes, the <b>host</b> , <b>tls_client_cert</b> , <b>tls_client_key</b> attributes of the <b>kmip</b> section and the <b>slot</b> attribute of the <b>pkcs11</b> section may be absent from the file if specified by an environment variable or command option.</p>
<p>The remaining attributes will be treated as the the default values shown in this example when they are absent. The configuration file need not be present if all required attributes are specified by other means. Attributes and groups may be specified in any order within the configuration file.</p>
 <h2>Notes</h2>
<p>The pound sign ('#') is used to indicate a comment up to and including the end of line.</p>
 <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-p11kmip/">p11kmip</a></b>(1)</dt> 

</dl>
