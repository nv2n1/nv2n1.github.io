---
title: "tpm2_loadexternal(1)"
name: "tpm2_loadexternal"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_loadexternal/"
description: "tpm2_loadexternal(1) – Load an external object into the TPM."
---

<p><b>tpm2_loadexternal</b>(1) - Load an external object into the TPM.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_loadexternal [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_loadexternal</b>(1) - This command loads an external object into the TPM, forgoing TPM protections. Ie, the key material is not protected by the parent object’s seed. It can also be used to load TSS2 Private Keys in pem format. The command allows loading of just the public portion of an object or both the public and private portions of an object. For TSS2 Private Keys, only the public portion of the key is loaded.</p>
<p>The tool outputs the name of the loaded object in a YAML dictionary format with the key <i>name</i> where the value for that key is the name of the object in hex format, for example:</p>
<dl> 
 
<dd> <pre>name<b>:</b> 000bac25cb8743111c8e1f52f2ee7279d05d3902a18dd1af694db5d1afa7adf1c8b3
    </pre> </dd>
</dl>
<p>It also saves a context file for future interactions with the object.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-C</b>, <b>--hierarchy</b>=<i>OBJECT</i>:</dd>
</dl> <p>Hierarchy to use for the ticket, optional. Defaults to <b>n</b>, <b>null</b>. Supported options are:</p>
<ul> <li><b>o</b> for the <b>owner</b> hierarchy.</li> <li><b>p</b> for the <b>platform</b> hierarchy.</li> <li><b>e</b> for the <b>endorsement</b> hierarchy.</li> <li><b>n</b> for the <b>null</b> hierarchy.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>-G</b>, <b>--key-algorithm</b>=<i>ALGORITHM</i>:</dd>
</dl> <p>The algorithm used by the key to be imported. Supports:</p>
<ul> <li><b>aes</b> - AES 128,192 or 256 key.</li> <li><b>rsa</b> - RSA 1024 or 2048 key.</li> <li><b>ecc</b> - ECC NIST P192, P224, P256, P384 or P521 public and private key.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>-u</b>, <b>--public</b>=<i>FILE</i>:</dd>
</dl> <p>The public portion of the object, this can be one of the following file formats:</p>
<ul> <li>TSS - The TSS/TPM format. For example from option -u of command <b>tpm2_create</b>(1).</li> <li>RSA - OSSL PEM formats. For example public.pem from the command openssl rsa -in private.pem -out public.pem -pubout</li> <li>ECC - OSSL PEM formats. For example public.pem from the command openssl ec -in private.ecc.pem -out public.ecc.pem -pubout</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>-r</b>, <b>--private</b>=<i>FILE</i>:</dd>
</dl> <p>The sensitive portion of the object, optional. If one wishes to use the private portion of a key, this must be specified. Like option <b>-u</b>, this command takes files in the following format:</p>
<ul> <li>RSA - OSSL PEM formats. For example private.pem from the command openssl genrsa -out private.pem 2048 Since an RSA public key can be derived from the private PEM file, their is no need to specify -u for the public portion.</li> <li>TSS2 PrivateKey PEM formats.</li>
</ul>
<p><i>Note</i>: The private portion does not respect TSS formats as it’s impossible to get a <b>TPM2B_SENSITIVE</b> output from a previous command. They are always protected by the TPM as <b>TPM2B_PRIVATE</b> blobs.</p> <dl> 
<dt>•</dt> 
<dd><b>-p</b>, <b>--auth</b>=<i>AUTH</i>:</dd>
</dl> <p>The authorization value for the key, optional.</p> <dl> 
<dt>•</dt> 
<dd><b>-L</b>, <b>--policy</b>=<i>FILE</i> or <i>HEX_STRING</i>:</dd>
</dl> <p>The input policy file or hex string, optional. A file or hex string containing the hash of a policy derived from tpm2_createpolicy or another policy digest generating source.</p> <dl> 
<dt>•</dt> 
<dd><b>-g</b>, <b>--hash-algorithm</b>=<i>ALGORITHM</i>:</dd>
</dl> <p>The hash algorithm for generating the objects name. This is optional and defaults to sha256 when not specified. However, load external supports having a <i>null</i> name algorithm. In this case, no cryptographic binding checks between the public and private portions are performed.</p> <dl> 
<dt>•</dt> 
<dd><b>-a</b>, <b>--attributes</b>=<i>ATTRIBUTES</i>:</dd>
</dl> <p>The object attributes, optional. The default for created objects is: TPMA_OBJECT_SIGN_ENCRYPT|TPMA_OBJECT_DECRYPT. Optionally, if -p is specified or no -p or -L is specified then TPMA_OBJECT_USERWITHAUTH is added to the default attribute set.</p>
<p><i>Note</i>: If specifying attributes, the TPM will reject certain attributes like <b>TPMA_OBJECT_FIXEDTPM</b>, as those guarantees cannot be made.</p> <dl> 
<dt>•</dt> 
<dd><b>-c</b>, <b>--key-context</b>=<i>FILE</i></dd>
</dl> <p>The file name to save the object context, required.</p> <dl> 
<dt>•</dt> 
<dd><b>-n</b>, <b>--name</b>=<i>FILE</i>:</dd>
</dl> <p>An optional file to save the object name, which is in a binary hash format. The size of the hash is based on name algorithm or the <b>-g</b> option.</p> <dl> 
<dt>•</dt> 
<dd><b>--passin</b>=<i>OSSL_PEM_FILE_PASSWORD</i></dd>
</dl> <p>An optional password for an Open SSL (OSSL) provided input file. It mirrors the -passin option of OSSL and is known to support the pass, file, env, fd and plain password formats of openssl. (see <i><a href="/docs/linux/man/1-man/">man</a>(1) openssl</i>) for more.</p> <h3>References</h3> <h2>Context Object Format</h2>
<p>The type of a context object, whether it is a handle or file name, is determined according to the following logic <i>in-order</i>:</p>
<ul> <li>If the argument is a file path, then the file is loaded as a restored TPM transient object.</li> <li>If the argument is a <i>prefix</i> match on one of:</li>
</ul> <ul> <li>owner: the owner hierarchy</li> <li>platform: the platform hierarchy</li> <li>endorsement: the endorsement hierarchy</li> <li>lockout: the lockout control persistent object</li>
</ul> <dl> 
<dt>•</dt> 
<dd>If the argument argument can be loaded as a number it will be treat as a handle, e.g. 0x81010013 and used directly._OBJECT_.</dd>
</dl> <h2>Authorization Formatting</h2>
<p>Authorization for use of an object in TPM2.0 can come in 3 different forms: 1. Password 2. HMAC 3. Sessions</p>
<p><b>NOTE:</b> “Authorizations default to the <b>EMPTY</b> <b>PASSWORD</b> when not specified”.</p> <h3>Passwords</h3>
<p>Passwords are interpreted in the following forms below using prefix identifiers.</p>
<p><b>Note</b>: By default passwords are assumed to be in the string form when they do not have a prefix.</p> <h3>String</h3>
<p>A string password, specified by prefix “str:” or it’s absence (raw string without prefix) is not interpreted, and is directly used for authorization.</p> <h3>Examples</h3>
<dl> 
 
<dd> <pre>foobar
str:foobar
    </pre> </dd>
</dl> <h3>Hex-string</h3>
<p>A hex-string password, specified by prefix “hex:” is converted from a hexidecimal form into a byte array form, thus allowing passwords with non-printable and/or terminal un-friendly characters.</p> <h3>Example</h3>
<dl> 
 
<dd> <pre>hex:1122334455667788
    </pre> </dd>
</dl> <h3>File</h3>
<p>A file based password, specified be prefix “file:” should be the path of a file containing the password to be read by the tool or a “-” to use stdin. Storing passwords in files prevents information leakage, passwords passed as options can be read from the process list or common shell history features.</p> <h3>Examples</h3>
<dl> 
 
<dd> <pre># to use stdin and be prompted
file:-
# to use a file from a path
file:path/to/password/file
# to echo a password via stdin:
echo foobar | tpm2_tool -p file:-
# to use a bash here-string via stdin:
tpm2_tool -p file:- &lt;&lt;&lt; foobar
    </pre> </dd>
</dl> <h3>Sessions</h3>
<p>When using a policy session to authorize the use of an object, prefix the option argument with the <i>session</i> keyword. Then indicate a path to a session file that was created with tpm2_startauthsession(1). Optionally, if the session requires an auth value to be sent with the session handle (eg policy password), then append a + and a string as described in the <b>Passwords</b> section.</p> <h3>Examples</h3>
<p>To use a session context file called <i>session.ctx</i>.</p>
<dl> 
 
<dd> <pre>session:session.ctx
    </pre> </dd>
</dl>
<p>To use a session context file called <i>session.ctx</i> <b>AND</b> send the authvalue mypassword.</p>
<dl> 
 
<dd> <pre>session:session.ctx+mypassword
    </pre> </dd>
</dl>
<p>To use a session context file called <i>session.ctx</i> <b>AND</b> send the <i>HEX</i> authvalue 0x11223344.</p>
<dl> 
 
<dd> <pre>session:session.ctx+hex:11223344
    </pre> </dd>
</dl> <h3>PCR Authorizations</h3>
<p>You can satisfy a PCR policy using the “pcr:” prefix and the PCR minilanguage. The PCR minilanguage is as follows: &lt;pcr-spec&gt;=&lt;raw-pcr-file&gt;</p>
<p>The PCR spec is documented in in the section “PCR bank specifiers”.</p>
<p>The raw-pcr-file is an <b>optional</b> argument that contains the output of the raw PCR contents as returned by <i>tpm2_pcrread(1)</i>.</p>
<p>PCR bank specifiers</p> <h3>Examples</h3>
<p>To satisfy a PCR policy of sha256 on banks 0, 1, 2 and 3 use a specifier of:</p>
<dl> 
 
<dd> <pre>pcr:sha256:0,1,2,3
    </pre> </dd>
</dl>
<p>specifying <i>AUTH</i>.</p> <h2>Algorithm Specifiers</h2>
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
<p>/tpm2_create -C parent.ctx -G ecc256:ecdaa4-sha384 -u key.pub -r key.priv cryptographic algorithms <i>ALGORITHM</i>.</p> <h2>Object Attributes</h2>
<p>Object Attributes are used to control various properties of created objects. When specified as an option, either the raw bitfield mask or “nice-names” may be used. The values can be found in Table 31 Part 2 of the TPM2.0 specification, which can be found here:</p>
<p><a href="https://trustedcomputinggroup.org/wp-content/uploads/TPM-Rev-2.0-Part-2-Structures-01.38.pdf">https://trustedcomputinggroup.org/wp-content/uploads/TPM-Rev-2.0-Part-2-Structures-01.38.pdf</a></p>
<p>Nice names are calculated by taking the name field of table 31 and removing the prefix <b>TPMA_OBJECT_</b> and lowercasing the result. Thus, <b>TPMA_OBJECT_FIXEDTPM</b> becomes fixedtpm. Nice names can be joined using the bitwise or “|” symbol.</p>
<p>For instance, to set The fields <b>TPMA_OBJECT_FIXEDTPM</b>, <b>TPMA_OBJECT_NODA</b>, and <b>TPMA_OBJECT_SIGN_ENCRYPT</b>, the argument would be:</p>
<p><b>fixedtpm|noda|sign</b> specifying the object attributes <i>ATTRIBUTES</i>.</p> <h2>COMMON OPTIONS</h2>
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
<p><b>NOTE</b>: abrmd and tabrmd are synonymous. the various known TCTI modules.</p> <h2>NOTES</h2>
<ul> <li>If the hierarchy is <i>null</i> or the name hashing algorithm is <i>null</i>, tickets produced using the object will be NULL.</li> <li>If the private portion of an object is specified, the hierarchy must be <i>null</i> or the TPM will reject loading it.</li>
</ul> <h2>EXAMPLES</h2> <h3>Load a TPM generated public key into the <i>owner</i> hierarchy</h3>
<dl> 
 
<dd> <pre>tpm2_createprimary -c primary.ctx
tpm2_create -C primary.ctx -u pub.dat -r priv.dat
tpm2_loadexternal -C o -u pub.dat -c pub.ctx
name: 000b9be4d7c6193a57e1bfc86a42a6b03856a91d2f9e77c6cbdb796a783d52d4b3b9
    </pre> </dd>
</dl> <h3>Load an RSA public key into the <i>owner</i> hierarchy</h3>
<dl> 
 
<dd> <pre>openssl genrsa -out private.pem 2048
openssl rsa -in private.pem -out public.pem -outform PEM -pubout
tpm2_loadexternal -C o -Grsa -u public.pem -c key.ctx
name: 000b7b91d304d16995d42792b57d0fb25df7abe5fdd8afe9950730e00dc5b934ddbc
    </pre> </dd>
</dl> <h3>Load an RSA key-pair into the <i>null</i> hierarchy</h3>
<dl> 
 
<dd> <pre>openssl genrsa -out private.pem 2048
tpm2_loadexternal -C n -Grsa -r private.pem -c key.ctx
name: 000b635ea220b6c62ec1d02343859dd203c8ac5dad82ebc5b124e407d2502f88691f
    </pre> </dd>
</dl> <h3>Load an AES key into the <i>null</i> hierarchy</h3>
<dl> 
 
<dd> <pre>dd if=/dev/urandom of=sym.key bs=1 count=16
tpm2_loadexternal -C n -Gaes -r sym.key -c key.ctx
name: 000bfc4d8dd7e4f921bcc9dca4b04f49564243cd9def129a3740002bfd4b9e966d34
    </pre> </dd>
</dl> <h3>Load TSS2 Private Key into the <i>null</i> hierarchy</h3>
<dl> 
 
<dd> <pre>tpm2_loadexternal -r tss_privkey.pem -c tss_privkey.ctx
name: 000bc5a216702aca9ba226af1214c50dc4dc33ce6269677aa581ea6d9eec7f27000d
    </pre> </dd>
</dl> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
