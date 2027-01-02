---
title: "tpm2_pcrread(1)"
name: "tpm2_pcrread"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_pcrread/"
description: "tpm2_pcrread(1) – List PCR values."
---

<p><b>tpm2_pcrread</b>(1) - List PCR values.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_pcrread [OPTIONS] PCR_LIST_OR_ALG</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_pcrread</b>(1) - Displays PCR values. Without any arguments, <b>tpm2_pcrread</b>(1) outputs all PCRs and their hash banks. One can use specify the hash algorithm or a pcr list as an argument to filter the output.</p>
<p>To only output PCR banks with a given algorithm, specify the hashing algorithm as the argument. Algorithms should follow the “formatting standards”, see section “Algorithm Specifiers”. Also, see section “Supported Hash Algorithms” for a list of supported hash algorithms.</p>
<p>To output a list of PCR banks (sha1, sha256, etc) and ids (0, 1, 2 etc) specify a PCR selection list as the argument as specified via section “PCR Bank Specifiers”.</p>
<p>Also read <b>NOTES</b> section below.</p>
<p>Output is written in a YAML format to stdout, with each algorithm followed by a PCR index and its value. As a simple example assume just sha1 and sha256 support and only 1 PCR. The output would be:</p>
<dl> 
 
<dd> <pre>$ tpm2_pcrread sha1:0+sha256:0
sha1 :
  0  : 0000000000000000000000000000000000000003
sha256 :
  0  : 0000000000000000000000000000000000000000000000000000000000000003
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-o</b>, <b>--output</b>=<i>FILE</i>:</dd>
</dl> <p>The output file to write the PCR values in binary format, optional.</p> <dl> 
<dt>•</dt> 
<dd><b>--cphash</b>=<i>FILE</i></dd>
</dl> <p>File path to record the hash of the command parameters. This is commonly termed as cpHash. NOTE: When this option is selected, The tool will not actually execute the command, it simply returns a cpHash.</p> <dl> 
<dt>•</dt> 
<dd><b>-F</b>, <b>--pcrs_format</b>=<i>FORMAT</i>:</dd>
</dl> <p>Format selection for the binary blob in the PCR output file. `values' will output a binary blob of the PCR values. `serialized' will output a binary blob of the PCR values in the form of serialized data structure in little endian format. Optional. Default is `values'.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to many programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help=[man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <a href="/docs/linux/man/1-man/">man</a>(1) for more details.</p> <ul> <li><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</li> <li><b>-V</b>, <b>--verbose</b>: Increase the information that the tool prints to the console during its execution. When using this option the file and line number are printed.</li> <li><b>-Q</b>, <b>--quiet</b>: Silence normal tool output to stdout.</li> <li><b>-Z</b>, <b>--enable-errata</b>: Enable the application of errata fixups. Useful if an errata fixup needs to be applied to commands sent to the TPM. Defining the environment TPM2TOOLS_ENABLE_ERRATA is equivalent.</li> <li><b>-R</b>, <b>--autoflush</b>: Enable autoflush for transient objects created by the command. If a parent object is loaded from a context file also the transient parent object will be flushed. Autoflush can also be activated if the environment variable TPM2TOOLS_AUTOFLUSH is is set to yes or true.</li>
</ul> <h2>TCTI Configuration</h2>
<p>The TCTI or “Transmission Interface” is the communication mechanism with the TPM. TCTIs can be changed for communication with TPMs across different mediums.</p>
<p>To control the TCTI, the tools respect:</p>
<dl> 
<dt>1.</dt> 
<dd>The command line option <b>-T</b> or <b>--tcti</b></dd> 
<dt>2.</dt> 
<dd>The environment variable: <i>TPM2TOOLS_TCTI</i>.</dd>
</dl>
<p><b>Note:</b> The command line option always overrides the environment variable.</p>
<p>The current known TCTIs are:</p>
<ul> <li>tabrmd - The resource manager, called <a href="https://github.com/tpm2-software/tpm2-abrmd">tabrmd</a>. Note that tabrmd and abrmd as a tcti name are synonymous.</li> <li>mssim - Typically used for communicating to the TPM software simulator.</li> <li>device - Used when talking directly to a TPM device file.</li> <li>none - Do not initalize a connection with the TPM. Some tools allow for off-tpm options and thus support not using a TCTI. Tools that do not support it will error when attempted to be used without a TCTI connection. Does not support <i>ANY</i> options and <i>MUST BE</i> presented as the exact text of “none”.</li>
</ul>
<p>The arguments to either the command line option or the environment variable are in the form:</p>
<p>&lt;tcti-name&gt;:&lt;tcti-option-config&gt;</p>
<p>Specifying an empty string for either the &lt;tcti-name&gt; or &lt;tcti-option-config&gt; results in the default being used for that portion respectively.</p> <h3>TCTI Defaults</h3>
<p>When a TCTI is not specified, the default TCTI is searched for using <i><a href="/docs/linux/man/3-dlopen/">dlopen</a>(3)</i> semantics. The tools will search for <i>tabrmd</i>, <i>device</i> and <i>mssim</i> TCTIs <b>IN THAT ORDER</b> and <b>USE THE FIRST ONE</b> <b>FOUND</b>. You can query what TCTI will be chosen as the default by using the <b>-v</b> option to print the version information. The “default-tcti” key-value pair will indicate which of the aforementioned TCTIs is the default.</p> <h3>Custom TCTIs</h3>
<p>Any TCTI that implements the dynamic TCTI interface can be loaded. The tools internally use <i><a href="/docs/linux/man/3-dlopen/">dlopen</a>(3)</i>, and the raw <i>tcti-name</i> value is used for the lookup. Thus, this could be a path to the shared library, or a library name as understood by <i><a href="/docs/linux/man/3-dlopen/">dlopen</a>(3)</i> semantics.</p> <h2>TCTI OPTIONS</h2>
<p>This collection of options are used to configure the various known TCTI modules available:</p>
<dl> 
<dt>•</dt> 
<dd><b>device</b>: For the device TCTI, the TPM character device file for use by the device TCTI can be specified. The default is <i>/dev/tpm0</i>.</dd>
</dl> <p>Example: <b>-T device:/dev/tpm0</b> or <b>export</b> <b></b><b><i>TPM2TOOLS_TCTI</i></b><b>=“device:/dev/tpm0”</b></p> <dl> 
<dt>•</dt> 
<dd><b>mssim</b>: For the mssim TCTI, the domain name or IP address and port number used by the simulator can be specified. The default are 127.0.0.1 and 2321.</dd>
</dl> <p>Example: <b>-T mssim:host=localhost,port=2321</b> or <b>export</b> <b></b><b><i>TPM2TOOLS_TCTI</i></b><b>=“mssim:host=localhost,port=2321”</b></p> <dl> 
<dt>•</dt> 
<dd><b>abrmd</b>: For the abrmd TCTI, the configuration string format is a series of simple key value pairs separated by a `,' character. Each key and value string are separated by a `=' character.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>TCTI abrmd supports two keys:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>`bus_name' : The name of the tabrmd service on the bus (a string).</dd> 
<dt>2.</dt> 
<dd>`bus_type' : The type of the dbus instance (a string) limited to `session' and `system'.</dd>
</dl> <p>Specify the tabrmd tcti name and a config string of bus_name=com.example.FooBar:</p>
<dl> 
 
<dd> <pre>\--tcti=tabrmd:bus_name=com.example.FooBar
    </pre> </dd>
</dl>
<p>Specify the default (abrmd) tcti and a config string of bus_type=session:</p>
<dl> 
 
<dd> <pre>\--tcti:bus_type=session
    </pre> </dd>
</dl>
<p><b>NOTE</b>: abrmd and tabrmd are synonymous.</p> <p>PCR bank specifiers</p> <h2>Supported Hash Algorithms</h2>
<p>Supported hash algorithms are:</p>
<ul> <li><b>0x4</b> or <b>sha1</b> for <b>TPM_ALG_SHA1</b></li> <li><b>0xB</b> or <b>sha256</b> for <b>TPM_ALG_SHA256</b> <b>(default)</b></li> <li><b>0xC</b> or <b>sha384</b> for <b>TPM_ALG_SHA384</b></li> <li><b>0xD</b> or <b>sha512</b> for <b>TPM_ALG_SHA512</b></li> <li><b>0x12</b> or <b>sm3_256</b> for <b>TPM_ALG_SM3_256</b></li>
</ul>
<p><b>NOTE</b>: Your TPM may not support all algorithms.</p> <h2>Algorithm Specifiers</h2>
<p>Options that take algorithms support “nice-names”.</p>
<p>There are two major algorithm specification string classes, simple and complex. Only certain algorithms will be accepted by the TPM, based on usage and conditions.</p> <h3>Simple specifiers</h3>
<p>These are strings with no additional specification data. When creating objects, non-specified portions of an object are assumed to defaults. You can find the list of known “Simple Specifiers” below.</p> <h3>Asymmetric</h3>
<ul> <li>rsa</li> <li>ecc</li>
</ul> <h3>Symmetric</h3>
<ul> <li>aes</li> <li>camellia</li> <li>sm4</li>
</ul> <h3>Hashing Algorithms</h3>
<ul> <li>sha1</li> <li>sha256</li> <li>sha384</li> <li>sha512</li> <li>sm3_256</li> <li>sha3_256</li> <li>sha3_384</li> <li>sha3_512</li>
</ul> <h3>Keyed Hash</h3>
<ul> <li>hmac</li> <li>xor</li>
</ul> <h3>Signing Schemes</h3>
<ul> <li>rsassa</li> <li>rsapss</li> <li>ecdsa</li> <li>ecdaa</li> <li>ecschnorr</li> <li>sm2</li>
</ul> <h3>Asymmetric Encryption Schemes</h3>
<ul> <li>oaep</li> <li>rsaes</li> <li>ecdh</li>
</ul> <h3>Modes</h3>
<ul> <li>ctr</li> <li>ofb</li> <li>cbc</li> <li>cfb</li> <li>ecb</li>
</ul> <h3>Misc</h3>
<dl> 
<dt>•</dt> 
<dd>null</dd>
</dl> <h3>Complex Specifiers</h3>
<p>Objects, when specified for creation by the TPM, have numerous algorithms to populate in the public data. Things like type, scheme and asymmetric details, key size, etc. Below is the general format for specifying this data: &lt;type&gt;:&lt;scheme&gt;:&lt;symmetric-details&gt;</p> <h3>Type Specifiers</h3>
<p>This portion of the complex algorithm specifier is required. The remaining scheme and symmetric details will default based on the type specified and the type of the object being created.</p>
<ul> <li>aes - Default AES: aes128</li> <li>aes128&lt;mode&gt; - 128 bit AES with optional mode (<i>ctr</i>|<i>ofb</i>|<i>cbc</i>|<i>cfb</i>|<i>ecb</i>). If mode is not specified, defaults to <i>null</i>.</li> <li>aes192&lt;mode&gt; - Same as aes128&lt;mode&gt;, except for a 192 bit key size.</li> <li>aes256&lt;mode&gt; - Same as aes128&lt;mode&gt;, except for a 256 bit key size.</li> <li>sm4 - Default SM4: sm4128</li> <li>sm4128 or sm4_128 &lt;mode&gt; - 128 bit SM4 with optional mode (<i>ctr</i>|<i>ofb</i>|<i>cbc</i>|<i>cfb</i>|<i>ecb</i>). If mode is not specified, defaults to <i>null</i>.</li> <li>ecc - Elliptical Curve, defaults to ecc256.</li> <li>ecc192 or ecc_nist_p192 - 192 bit ECC NIST curve</li> <li>ecc224 or ecc_nist_p224 - 224 bit ECC NIST curve</li> <li>ecc256 or ecc_nist_p256 - 256 bit ECC NIST curve</li> <li>ecc384 or ecc_nist_p384 - 384 bit ECC NIST curve</li> <li>ecc521 or ecc_nist_p521 - 521 bit ECC NIST curve</li> <li>ecc_sm2 or ecc_sm2_p256 - 256 bit SM2 curve</li> <li>rsa - Default RSA: rsa2048</li> <li>rsa1024 - RSA with 1024 bit keysize.</li> <li>rsa2048 - RSA with 2048 bit keysize.</li> <li>rsa3072 - RSA with 3072 bit keysize.</li> <li>rsa4096 - RSA with 4096 bit keysize.</li>
</ul> <h3>Scheme Specifiers</h3>
<p>Next, is an optional field, it can be skipped.</p>
<p>Schemes are usually <b>Signing Schemes</b> or <b>Asymmetric</b> <b>Encryption Schemes</b>. Most signing schemes take a hash algorithm directly following the signing scheme. If the hash algorithm is missing, it defaults to <i>sha256</i>. Some take no arguments, and some take multiple arguments.</p> <h3>Hash Optional Scheme Specifiers</h3>
<p>These scheme specifiers are followed by a dash and a valid hash algorithm, For example: oaep-sha256.</p>
<ul> <li>oaep</li> <li>ecdh</li> <li>rsassa</li> <li>rsapss</li> <li>ecdsa</li> <li>ecschnorr</li> <li>sm2</li>
</ul> <h3>Multiple Option Scheme Specifiers</h3>
<p>This scheme specifier is followed by a count (max size UINT16) then followed by a dash(-) and a valid hash algorithm. * ecdaa For example, ecdaa4-sha256. If no count is specified, it defaults to 4.</p> <h3>No Option Scheme Specifiers</h3>
<p>This scheme specifier takes NO arguments. * rsaes</p> <h3>Symmetric Details Specifiers</h3>
<p>This field is optional, and defaults based on the <i>type</i> of object being created and it’s attributes. Generally, any valid <b>Symmetric</b> specifier from the <b>Type</b> <b>Specifiers</b> list should work. If not specified, an asymmetric objects symmetric details defaults to <i>aes128cfb</i>.</p> <h3>Examples</h3> <h3>Create an rsa2048 key with an rsaes asymmetric encryption scheme</h3>
<p>tpm2_create -C parent.ctx -G rsa2048:rsaes -u key.pub -r key.priv</p> <h3>Create an ecc256 key with an ecdaa signing scheme with a count of 4 and sha384 hash</h3>
<p>/tpm2_create -C parent.ctx -G ecc256:ecdaa4-sha384 -u key.pub -r key.priv</p> <h2>EXAMPLES</h2> <h3>Display all PCR values</h3>
<dl> 
 
<dd> <pre>tpm2_pcrread
    </pre> </dd>
</dl> <h3>Display the PCR values with a specified bank</h3>
<dl> 
 
<dd> <pre>tpm2_pcrread sha1
    </pre> </dd>
</dl> <h3>Display the PCR values with specified banks and store in a file</h3>
<dl> 
 
<dd> <pre>tpm2_pcrread -o pcrs sha1:16,17,18+sha256:16,17,18
    </pre> </dd>
</dl> <h3>Display the supported PCR bank algorithms and exit</h3>
<dl> 
 
<dd> <pre>tpm2_pcrread
    </pre> </dd>
</dl> <h2>NOTES</h2>
<p>The maximum number of PCR that can be dumped at once is associated with the maximum length of a bank.</p>
<p>On most TPMs, it means that this tool can dump up to 24 PCRs at once.</p> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
