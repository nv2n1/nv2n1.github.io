---
title: "tpm2_certifyX509certutil(1)"
name: "tpm2_certifyx509certutil"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_certifyx509certutil/"
description: "tpm2_certifyX509certutil(1) – Generate partial X509 certificate."
---

<p><b>tpm2_certifyX509certutil</b>(1) - Generate partial X509 certificate.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_certifyX509certutil [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_certifyX509certutil</b>(1) - Generates a partial certificate that is suitable as the third input parameter for TPM2_certifyX509 command. The certificate data is written into a file in DER format and can be examined using openssl asn1parse tool as follows:</p>
<dl> 
 
<dd> <pre>openssl asn1parse -in partial_cert.der -inform DER
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<ul> <li><b>-o</b>, <b>--outcert</b>=<i>STRING</i>: The output file where the certificate will be written to. The default is partial_cert.der Optional parameter.</li> <li><b>-d</b>, <b>--days</b>=<i>NUMBER</i>: The number of days the certificate will be valid starting from today. The default is 3560 (10 years) Optional parameter.</li> <li><b>-i</b>, <b>--issuer</b>=<i>STRING</i>: The ISSUER entry for the cert in the following format: –issuer=“C=US;O=org;OU=Org unit;CN=cname” Supported fields are:</li>
</ul> <ul> <li>C - “Country”, max size = 2</li> <li>O - “Org”, max size = 8</li> <li>OU - “Org Unit”, max size = 8</li> <li>CN - “Common Name”, max size = 8 The files need to be separated with semicolon. At list one supported field is required for the option to be valid. Optional parameter.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>-s</b>, <b>--subject</b>=<i>STRING</i>: The SUBJECT for the cert in the following format: –subject=“C=US;O=org;OU=Org unit;CN=cname” Supported fields are:</dd>
</dl> <ul> <li>C - “Country”, max size = 2</li> <li>O - “Org”, max size = 8</li> <li>OU - “Org Unit”, max size = 8</li> <li>CN - “Common Name”, max size = 8 The files need to be separated with semicolon. At list one supported field is required for the option to be valid. Optional parameter.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>ARGUMENT</b> No arguments required.</dd>
</dl> <h3>References</h3> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to many programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help=[man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <a href="/docs/linux/man/1-man/">man</a>(1) for more details.</p> <ul> <li><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</li> <li><b>-V</b>, <b>--verbose</b>: Increase the information that the tool prints to the console during its execution. When using this option the file and line number are printed.</li> <li><b>-Q</b>, <b>--quiet</b>: Silence normal tool output to stdout.</li> <li><b>-Z</b>, <b>--enable-errata</b>: Enable the application of errata fixups. Useful if an errata fixup needs to be applied to commands sent to the TPM. Defining the environment TPM2TOOLS_ENABLE_ERRATA is equivalent.</li> <li><b>-R</b>, <b>--autoflush</b>: Enable autoflush for transient objects created by the command. If a parent object is loaded from a context file also the transient parent object will be flushed. Autoflush can also be activated if the environment variable TPM2TOOLS_AUTOFLUSH is is set to yes or true. information many users may expect.</li>
</ul> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>tpm2 certifyX509certutil -o partial_cert.der -d 356
    </pre> </dd>
</dl> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
