---
title: "tpm2_policysecret(1)"
name: "tpm2_policysecret"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_policysecret/"
description: "tpm2_policysecret(1) – Couples the authorization of an object to that of an existing object."
---

<p><b>tpm2_policysecret</b>(1) - Couples the authorization of an object to that of an existing object.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_policysecret [OPTIONS] [ARGUMENT]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_policysecret</b>(1) - Couples the authorization of an object to that of an existing object without requiring exposing the existing secret until time of object use.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-c</b>, <b>--object-context</b>=<i>OBJECT</i>:</dd>
</dl> <p>A context object specifier of a transient/permanent/persistent object. Either a file path of a object context blob or a loaded/persistent/permanent handle id. See section “Context Object Format”. As an argument, it takes the auth value of the associated TPM object, a single dash - can be used to read the auth value from stdin. The argument follows the “authorization formatting standards”, see section “Authorization Formatting”.</p> <dl> 
<dt>•</dt> 
<dd><b>-S</b>, <b>--session</b>=<i>FILE</i>:</dd>
</dl> <p>The policy session file generated via the <b>-S</b> option to <b>tpm2_startauthsession</b>(1).</p> <dl> 
<dt>•</dt> 
<dd><b>-L</b>, <b>--policy</b>=<i>FILE</i>:</dd>
</dl> <p>File to save the policy digest.</p> <dl> 
<dt>•</dt> 
<dd><b>-t</b>, <b>--expiration</b>=<i>NATURAL_NUMBER</i>:</dd>
</dl> <p>Set the expiration time of the policy in seconds. In absence of nonceTPM the expiration time is the policy timeout value. If expiration value is 0 then the policy does not have a time limit on the authorization.</p> <dl> 
<dt>•</dt> 
<dd><b>--ticket</b>=<i>FILE</i>:</dd>
</dl> <p>The ticket file to record the authorization ticket structure.</p> <dl> 
<dt>•</dt> 
<dd><b>--timeout</b>=<i>FILE</i>:</dd>
</dl> <p>The file path to record the timeout structure returned.</p> <dl> 
<dt>•</dt> 
<dd><b>-x</b>, <b>--nonce-tpm</b>:</dd>
</dl> <p>Enable the comparison of the current session’s nonceTPM to ensure the validity of the policy authorization is limited to the current session.</p> <dl> 
<dt>•</dt> 
<dd><b>-q</b>, <b>--qualification</b>=<i>FILE_OR_HEX_STR</i>:</dd>
</dl> <p>Optional, the policy qualifier data that the signer can choose to include in the signature. Can be either a hex string or path.</p> <dl> 
<dt>•</dt> 
<dd><b>--cphash</b>=<i>FILE</i></dd>
</dl> <p>File path to record the hash of the command parameters. This is commonly termed as cpHash. NOTE: When this option is selected, The tool will not actually execute the command, it simply returns a cpHash to be used in an audit or a policycphash.</p> <dl> 
<dt>•</dt> 
<dd><b>ARGUMENT</b> the command line argument specifies the <i>AUTH</i> to be set for the object specified with <b>-c</b>.</dd>
</dl> <h3>References</h3> <h2>Context Object Format</h2>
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
<p>specifying <i>AUTH</i>.</p> <h2>COMMON OPTIONS</h2>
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
<p><b>NOTE</b>: abrmd and tabrmd are synonymous. the various known TCTI modules.</p> <h2>EXAMPLES</h2>
<p>Associate auth value of a sealing object to the owner hierarchy password. * Start a trial auth session and run <b>tpm2_policysecret</b>(1) to create policy that can only be satisfied if owner hierarchy auth value is supplied. * Start a real policy session and provide the owner hierarchy auth value. * Provide the session input where in the policysecret for owner hierarchy auth was satisfied to the unseal tool. * If the policy was satisfied unsealing should succeed.</p> <h3>Generate a policy that binds to the secret of the owner hiearchy</h3>
<dl> 
 
<dd> <pre>tpm2_startauthsession -S session.ctx
tpm2_policysecret -S session.ctx -c o -L secret.policy
tpm2_flushcontext session.ctx
    </pre> </dd>
</dl> <h3>Create a TPM object using the policy</h3>
<dl> 
 
<dd> <pre>tpm2_createprimary -Q -C o -g sha256 -G rsa -c prim.ctx
tpm2_create -Q -g sha256 -u sealing_key.pub -r sealing_key.priv -i- \
  -C prim.ctx -L secret.policy &lt;&lt;&lt; &quot;SEALED-SECRET&quot;
tpm2_load -C prim.ctx -u sealing_key.pub -r sealing_key.priv \
  -c sealing_key.ctx
    </pre> </dd>
</dl> <h3>Satisfy the policy and unseal the secret</h3>
<dl> 
 
<dd> <pre>tpm2_startauthsession --policy-session -S session.ctx
tpm2_policysecret -S session.ctx -c o -L secret.policy
tpm2_unseal -p &quot;session:session.ctx&quot; -c sealing_key.ctx
SEALED-SECRET
tpm2_flushcontext session.ctx
    </pre> </dd>
</dl> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>Limitations</h2>
<p>It expects a session to be already established via <b>tpm2_startauthsession</b>(1) and requires one of the following:</p>
<ul> <li>direct device access</li> <li>extended session support with <b>tpm2-abrmd</b>.</li>
</ul>
<p>Without it, most resource managers <b>will not</b> save session state between command invocations.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
