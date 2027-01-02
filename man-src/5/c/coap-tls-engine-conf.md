---
title: "coap-tls-engine-conf(5)"
name: "coap-tls-engine-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-coap-tls-engine-conf/"
description: "coap-tls-engine-conf – CoAP TLS ENGINE configuration file format"
---

<p>coap-tls-engine-conf – CoAP TLS ENGINE configuration file format</p> <h2>DESCRIPTION</h2>
<p>The TLS ENGINE configuration file is read in and installed when using the <i>*-q* tls_engine_conf_file</i> option for the <b>coap-client</b>(5) or <b>coap-server</b>(5) executables. This then allows a client or server to use the defined TLS ENGINE to do the appropriate TLS functions.</p>
<p><b>NOTE:</b> Currently only OpenSSL is supported.</p>
<p>It is also read in, parsed and installed by <b><a href="/docs/linux/man/3-coap_tls_engine_configure/">coap_tls_engine_configure</a></b>(3).</p>
<p>This configuration file can be a configuration held in memory, the formatting of the memory region is same as that for a file as if the file was mapped into memory. The <b><a href="/docs/linux/man/3-coap_tls_engine_configure/">coap_tls_engine_configure</a></b>(3) function uses the memory version of the file.</p>
<p>The configuration file comprises of a set of keywords, one per line. Each keyword has a parameter with an optional second parameter.</p>
<p>The format of each line is one of (colon separated)</p>
 <pre>keyword:parameter_1:parameter_2
keyword:parameter_1</pre> <p>For <i>parameter_2</i>, this can be a zero length string. If the preceding character to <i>parameter_2</i> is not a colon, then <i>parameter_2</i> is treated as NULL (as in the second example).</p>
<p>The keywords and parameters are case sensitive. If a line starts with a <b>#</b>, then it is treated as a comment line and so is ignored. Empty lines are also valid and ignored.</p>
<p>The possible keywords are:</p>
<p><b>engine</b></p>
<p><i>parameter_1</i> contains the ENGINE name (ID). <i>parameter_2</i> is ignored.</p>
<p><b>pre-cmd</b></p>
<p><i>parameter_1</i> is the command that are to be issued to the ENGINE logic before the ENGINE is initialized. If the command has a parameter, this is passed passed in from <i>parameter_2</i>. Some commands do not have a <i>parameter_2</i> which usually is enforced by the ENGINE.</p>
<p><b>post-cmd</b></p>
<p><i>parameter_1</i> is the command that are to be issued to the ENGINE logic after the ENGINE is initialized. If the command has a parameter, this is passed passed in from <i>parameter_2</i>. Some commands do not have a <i>parameter_2</i> which usually is enforced by the ENGINE.</p>
<p><b>enable-methods</b></p>
<p><i>parameter_1</i> is the numeric value of the or’d set of required ENGINE_METHOD_* or ENGINE_METHOD_ALL. <i>parameter_1</i> can be an ascii representation of a number or formatted as 0xXXXX. <i>parameter_2</i> is ignored.</p> <h2>EXAMPLE TLS ENGINE CONFIGURATION FILE</h2> <pre># Define the engine name
engine:pkcs11
# Define which methods are to be enabled
enable-methods:0xffff
# Define any post initialization commands
post-cmd:PIN:1234</pre> <h2>SEE ALSO</h2>
<p><b>coap-client</b>(5), <b>coap-server</b>(5) and <b><a href="/docs/linux/man/3-coap_tls_engine_configure/">coap_tls_engine_configure</a></b>(3)</p> <h2>FURTHER INFORMATION</h2>
<p>See</p>
<p>&quot;RFC7252: The Constrained Application Protocol (CoAP)&quot;</p>
<p>for further information.</p> <h2>BUGS</h2>
<p>Please raise an issue on GitHub at https://github.com/obgm/libcoap/issues to report any bugs.</p>
<p>Please raise a Pull Request at https://github.com/obgm/libcoap/pulls for any fixes.</p> <h2>AUTHORS</h2>
<p>The libcoap project &lt;libcoap-developers@lists.sourceforge.net&gt;</p>
