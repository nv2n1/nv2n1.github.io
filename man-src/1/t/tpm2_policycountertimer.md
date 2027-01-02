---
title: "tpm2_policycountertimer(1)"
name: "tpm2_policycountertimer"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_policycountertimer/"
description: "tpm2_policycountertimer(1) – Enables policy authorization by evaluating the comparison operation on the TPM parameters time, clock, reset count, restart count and TPM clock safe flag."
---

<p><b>tpm2_policycountertimer</b>(1) - Enables policy authorization by evaluating the comparison operation on the TPM parameters time, clock, reset count, restart count and TPM clock safe flag.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_policycountertimer [OPTIONS] [ARGUMENT]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_policycountertimer</b>(1) - Enables policy authorization by evaluating the comparison operation on the TPM parameters time, clock, reset count, restart count and TPM clock safe flag. If time/clock, it is input as milliseconds value. The parameter and the value is given as a command line argument as below:</p>
<dl> 
 
<dd> <pre>tpm2_policycountertimer -S session.ctx safe
tpm2_policycountertimer -S session.ctx clock=&lt;N ms&gt;
tpm2_policycountertimer -S session.ctx time=&lt;N ms&gt;
tpm2_policycountertimer -S session.ctx resets=&lt;N&gt;
tpm2_policycountertimer -S session.ctx restarts=&lt;N&gt;
    </pre> </dd>
</dl>
<p>By default comparison tests for equality and also by default it tests for time.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-L</b>, <b>--policy</b>=<i>FILE</i>:</dd>
</dl> <p>File to save the policy digest.</p> <dl> 
<dt>•</dt> 
<dd><b>-S</b>, <b>--session</b>=<i>FILE</i>:</dd>
</dl> <p>The policy session file generated via the <b>-S</b> option to <b>tpm2_startauthsession</b> or saved off of a previous tool run.</p> <dl> 
<dt>•</dt> 
<dd><b>–eq</b></dd>
</dl> <p>if value of current time in the TPM = value of specified input time.</p> <dl> 
<dt>•</dt> 
<dd><b>–neq</b></dd>
</dl>
<p>if value of current time in the TPM != value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–sgt</b></dd>
</dl>
<p>if signed value of current time in the TPM &gt; signed value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–ugt</b></dd>
</dl>
<p>if unsigned value of current time in the TPM &gt; unsigned value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–slt</b></dd>
</dl>
<p>if signed value of current time in the TPM &lt; signed value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–ult</b></dd>
</dl>
<p>if unsigned value of current time in the TPM &lt; unsigned value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–sge</b></dd>
</dl>
<p>if signed value of current time in the TPM &gt;= signed value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–uge</b></dd>
</dl>
<p>if unsigned value of current time in the TPM &gt;= unsigned value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–sle</b></dd>
</dl>
<p>if signed value of current time in the TPM &lt;= unsigned value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–ule</b></dd>
</dl>
<p>if unsigned value of current time in the TPM &lt;= unsigned value of specified input time.</p>
<dl> 
<dt>•</dt> 
<dd><b>–bs</b></dd>
</dl> <p>if all bits set in value of current time in the TPM are set in value of specified input time.</p> <dl> 
<dt>•</dt> 
<dd><b>–bc</b></dd>
</dl> <p>if all bits set in value of current time in the TPM are clear in value of specified input time.</p> <dl> 
<dt>•</dt> 
<dd><b>--cphash</b>=<i>FILE</i></dd>
</dl> <p>File path to record the hash of the command parameters. This is commonly termed as cpHash. NOTE: When this option is selected, The tool will not actually execute the command, it simply returns a cpHash.</p> <h3>References</h3> <h2>COMMON OPTIONS</h2>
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
<p>Create a sealing object with an authorization policy that evaluates only for first minute of TPM restart.</p> <h3>Create the policy and the sealing object</h3>
<dl> 
 
<dd> <pre>tpm2_startauthsession -S session.ctx
tpm2_policycountertimer -S session.ctx -L policy.countertimer --ult 60000
tpm2_flushcontext session.ctx
tpm2_createprimary -C o -c prim.ctx -Q
echo &quot;SUPERSECRET&quot; <b>|</b> \
tpm2_create -Q -u key.pub -r key.priv -i- -C prim.ctx \
-L policy.countertimer -a &quot;fixedtpm|fixedparent&quot; -c key.ctx
    </pre> </dd>
</dl> <h3>Unsealing should work in the first minute after TPM restart</h3>
<dl> 
 
<dd> <pre>tpm2_startauthsession -S session.ctx --policy-session
tpm2_policycountertimer -S session.ctx --ult 60000
tpm2_unseal -c key.ctx -p session:session.ctx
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
