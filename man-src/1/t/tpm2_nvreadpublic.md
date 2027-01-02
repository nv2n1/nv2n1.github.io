---
title: "tpm2_nvreadpublic(1)"
name: "tpm2_nvreadpublic"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_nvreadpublic/"
description: "tpm2_nvreadpublic(1) – Display all defined Non-Volatile (NV)s indices."
---

<p><b>tpm2_nvreadpublic</b>(1) - Display all defined Non-Volatile (NV)s indices.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_nvreadpublic [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_nvreadpublic</b>(1) - Display all defined Non-Volatile (NV)s indices to stdout in a YAML format.</p>
<p>Display metadata for all defined NV indices. Metadata includes:</p>
<ul> <li>The size of the defined region.</li> <li>The hash algorithm used to compute the name of the index.</li> <li>The auth policy.</li> <li>The NV attributes as defined in section “NV Attributes”.</li>
</ul> <h3>Example Output</h3>
<dl> 
 
<dd> <pre>0x1500015:
  hash algorithm:
    friendly: sha256
    value: 0xB
  attributes:
    friendly: ownerwrite|ownerread
    value: 0x2000200
  size: 32
  authorization policy:
0x1500017:
  hash algorithm:
    friendly: sha256
    value: 0xB
  attributes:
    friendly: ownerwrite|ownerread
    value: 0x2000200
  size: 32
  authorization policy:
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--cphash</b>=<i>FILE</i></dd>
</dl> <p>File path to record the hash of the command parameters. This is commonly termed as cpHash. NOTE: When this option is selected, The tool will not actually execute the command, it simply returns a cpHash unless rphash is also required.</p> <dl> 
<dt>•</dt> 
<dd><b>--rphash</b>=<i>FILE</i></dd>
</dl> <p>File path to record the hash of the response parameters. This is commonly termed as rpHash.</p> <dl> 
<dt>•</dt> 
<dd><b>-S</b>, <b>--session</b>=<i>POLICY_SESSION</i>:</dd>
</dl> <p>Specify an auxiliary session for auditing and or encryption/decryption of the parameters.</p> <dl> 
<dt>•</dt> 
<dd><b>-n</b>, <b>--name</b>=<i>FILE</i>:</dd>
</dl> <p>The name of the NV index that must be provided when only calculating the cpHash without actually dispatching the command to the TPM.</p> <h2>COMMON OPTIONS</h2>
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
<p><b>NOTE</b>: abrmd and tabrmd are synonymous.</p> <h2>NV Attributes</h2>
<p>NV Attributes are used to control various properties of the NV defined space. When specified as an option, either the raw bitfield mask or “nice-names” may be used. The values can be found in Table 204 Part 2 of the TPM2.0 specification, which can be found here:</p>
<p><a href="https://trustedcomputinggroup.org/wp-content/uploads/TPM-Rev-2.0-Part-2-Structures-01.38.pdf">https://trustedcomputinggroup.org/wp-content/uploads/TPM-Rev-2.0-Part-2-Structures-01.38.pdf</a></p>
<p>Nice names are calculated by taking the name field of table 204 and removing the prefix <b>TPMA_NV_</b> and lowercasing the result. Thus, <b>TPMA_NV_PPWRITE</b> becomes ppwrite. Nice names can be joined using the bitwise or “|” symbol.</p>
<p>Note that the <b>TPM_NT</b> field is 4 bits wide, and thus can be set via <b>nt=</b> format. For instance, to set The fields <b>TPMA_NV_OWNERREAD</b>, <b>TPMA_NV_OWNERWRITE</b>, <b>TPMA_NV_POLICYWRITE</b>, and <b>TPMA_NT = 0x2</b>, the argument would be:</p>
<p><b>ownerread|ownerwrite|policywrite|nt=0x2</b></p>
<p>Additionally, the NT field, which denotes the type of the NV index, can also be specified via friendly names: * ordinary - Ordinary contains data that is opaque to the TPM that can only be modified using TPM2_NV_Write. * extend - Extend is used similarly to a PCR and can only be modified with TPM2_NV_Extend. Its size is determined by the length of the hash algorithm used. * counter - Counter contains an 8-octet value that is to be used as a counter and can only be modified with TPM2_NV_Increment * bits - Bit Field contains an 8-octet value to be used as a bit field and can only be modified with TPM2_NV_SetBits. * pinfail - PIN Fail contains an 8-octet pinCount that increments on a PIN authorization failure and a pinLimit. * pinpass - PIN Pass contains an 8-octet pinCount that increments on a PIN authorization success and a pinLimit.</p>
<p>For instance, to set The fields <b>TPMA_NV_OWNERREAD</b>, <b>TPMA_NV_OWNERWRITE</b>, <b>TPMA_NV_POLICYWRITE</b>, and <b>TPMA_NT = bits</b>, the argument would be:</p>
<p><b>ownerread|ownerwrite|policywrite|nt=bits</b></p> <h2>EXAMPLES</h2> <h3>List the defined NV indices to stdout</h3>
<dl> 
 
<dd> <pre>tpm2_nvreadpublic
    </pre> </dd>
</dl> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
