---
title: "tpm2_readpublic(1)"
name: "tpm2_readpublic"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_readpublic/"
description: "tpm2_readpublic(1) – Read the public area of a loaded object."
---

<p><b>tpm2_readpublic</b>(1) - Read the public area of a loaded object.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_readpublic [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_readpublic</b>(1) - Reads the public area of a loaded object.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-c</b>, <b>--object-context</b>=<i>OBJECT</i>:</dd>
</dl> <p>Context object for the object to read.</p> <dl> 
<dt>•</dt> 
<dd><b>-n</b>, <b>--name</b>=<i>FILE</i>:</dd>
</dl> <p>An optional file to save the name structure of the object.</p> <dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--format</b>:</dd>
</dl> <p>Format selection for the public key output file. `tss' (the default) will output a binary blob according to the TPM 2.0 Specification. `pem' will output an OpenSSL compatible PEM encoded public key. `der' will output an OpenSSL compatible DER encoded public key. `tpmt' will output a binary blob of the TPMT_PUBLIC struct referenced by TPM 2.0 specs.</p>
<p>Public key format.</p> <dl> 
<dt>•</dt> 
<dd><b>-o</b>, <b>--output</b>=<i>FILE</i>:</dd>
</dl> <p>The output file path, recording the public portion of the object.</p> <dl> 
<dt>•</dt> 
<dd><b>-t</b>, <b>--serialized-handle</b>=<i>HANDLE</i>:</dd>
</dl> <p>If the object to be read is a persistent object specified by a raw handle, optionally save the serialized handle for use later. This routine does NOT verify the name of the object being read. Callers should ensure that the contents of name match the expected objects name.</p> <dl> 
<dt>•</dt> 
<dd><b>-q</b>, <b>--qualified-name</b>=<i>FILE</i>:</dd>
</dl> <p>Saves the qualified name of the object to <i>FILE</i>. The qualified name of the object is the name algorithm hash of the parents qualified and the objects name. Thus the qualified name of the object serves as proof of the objects parents.</p> <h3>References</h3> <h2>Context Object Format</h2>
<p>The type of a context object, whether it is a handle or file name, is determined according to the following logic <i>in-order</i>:</p>
<ul> <li>If the argument is a file path, then the file is loaded as a restored TPM transient object.</li> <li>If the argument is a <i>prefix</i> match on one of:</li>
</ul> <ul> <li>owner: the owner hierarchy</li> <li>platform: the platform hierarchy</li> <li>endorsement: the endorsement hierarchy</li> <li>lockout: the lockout control persistent object</li>
</ul> <dl> 
<dt>•</dt> 
<dd>If the argument argument can be loaded as a number it will be treat as a handle, e.g. 0x81010013 and used directly._OBJECT_.</dd>
</dl> <h2>COMMON OPTIONS</h2>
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
<p><b>NOTE</b>: abrmd and tabrmd are synonymous. the various known TCTI modules. # EXAMPLES</p> <h3>Create a primary object and read the public structure in an openssl compliant format</h3>
<dl> 
 
<dd> <pre>tpm2_createprimary -c primary.ctx
tpm2_readpublic -c primary.ctx -o output.dat -f pem
    </pre> </dd>
</dl> <h3>Serialize an existing persistent object handle to disk for later use</h3>
<p>This work-flow is primarily intended for existing persistent TPM objects. This work-flow does not verify that the name of the serialized object matches the expected, and thus the serialized handle could be pointing to an attacker controlled object if no verification is done. If you are creating an object from scratch, save the serialized handle when making the object persistent.</p>
<p>We assume that an object has already been persisted, for example via:</p>
<dl> 
 
<dd> <pre><i># We assume that an object has already been persisted, for example</i>
tpm2_createprimary -c primary.ctx
<i># context files have all the information for the TPM to verify the object</i>
tpm2_evictcontrol -c primary.ctx
persistent-handle: 0x81000001
action: persisted
    </pre> </dd>
</dl>
<p>Next use the persistent handle to get a serialized handle:</p>
<dl> 
 
<dd> <pre><i># The persistent handle output could be at an attacker controlled object,</i>
<i># best practice is to use the option &quot;-o: for tpm2_evictcontrol to get a</i>
<i># serialized handle instead.</i>
tpm2_readpublic -c 0x81000001 -o output.dat -f pem -t primary.handle
<i># use this verified handle in an encrypted session with the tpm</i>
tpm2_startauthsession --policy-session -S session.ctx -c primary.handle
    </pre> </dd>
</dl>
<p>For new objects, its best to use all serialized handles.</p> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
