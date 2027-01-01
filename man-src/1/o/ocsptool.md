---
title: "ocsptool(1)"
name: "ocsptool"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocsptool/"
description: "ocsptool – GnuTLS OCSP tool"
---

<p><b>ocsptool</b> - GnuTLS OCSP tool</p> <h2>SYNOPSIS</h2>
<p>ocsptool [-flags] [-flag [value]] [--option-name[[=| ]value]]</p><p>All arguments must be options.</p><h2>DESCRIPTION</h2>
<p><b>On verification</b> <br/> Responses are typically signed/issued by designated certificates or certificate authorities and thus this tool requires on verification the certificate of the issuer or the full certificate chain in order to determine the appropriate signing authority. The specified certificate of the issuer is assumed trusted.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>num</i>, <b>--debug</b>=<i>num</i></dt> 
<dd>Enable debugging. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 9999</pre> <p>Specifies the debug level.</p> </dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>More verbose output.  </dd> 
<dt><b>--infile</b>=<i>file</i></dt> 
<dd>Input file.  </dd> 
<dt><b>--outfile</b>=<i>str</i></dt> 
<dd>Output file.  </dd> 
<dt><b>--ask</b>=<i>server name|url</i></dt> 
<dd>Ask an OCSP/HTTP server on a certificate validity. <p>Connects to the specified HTTP OCSP server and queries on the validity of the loaded certificate. Its argument can be a URL or a plain server name. It can be combined with --load-chain, where it checks all certificates in the provided chain, or with --load-cert and --load-issuer options. The latter checks the provided certificate against its specified issuer certificate.</p> </dd> 
<dt><b>-e</b>, <b>--verify-response</b></dt> 
<dd>Verify response. <p>Verifies the provided OCSP response against the system trust anchors (unless --load-trust is provided). It requires the --load-signer or --load-chain options to obtain the signer of the OCSP response.</p> </dd> 
<dt><b>-i</b>, <b>--request-info</b></dt> 
<dd>Print information on a OCSP request. <p>Display detailed information on the provided OCSP request.</p> </dd> 
<dt><b>-j</b>, <b>--response-info</b></dt> 
<dd>Print information on a OCSP response. <p>Display detailed information on the provided OCSP response.</p> </dd> 
<dt><b>-q</b>, <b>--generate-request</b></dt> 
<dd>Generates an OCSP request.  </dd> 
<dt><b>--nonce</b>, <b>--no-nonce</b></dt> 
<dd>Use (or not) a nonce to OCSP request. The <i>no-nonce</i> form will disable the option.  </dd> 
<dt><b>--load-chain</b>=<i>file</i></dt> 
<dd>Reads a set of certificates forming a chain from file.  </dd> 
<dt><b>--load-issuer</b>=<i>file</i></dt> 
<dd>Reads issuer's certificate from file.  </dd> 
<dt><b>--load-cert</b>=<i>file</i></dt> 
<dd>Reads the certificate to check from file.  </dd> 
<dt><b>--load-trust</b>=<i>file</i></dt> 
<dd>Read OCSP trust anchors from file. This option must not appear in combination with any of the following options: load-signer. <p>When verifying an OCSP response read the trust anchors from the provided file. When this is not provided, the system's trust anchors will be used.</p> </dd> 
<dt><b>--load-signer</b>=<i>file</i></dt> 
<dd>Reads the OCSP response signer from file. This option must not appear in combination with any of the following options: load-trust.  </dd> 
<dt><b>--inder</b>, <b>--no-inder</b></dt> 
<dd>Use DER format for input certificates and private keys. The <i>no-inder</i> form will disable the option.  </dd> 
<dt><b>--outder</b></dt> 
<dd>Use DER format for output of responses (this is the default). <p>The output will be in DER encoded format. Unlike other GnuTLS tools, this is the default for this tool</p> </dd> 
<dt><b>--outpem</b></dt> 
<dd>Use PEM format for output of responses. <p>The output will be in PEM format.</p> </dd> 
<dt><b>-Q</b> <i>file</i>, <b>--load-request</b>=<i>file</i></dt> 
<dd>Reads the DER encoded OCSP request from file.  </dd> 
<dt><b>-S</b> <i>file</i>, <b>--load-response</b>=<i>file</i></dt> 
<dd>Reads the DER encoded OCSP response from file.  </dd> 
<dt><b>--ignore-errors</b></dt> 
<dd>Ignore any verification errors.  </dd> 
<dt><b>--verify-allow-broken</b></dt> 
<dd>Allow broken algorithms, such as MD5 for verification. <p>This can be combined with --verify-response.</p> </dd> 
<dt><b>--attime</b>=<i>timestamp</i></dt> 
<dd>Perform validation at the timestamp instead of the system time. <p>timestamp is an instance in time encoded as Unix time or in a human <br/> readable timestring such as &quot;29 Feb 2004&quot;, &quot;2004-02-29&quot;. Full documentation available at &lt;https://www.gnu.org/software/coreutils/manual/html_node/Date-input-formats.html&gt; or locally via info '(coreutils) date invocation'.</p> </dd> 
<dt><b>-v</b> <i>arg</i>, <b>--version</b>=<i>arg</i></dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.   </dd>
</dl> <h2>EXAMPLES</h2>
<p><b>Print information about an OCSP request</b></p>
<p>To parse an OCSP request and print information about the content, the <b>-i</b> or <b>--request-info</b> parameter may be used as follows. The <b>-Q</b> parameter specify the name of the file containing the OCSP request, and it should contain the OCSP request in binary DER format.</p>

<pre>$ ocsptool -i -Q ocsp-request.der
</pre>
<p>The input file may also be sent to standard input like this:</p>

<pre>$ cat ocsp-request.der | ocsptool --request-info
</pre>
<p><b>Print information about an OCSP response</b></p>
<p>Similar to parsing OCSP requests, OCSP responses can be parsed using the <b>-j</b> or <b>--response-info</b> as follows.</p>

<pre>$ ocsptool -j -Q ocsp-response.der
$ cat ocsp-response.der | ocsptool --response-info
</pre>
<p><b>Generate an OCSP request</b></p>
<p>The <b>-q</b> or <b>--generate-request</b> parameters are used to generate an OCSP request. By default the OCSP request is written to standard output in binary DER format, but can be stored in a file using <b>--outfile</b>. To generate an OCSP request the issuer of the certificate to check needs to be specified with <b>--load-issuer</b> and the certificate to check with <b>--load-cert</b>. By default PEM format is used for these files, although <b>--inder</b> can be used to specify that the input files are in DER format.</p>

<pre>$ ocsptool -q --load-issuer issuer.pem --load-cert client.pem            --outfile ocsp-request.der
</pre>
<p>When generating OCSP requests, the tool will add an OCSP extension containing a nonce. This behaviour can be disabled by specifying <b>--no-nonce</b>.</p>
<p><b>Verify signature in OCSP response</b></p>
<p>To verify the signature in an OCSP response the <b>-e</b> or <b>--verify-response</b> parameter is used. The tool will read an OCSP response in DER format from standard input, or from the file specified by <b>--load-response</b>. The OCSP response is verified against a set of trust anchors, which are specified using <b>--load-trust</b>. The trust anchors are concatenated certificates in PEM format. The certificate that signed the OCSP response needs to be in the set of trust anchors, or the issuer of the signer certificate needs to be in the set of trust anchors and the OCSP Extended Key Usage bit has to be asserted in the signer certificate.</p>

<pre>$ ocsptool -e --load-trust issuer.pem            --load-response ocsp-response.der
</pre>
<p>The tool will print status of verification.</p>
<p><b>Verify signature in OCSP response against given certificate</b></p>
<p>It is possible to override the normal trust logic if you know that a certain certificate is supposed to have signed the OCSP response, and you want to use it to check the signature. This is achieved using <b>--load-signer</b> instead of <b>--load-trust</b>. This will load one certificate and it will be used to verify the signature in the OCSP response. It will not check the Extended Key Usage bit.</p>

<pre>$ ocsptool -e --load-signer ocsp-signer.pem            --load-response ocsp-response.der
</pre>
<p>This approach is normally only relevant in two situations. The first is when the OCSP response does not contain a copy of the signer certificate, so the <b>--load-trust</b> code would fail. The second is if you want to avoid the indirect mode where the OCSP response signer certificate is signed by a trust anchor.</p>
<p><b>Real-world example</b></p>
<p>Here is an example of how to generate an OCSP request for a certificate and to verify the response. For illustration we'll use the <b>blog.josefsson.org</b> host, which (as of writing) uses a certificate from CACert. First we'll use <b>gnutls-cli</b> to get a copy of the server certificate chain. The server is not required to send this information, but this particular one is configured to do so.</p>

<pre>$ echo | gnutls-cli -p 443 blog.josefsson.org --save-cert chain.pem
</pre>
<p>The saved certificates normally contain a pointer to where the OCSP responder is located, in the Authority Information Access Information extension. For example, from <b>certtool -i &lt; chain.pem</b> there is this information:</p>

<pre>		Authority Information Access Information (not critical):
			Access Method: 1.3.6.1.5.5.7.48.1 (id-ad-ocsp)
			Access Location URI: https://ocsp.CAcert.org/
</pre>
<p>This means that ocsptool can discover the servers to contact over HTTP. We can now request information on the chain certificates.</p>

<pre>$ ocsptool --ask --load-chain chain.pem
</pre>
<p>The request is sent via HTTP to the OCSP server address found in the certificates. It is possible to override the address of the OCSP server as well as ask information on a particular certificate using --load-cert and --load-issuer.</p>

<pre>$ ocsptool --ask https://ocsp.CAcert.org/ --load-chain chain.pem
</pre> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>certtool (1)</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2023 Free Software Foundation, and others all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later</p> <h2>BUGS</h2>
<p>Please send bug reports to: bugs@gnutls.org</p>
