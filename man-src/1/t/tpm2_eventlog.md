---
title: "tpm2_eventlog(1)"
name: "tpm2_eventlog"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpm2_eventlog/"
description: "tpm2_eventlog(1) – Display tpm2 event log."
---

<p><b>tpm2_eventlog</b>(1) - Display tpm2 event log.</p> <h2>SYNOPSIS</h2>
<pre><code>tpm2_eventlog [ARGUMENT]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpm2_eventlog</b>(1) - Parse a binary TPM2 event log. The event log may be passed to the tool as the final positional parameter. If this parameter is omitted the tool will return an error. The format of this log documented in the “TCG PC Client Platform Firmware Profile Specification”.</p> <h2>OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>--eventlog-version</b>=<i>NATURAL_NUMBER</i>:</dd>
</dl> <p>Specifies the yaml version of parsed event log. Currently version 1 and 2 are supported. The default is 1.</p> <dl> 
<dt>•</dt> 
<dd><b>ARGUMENT</b> The command line argument is the path to a binary TPM2 eventlog.</dd>
</dl> <h3>References</h3> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to many programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help=[man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <a href="/docs/linux/man/1-man/">man</a>(1) for more details.</p> <ul> <li><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</li> <li><b>-V</b>, <b>--verbose</b>: Increase the information that the tool prints to the console during its execution. When using this option the file and line number are printed.</li> <li><b>-Q</b>, <b>--quiet</b>: Silence normal tool output to stdout.</li> <li><b>-Z</b>, <b>--enable-errata</b>: Enable the application of errata fixups. Useful if an errata fixup needs to be applied to commands sent to the TPM. Defining the environment TPM2TOOLS_ENABLE_ERRATA is equivalent.</li> <li><b>-R</b>, <b>--autoflush</b>: Enable autoflush for transient objects created by the command. If a parent object is loaded from a context file also the transient parent object will be flushed. Autoflush can also be activated if the environment variable TPM2TOOLS_AUTOFLUSH is is set to yes or true. information many users may expect.</li>
</ul> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre><i># display eventlog from provided file</i>
tpm2_eventlog eventlog.bin
    </pre> </dd>
</dl> <h2>Returns</h2>
<p>Tools can return any of the following codes:</p>
<ul> <li>0 - Success.</li> <li>1 - General non-specific error.</li> <li>2 - Options handling error.</li> <li>3 - Authentication error.</li> <li>4 - TCTI related error.</li> <li>5 - Non supported scheme. Applicable to tpm2_testparams.</li>
</ul> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
