---
title: "tpm2_policynv(1)"
name: "tpm2_policynv"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_policynv/"
description: "tpm2_policynv(1) – Evaluates policy authorization by comparing a specified value against the contents in the specified NV Index."
---

<p><b>tpm2_policynv</b>(1) - Evaluates policy authorization by comparing a specified value against the contents in the specified NV Index.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_policynv [OPTIONS] [ARGUMENT] [ARGUMENT]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_policynv</b>(1) - This command evaluates policy authorization by comparing the contents written to an NV index against the one specified in the tool options. The tool takes two arguments - (1) The NV index specified as raw handle or an offset value to the nv handle range “TPM2_HR_NV_INDEX” and (2) Comparison operator for magnitude comparison and or bit test operations. In the specification the NV index holding the data is called operandA and the data that the user specifies to compare is called operandB. The comparison operator can be specified as follows: * “eq” if operandA = operandB * “neq” if operandA != operandB * “sgt” if signed operandA &gt; signed operandB * “ugt” if unsigned operandA &gt; unsigned operandB * “slt” if signed operandA &lt; signed operandB * “ult” if unsigned operandA &lt; unsigned operandB * “sge” if signed operandA &gt;= signed operandB * “uge” if unsigned operandA &gt;= unsigned operandB * “sle” if signed operandA &lt;= unsigned operandB * “ule” if unsigned operandA &lt;= unsigned operandB * “bs” if all bits set in operandA are set in operandB * “bc” if all bits set in operandA are clear in operandB</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-C</b>, <b>--hierarchy</b>=<i>OBJECT</i>:</dd>
</dl> <p>Specifies the hierarchy used to authorize. Supported options are:</p>
<ul> <li><b>o</b> for <b>TPM_RH_OWNER</b></li> <li><b>p</b> for <b>TPM_RH_PLATFORM</b></li> <li><b></b><b>&lt;num&gt;</b><b></b> where a hierarchy handle or nv-index may be used.</li>
</ul>
<p>When <b>-C</b> isn’t explicitly passed the index handle will be used to authorize against the index. The index auth value is set via the <b>-p</b> option to <b>tpm2_nvdefine</b>(1).</p> <dl> 
<dt>•</dt> 
<dd><b>-P</b>, <b>--auth</b>=<i>AUTH</i>:</dd>
</dl> <p>Specifies the authorization value for the hierarchy.</p> <dl> 
<dt>•</dt> 
<dd><b>-L</b>, <b>--policy</b>=<i>FILE</i>:</dd>
</dl> <p>File to save the policy digest.</p> <dl> 
<dt>•</dt> 
<dd><b>-S</b>, <b>--session</b>=<i>FILE</i>:</dd>
</dl> <p>The policy session file generated via the <b>-S</b> option to <b>tpm2_startauthsession</b> or saved off of a previous tool run.</p> <dl> 
<dt>•</dt> 
<dd><b>--offset</b>=<i>NATURAL_NUMBER</i>:</dd>
</dl> <p>The offset within the NV index to start comparing at. The size of the data starting at offset and ending at size of NV index shall not exceed the size of the operand specified in the options.</p> <dl> 
<dt>•</dt> 
<dd><b>--cphash</b>=<i>FILE</i></dd>
</dl> <p>File path to record the hash of the command parameters. This is commonly termed as cpHash. NOTE: When this option is selected, The tool will not actually execute the command, it simply returns a cpHash.</p> <dl> 
<dt>•</dt> 
<dd><b>-i</b>, <b>--input</b>=<i>FILE</i>:</dd>
</dl> <p>Specifies the input file with data to compare to NV Index contents. In the standard specification, this is termed as operand or operandB more specifically . It can be specified as a file input or stdin if option value is a “-”.</p> <h3>References</h3> <h2>COMMON OPTIONS</h2>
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
<p>Test if NV index content value is equal to an input number. To do this we first create an NV index of size 1 byte and write a value. Eg. 0xAA. Next we attempt to create a policy that becomes valid if the equality comparison operation of the NV index content against the one specified in the tool options.</p> <h3>Define the test NV Index and write the value 0xAA to it</h3>
<dl> 
 
<dd> <pre>nv_test_index=0x01500001
tpm2_nvdefine -C o -p nvpass $nv_test_index -a &quot;authread|authwrite&quot; -s 1
echo &quot;aa&quot; <b>|</b> xxd -r -p <b>|</b> tpm2_nvwrite -P nvpass -i- $nv_test_index
    </pre> </dd>
</dl> <h3>Attempt defining policynv with wrong comparison value specified in options.</h3>
<dl> 
 
<dd> <pre>tpm2_startauthsession -S session.ctx --policy-session
<i>### This should fail</i>
echo 0xBB <b>|</b> tpm2_policynv -S session.ctx -L policy.nv -i- 0x1500001 eq -P nvpass
tpm2_flushcontext session.ctx
    </pre> </dd>
</dl> <h3>Attempt defining policynv with right comparison value specified in options.</h3>
<dl> 
 
<dd> <pre>tpm2_startauthsession -S session.ctx --policy-session
<i>### This should pass</i>
echo 0xAA <b>|</b> tpm2_policynv -S session.ctx -L policy.nv -i- 0x1500001 eq -P nvpass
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
