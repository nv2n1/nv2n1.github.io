---
title: "tpm2_startauthsession(1)"
name: "tpm2_startauthsession"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_startauthsession/"
description: "tpm2_startauthsession(1) – Start a session with the TPM."
---

<p><b>tpm2_startauthsession</b>(1) - Start a session with the TPM.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_startauthsession [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_startauthsession</b>(1) - Starts a session with the TPM. The default is to start a <i>trial</i> session unless the <b>-a</b> option is specified. Saves the policy session data to a file. This file can then be used in subsequent tools that can use a policy file for authorization or policy events.</p>
<p>This will not work with resource managers (RMs) outside of <a href="https://github.com/tpm2-software/tpm2-abrmd">tpm2-abrmd</a>, as most RMs will flush session handles when a client disconnects from the IPC channel. However, when using a RM without the session gapping feature, one can use the command TCTI to keep the connection open.</p>
<p>The first step is to create a socket listener that uses tpm2_send:</p>
<dl> 
 
<dd> <pre>mknod &quot;$HOME/backpipe&quot; p
<b>while</b> [ 1 ]<b>;</b> <b>do</b> tpm2_send 0&lt;&quot;$HOME/backpipe&quot; <b>|</b> nc -lU &quot;$HOME/sock&quot; 1&gt;&quot;$HOME/backpipe&quot;<b>;</b> <b>done</b><b>;</b>
    </pre> </dd>
</dl>
<p>The next step is to use the command TCTI and netcat (nc) to send data to the socket.</p>
<dl> 
 
<dd> <pre>tpm2_startauthsession --tcti=&quot;cmd:nc -q 0 -U $HOME/sock&quot; &lt;options&gt;
    </pre> </dd>
</dl>
<p>When finishing ensure to kill the listener. For commands executed with the command tcti against the listener, one will need to manage transient handles. The simplest way is to add a flush after each command: tpm2_flushcontext --tcti=&quot;cmd:nc -q 0 -U $HOME/sock&quot; -t</p>
<p>Note: This example uses UNIX sockets, since the socket is controlled with Linux access controls. Using a port is not recommended as it’s either open to any user on the system (localhost) or bound to a network card and exposed to the network.</p>
<p>This will work with direct TPM access, but note that internally this calls a <i>ContextSave</i> and a <i>ContextLoad</i> on the session handle, thus the session <b>cannot</b> be saved/loaded again.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--policy-session</b>:</dd>
</dl> <p>Start a policy session of type <b>TPM_SE_POLICY</b>. Default without this option is <b>TPM_SE_TRIAL</b>.</p>
<p><b>NOTE</b>: A <i>trial</i> session is used when building a policy and a <i>policy</i> session is used when authenticating with a policy.</p> <dl> 
<dt>•</dt> 
<dd><b>--audit-session</b>:</dd>
</dl> <p>Start an HMAC session to be used as an audit session. Default without this option is <b>TPM2_SE_TRIAL</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>--hmac-session</b>:</dd>
</dl> <p>Start an HMAC session of type <b>TPM_SE_HMAC</b>. Default without this option is <b>TPM2_SE_TRIAL</b>.</p> <dl> 
<dt>•</dt> 
<dd><b>-g</b>, <b>--hash-algorithm</b>=<i>ALGORITHM</i>:</dd>
</dl> <p>The hash algorithm used in computation of the policy digest.</p> <dl> 
<dt>•</dt> 
<dd><b>-G</b>, <b>--key-algorithm</b>=<i>ALGORITHM</i>:</dd>
</dl> <p>The symmetric algorithm used in parameter encryption/decryption.</p> <dl> 
<dt>•</dt> 
<dd><b>-c</b>, <b>--key-context</b>=<i>OBJECT</i>:</dd>
</dl> <p>Set the tpmkey and bind objects to be the same. Session parameter encryption is turned on. Session parameter decryption is turned on. Parameter encryption/decryption symmetric-key set to AES-CFB.</p> <dl> 
<dt>•</dt> 
<dd><b>-S</b>, <b>--session</b>=<i>FILE</i>:</dd>
</dl> <p>The name of the policy session file, required.</p> <dl> 
<dt>•</dt> 
<dd><b>--bind-context</b>=<i>FILE</i>:</dd>
</dl> <p>Set the bind object. Session parameter encryption is off. Use <b>tpm2_sessionconfig</b> to turn on. Session parameter decryption is off. Use <b>tpm2_sessionconfig</b> to turn on. Parameter encryption/decryption symmetric-key set to AES-CFB.</p> <dl> 
<dt>•</dt> 
<dd><b>--bind-auth</b>=<i>AUTH</i>:</dd>
</dl> <p>Set the authorization value for the bind object.</p> <dl> 
<dt>•</dt> 
<dd><b>--tpmkey-context</b>=<i>FILE</i>:</dd>
</dl> <p>Set the tpmkey object. Session parameter encryption is off. Use <b>tpm2_sessionconfig</b> to turn on. Session parameter decryption is off. Use <b>tpm2_sessionconfig</b> to turn on. Parameter encryption/decryption symmetric-key set to AES-CFB.</p> <dl> 
<dt>•</dt> 
<dd><b>-n</b>, <b>--name</b>=<i>FILE</i></dd>
</dl> <p>A name file as output from a tool like tpm2_readpublic(1) -n option. The name file can be used to <b>verify</b> a persistent handle input for the --tpmkey-context, -c, and --key-context options. Verification that the object referenced by a peristent handle, e.g 0x81000000, is the key expected prevents attackers from performing a man-in-the-middle attack on session traffic.</p> <h3>References</h3> <h2>Context Object Format</h2>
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
<p><b>NOTE</b>: abrmd and tabrmd are synonymous. the various known TCTI modules. # EXAMPLES</p> <h3>Start a <i>trial</i> session and save the session data to a file</h3>
<dl> 
 
<dd> <pre>tpm2_startauthsession -S mysession.ctx
    </pre> </dd>
</dl> <h3>Start a <i>policy</i> session and save the session data to a file</h3>
<dl> 
 
<dd> <pre>tpm2_startauthsession --policy-session -S mysession.ctx
    </pre> </dd>
</dl> <h3>Start an encrypted and bound <i>policy</i> session and save the session data to a file</h3>
<dl> 
 
<dd> <pre>tpm2_createprimary -c primary.ctx
tpm2_startauthsession --policy-session -c primary.ctx -S mysession.ctx
    </pre> </dd>
</dl> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
