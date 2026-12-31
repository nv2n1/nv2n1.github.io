---

title: "acpiexec(1)"
name: "acpiexec"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpiexec/"
description: "acpiexec – ACPI AML execution and debug utility"
---

<p>acpiexec – ACPI AML execution and debug utility</p> <h2>SYNOPSIS</h2>
<pre><code>acpiexec [&lt;option&gt;...] &lt;aml-file&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>acpiexec</b> command. The option list is taken from the acpiexec interactive help.</p>
<p><b>acpiexec</b> provides a simulated execution environment for AML code so that it can be more easily tested and debugged.</p>
<p>Much more detailed documentation may be found at http://www.acpica.org/documentation/.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-?</b></dt> 
<dd>Display the help message</dd> 
<dt><b>-b command-line</b></dt> 
<dd>Batch mode command line execution (cmd1;cmd2;...)</dd> 
<dt><b>-M [&lt;method&gt;]</b></dt> 
<dd>Batch mode method execution (Default: MAIN)</dd> 
<dt><b>-da</b></dt> 
<dd>Disable method abort on error</dd> 
<dt><b>-di</b></dt> 
<dd>Disable execution of _STA/_INI methods during init</dd> 
<dt><b>-do</b></dt> 
<dd>Disable Operation Region address simulation</dd> 
<dt><b>-dr</b></dt> 
<dd>Disable repair of method return values</dd> 
<dt><b>-dt</b></dt> 
<dd>Disable allocation tracking (performance)</dd> 
<dt><b>-ef</b></dt> 
<dd>Enable display of final memory statistics</dd> 
<dt><b>-ei</b></dt> 
<dd>Enable additional tests for ACPICA interfaces</dd> 
<dt><b>-em</b></dt> 
<dd>Enable interpreter Serialized mode</dd> 
<dt><b>-es</b></dt> 
<dd>Enable interpreter Slack mode</dd> 
<dt><b>-et</b></dt> 
<dd>Enable debug semaphore timeour</dd> 
<dt><b>-f &lt;value&gt;</b></dt> 
<dd>Operation Region initialization fill value</dd> 
<dt><b>-r</b></dt> 
<dd>Use hardware-reduced FADT V5</dd> 
<dt><b>-vi</b></dt> 
<dd>Verbose initialization output</dd> 
<dt><b>-vr</b></dt> 
<dd>Verbose region handler output</dd> 
<dt><b>-x &lt;debug-level&gt;</b></dt> 
<dd>Debug output level  </dd>
</dl> <h2>AUTHOR</h2>
<p>acpiexec was written by Robert Moore &lt;robert.moore@intel.com&gt;.</p>
<p>This manual page was written by Al Stone &lt;ahs3@redhat.com&gt; for the Fedora project (but may be used by others).</p>
