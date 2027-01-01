---
title: "stapbpf(8)"
name: "stapbpf"
section: "8"
letter: "s"
url: "/docs/linux/man/8-stapbpf/"
description: "stapbpf – systemtap bpf runtime"
---

<p>stapbpf – systemtap bpf runtime</p>

 <h2>SYNOPSIS</h2>
<pre><code>stapbpf [ OPTIONS ] MODULE</code></pre><h2>DESCRIPTION</h2>
<p>The <i>stapbpf</i> program is the BPF back-end of the Systemtap tool. It expects a bpf-elf file produced by the front-end <i>stap</i> tool, when run with <i>--runtime=bpf</i>.</p>

<p>Splitting the systemtap tool into a front-end and a back-end allows a user to compile a systemtap script on a development machine that has the debugging information needed to compile the script and then transfer the resulting shared object to a production machine that doesn't have any development tools or debugging information installed.</p>
<p>Please refer to <i><a href="/docs/linux/man/7-stappaths/">stappaths</a></i>(7) for the version number, or run</p>
<p> $ rpm -q systemtap # (for Fedora/RHEL) <br/> $ apt-get -v systemtap # (for Ubuntu)</p>
 <h2>OPTIONS</h2>
<p>The <i>stapbpf</i> program supports the following options. Any other option prints a list of supported options.</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version number and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Suppress warnings from the script.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help message.</dd> 
<dt><b>-x PID</b></dt> 
<dd>The '_stp_target' variable will be set to PID.</dd> 
<dt><b>-o FILE</b></dt> 
<dd>Send output to FILE.  </dd>
</dl> <h2>ARGUMENTS</h2>
<p><b>MODULE</b> is the path of a bpf-elf file produced by the front-end <i>stap</i> tool, when run with <i>--runtime=bpf</i>.</p>
 <h2>EXAMPLES</h2>
<p>Here is a very basic example of how to generate a <i>stapbpf</i> module. First, use <i>stap</i> to compile a script. The <i>stap</i> program will report the name of the resulting module in the current working directory.</p>
<p> $ stap --runtime=bpf -p4 -e 'probe begin { printf(&quot;Hello World!\n&quot;); exit() }' <br/> stap_28784.bo</p>
<p>Run <i>stapbpf</i> with the pathname to the module as an argument.</p>
<p> $ stapbpf ./stap_28784.bo <br/> Hello World!</p>
<p>If the <i>-p4</i> option is omitted, <i>stap</i> will invoke <i>stapbpf</i> automatically.</p>
 <h2>LIMITATIONS</h2>
<p>This runtime is in an early stage of development and it currently lacks support for a number of features available in the default runtime. A subset of the following probe points is supported:</p>

 <pre>begin
end
kernel.*
process.*
timer.*
perf.*
procfs.*</pre>
<p>In general, probes based on the kprobes, uprobes, tracepoint and perf infrastructures are supported. See <i>stapprobes</i>(3stap) for more information on the probe points and which tracing infrastructures they are based on.</p>
<p><b>for</b> loops, <b>foreach</b> loops and <b>while</b> loops are usable only in <b>begin</b> and <b>end</b> probes. <b>try</b> statements are not supported.</p>
<p>There is limited support for string operations. String variables and literals are limited to 64 characters, except for <b>printf</b> format strings, which are limited to 256 characters.</p>
<p>A subset of the statistical aggregate functionality is available, with support only for the <i>@count()</i>, <i>@sum()</i>, <i>@avg()</i> extractor functions.</p>
<p>The name of the bpf-elf file produced by the front-end <i>stap</i> tool should not be changed.</p>
 <h2>SAFETY AND SECURITY</h2>
<p>See the <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1) manual page for additional information on safety and security.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap), <i><a href="/docs/linux/man/8-staprun/">staprun</a></i>(8), <i>stapex</i>(3stap)</p>
 <h2>BUGS</h2>
<p>Use the Bugzilla link of the project web page or our mailing list. <b>http://sourceware.org/systemtap/</b>, <b>&lt;systemtap@sourceware.org&gt;</b>.</p>
