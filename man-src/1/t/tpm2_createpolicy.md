---
title: "tpm2_createpolicy(1)"
name: "tpm2_createpolicy"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_createpolicy/"
description: "tpm2_createpolicy(1) – Creates simple assertion authorization policies based on multiple PCR indices values across multiple enabled banks."
---

<p><b>tpm2_createpolicy</b>(1) - Creates simple assertion authorization policies based on multiple PCR indices values across multiple enabled banks.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_createpolicy [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_createpolicy</b>(1) - Creates simple assertion authorization policies based on multiple PCR indices values across multiple enabled banks. It can then be used with object creation and or tools using the object.</p> <h2>OPTIONS</h2>
<p>These options control creating the policy authorization session:</p>
<dl> 
<dt>•</dt> 
<dd><b>-L</b>, <b>--policy</b>=<i>FILE</i>:</dd>
</dl> <p>The file to save the policy digest.</p> <dl> 
<dt>•</dt> 
<dd><b>--policy-pcr</b>:</dd>
</dl> <p>Identifies the PCR policy type for policy creation.</p> <dl> 
<dt>•</dt> 
<dd><b>-g</b>, <b>--policy-algorithm</b>=<i>ALGORITHM</i>:</dd>
</dl> <p>The hash algorithm used in computation of the policy digest.</p> <dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--pcr-list</b>=<i>PCR</i>:</dd>
</dl> <p>The list of PCR banks and selected PCRs’ ids for each bank.</p> <dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--pcr</b>=<i>FILE</i>:</dd>
</dl> <p>Optional Path or Name of the file containing expected PCR values for the specified index. Default is to read the current PCRs per the set list.</p> <dl> 
<dt>•</dt> 
<dd><b>--policy-session</b>:</dd>
</dl> <p>Start a policy session of type <b>TPM_SE_POLICY</b>. Defaults to <b>TPM_SE_TRIAL</b> if this option isn’t specified.</p> <h3>References</h3> <h2>Algorithm Specifiers</h2>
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
<p>/tpm2_create -C parent.ctx -G ecc256:ecdaa4-sha384 -u key.pub -r key.priv cryptographic algorithms <i>ALGORITHM</i>.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to many programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help=[man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <a href="/docs/linux/man/1-man/">man</a>(1) for more details.</p> <ul> <li><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</li> <li><b>-V</b>, <b>--verbose</b>: Increase the information that the tool prints to the console during its execution. When using this option the file and line number are printed.</li> <li><b>-Q</b>, <b>--quiet</b>: Silence normal tool output to stdout.</li> <li><b>-Z</b>, <b>--enable-errata</b>: Enable the application of errata fixups. Useful if an errata fixup needs to be applied to commands sent to the TPM. Defining the environment TPM2TOOLS_ENABLE_ERRATA is equivalent.</li> <li><b>-R</b>, <b>--autoflush</b>: Enable autoflush for transient objects created by the command. If a parent object is loaded from a context file also the transient parent object will be flushed. Autoflush can also be activated if the environment variable TPM2TOOLS_AUTOFLUSH is is set to yes or true. bank/algorithm <i>PCR</i>.</li>
</ul> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to many programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help=[man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <a href="/docs/linux/man/1-man/">man</a>(1) for more details.</p> <ul> <li><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</li> <li><b>-V</b>, <b>--verbose</b>: Increase the information that the tool prints to the console during its execution. When using this option the file and line number are printed.</li> <li><b>-Q</b>, <b>--quiet</b>: Silence normal tool output to stdout.</li> <li><b>-Z</b>, <b>--enable-errata</b>: Enable the application of errata fixups. Useful if an errata fixup needs to be applied to commands sent to the TPM. Defining the environment TPM2TOOLS_ENABLE_ERRATA is equivalent.</li> <li><b>-R</b>, <b>--autoflush</b>: Enable autoflush for transient objects created by the command. If a parent object is loaded from a context file also the transient parent object will be flushed. Autoflush can also be activated if the environment variable TPM2TOOLS_AUTOFLUSH is is set to yes or true. information many users may expect.</li>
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
<p><b>NOTE</b>: abrmd and tabrmd are synonymous. the various known TCTI modules.</p> <h2>EXAMPLES</h2> <h3>Create a authorization policy tied to a specific PCR index</h3>
<dl> 
 
<dd> <pre>tpm2_createpolicy \--policy-pcr -l 0x4:0 -L policy.file -f pcr0.bin
    </pre> </dd>
</dl> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
