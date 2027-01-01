---
title: "stapprobes(3)"
name: "stapprobes"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stapprobes/"
description: "stapprobes – systemtap probe points"
---

<p>stapprobes – systemtap probe points</p>

 <h2>DESCRIPTION</h2>
<p>The following sections enumerate the variety of probe points supported by the systemtap translator, and some of the additional aliases defined by standard tapset scripts. Many are individually documented in the <i>3stap</i> manual section, with the <i>probe::</i> prefix.</p>
 <h2>SYNTAX</h2> <pre><b>probe</b> PROBEPOINT [<b>,</b> PROBEPOINT] <b>{</b> [STMT ...] <b>}</b></pre>
<p>A probe declaration may list multiple comma-separated probe points in order to attach a handler to all of the named events. Normally, the handler statements are run whenever any of events occur. Depending on the type of probe point, the handler statements may refer to context variables (denoted with a dollar-sign prefix like $foo) to read or write state. This may include function parameters for function probes, or local variables for statement probes.</p>
<p>The syntax of a single probe point is a general dotted-symbol sequence. This allows a breakdown of the event namespace into parts, somewhat like the Domain Name System does on the Internet. Each component identifier may be parametrized by a string or number literal, with a syntax like a function call. A component may include a &quot;*&quot; character, to expand to a set of matching probe points. It may also include &quot;**&quot; to match multiple sequential components at once. Probe aliases likewise expand to other probe points.</p>
<p>Probe aliases can be given on their own, or with a suffix. The suffix attaches to the underlying probe point that the alias is expanded to. For example,</p>
 <pre>syscall.read.return.maxactive(10)</pre><p>expands to</p>
 <pre>kernel.function(&quot;sys_read&quot;).return.maxactive(10)</pre><p>with the component <i>maxactive(10)</i> being recognized as a suffix.</p>
<p>Normally, each and every probe point resulting from wildcard- and alias-expansion must be resolved to some low-level system instrumentation facility (e.g., a kprobe address, marker, or a timer configuration), otherwise the elaboration phase will fail.</p>
<p>However, a probe point may be followed by a &quot;?&quot; character, to indicate that it is optional, and that no error should result if it fails to resolve. Optionalness passes down through all levels of alias/wildcard expansion. Alternately, a probe point may be followed by a &quot;!&quot; character, to indicate that it is both optional and sufficient. (Think vaguely of the Prolog cut operator.) If it does resolve, then no further probe points in the same comma-separated list will be resolved. Therefore, the &quot;!&quot; sufficiency mark only makes sense in a list of probe point alternatives.</p>
<p>Additionally, a probe point may be followed by a &quot;if (expr)&quot; statement, in order to enable/disable the probe point on-the-fly. With the &quot;if&quot; statement, if the &quot;expr&quot; is false when the probe point is hit, the whole probe body including alias's body is skipped. The condition is stacked up through all levels of alias/wildcard expansion. So the final condition becomes the logical-and of conditions of all expanded alias/wildcard. The expressions are necessarily restricted to global variables.</p>
<p>These are all <b>syntactically</b> valid probe points. (They are generally <b>semantically</b> invalid, depending on the contents of the tapsets, and the versions of kernel/user software installed.)</p>

 <pre>kernel.function(&quot;foo&quot;).return
process(&quot;/bin/vi&quot;).statement(0x2222)
end
syscall.*
syscall.*.return.maxactive(10)
syscall.{open,close}
sys**open
kernel.function(&quot;no_such_function&quot;) ?
module(&quot;awol&quot;).function(&quot;no_such_function&quot;) !
signal.*? if (switch)
kprobe.function(&quot;foo&quot;)</pre>
<p>Probes may be broadly classified into &quot;synchronous&quot; and &quot;asynchronous&quot;. A &quot;synchronous&quot; event is deemed to occur when any processor executes an instruction matched by the specification. This gives these probes a reference point (instruction address) from which more contextual data may be available. Other families of probe points refer to &quot;asynchronous&quot; events such as timers/counters rolling over, where there is no fixed reference point that is related. Each probe point specification may match multiple locations (for example, using wildcards or aliases), and all them are then probed. A probe declaration may also contain several comma-separated specifications, all of which are probed.</p>
<p>Brace expansion is a mechanism which allows a list of probe points to be generated. It is very similar to shell expansion. A component may be surrounded by a pair of curly braces to indicate that the comma-separated sequence of one or more subcomponents will each constitute a new probe point. The braces may be arbitrarily nested. The ordering of expanded results is based on product order.</p>
<p>The question mark (?), exclamation mark (!) indicators and probe point conditions may not be placed in any expansions that are before the last component.</p>
<p>The following is an example of brace expansion.</p>

 <pre>syscall.{write,read}
# Expands to
syscall.write, syscall.read
{kernel,module(&quot;nfs&quot;)}.function(&quot;nfs*&quot;)!
# Expands to
kernel.function(&quot;nfs*&quot;)!, module(&quot;nfs&quot;).function(&quot;nfs*&quot;)!</pre>
 <h2>DWARF DEBUGINFO</h2>
<p>Resolving some probe points requires DWARF debuginfo or &quot;debug symbols&quot; for the <i>specific program</i> being instrumented. For some others, DWARF is automatically synthesized on the fly from source code header files. For others, it is not needed at all. Since a systemtap script may use any mixture of probe points together, the union of their DWARF requirements has to be met on the computer where script compilation occurs. (See the <i>--use-server</i> option and the <b><a href="/docs/linux/man/8-stap-server/">stap-server</a>(8)</b> man page for information about the remote compilation facility, which allows these requirements to be met on a different machine.)</p>
<p>The following point lists many of the available probe point families, to classify them with respect to their need for DWARF debuginfo for the specific program for that probe point.</p>

<table> <tr> <td><b>DWARF</b></td> <td>NON-DWARF</td> <td>SYMBOL-TABLE</td> </tr> <tr> </tr> <tr> <td>kernel.function, .statement</td> <td>kernel.mark</td> <td>kernel.function<i>*</i></td> </tr> <tr> <td>module.function, .statement</td> <td>process.mark, process.plt</td> <td>module.function<i>*</i></td> </tr> <tr> <td>process.function, .statement</td> <td>begin, end, error, never</td> <td>process.function<i>*</i></td> </tr> <tr> <td>process.mark<i>*</i></td> <td>timer</td> </tr> <tr> </tr> <tr> <td>python2, python3</td> <td>procfs</td> </tr> <tr> <td>debuginfod</td> <td>kernel.statement.absolute</td> </tr> <tr> <td></td> <td>kernel.data</td> </tr> <tr> <td><b>AUTO-GENERATED-DWARF</b></td> <td>kprobe.function</td> </tr> <tr> <td>kernel.trace</td> <td>process.statement.absolute</td> </tr> <tr> <td></td> <td>process.begin, .end</td> </tr> <tr> <td></td> <td>netfilter</td> </tr> <tr> <td></td> <td>java</td> </tr>
</table>

<p>The probe types marked with <i>*</i> asterisks mark fallbacks, where systemtap can sometimes infer subset or substitute information. In general, the more symbolic / debugging information available, the higher quality probing will be available.</p>

 <h2>ON-THE-FLY ARMING</h2>
<p>The following types of probe points may be armed/disarmed on-the-fly to save overheads during uninteresting times. Arming conditions may also be added to other types of probes, but will be treated as a wrapping conditional and won't benefit from overhead savings.</p>

<table> <tr> <td><b>DISARMABLE</b></td> <td>exceptions</td> </tr> <tr> <td>kernel.function, kernel.statement</td> </tr> <tr> <td>module.function, module.statement</td> </tr> <tr> <td>process.*.function, process.*.statement</td> </tr> <tr> <td>process.*.plt, process.*.mark</td> </tr> <tr> <td>timer.</td> <td>timer.profile</td> </tr> <tr> <td>java</td> </tr>
</table>
 <h2>PROBE POINT FAMILIES</h2> <h3>BEGIN/END/ERROR</h3>
<p>The probe points <i>begin</i> and <i>end</i> are defined by the translator to refer to the time of session startup and shutdown. All &quot;begin&quot; probe handlers are run, in some sequence, during the startup of the session. All global variables will have been initialized prior to this point. All &quot;end&quot; probes are run, in some sequence, during the <i>normal</i> shutdown of a session, such as in the aftermath of an <i>exit ()</i> function call, or an interruption from the user. In the case of an error-triggered shutdown, &quot;end&quot; probes are not run. There are no target variables available in either context.</p>
<p>If the order of execution among &quot;begin&quot; or &quot;end&quot; probes is significant, then an optional sequence number may be provided:</p>

 <pre>begin(N)
end(N)</pre>
<p>The number N may be positive or negative. The probe handlers are run in increasing order, and the order between handlers with the same sequence number is unspecified. When &quot;begin&quot; or &quot;end&quot; are given without a sequence, they are effectively sequence zero.</p>
<p>The <i>error</i> probe point is similar to the <i>end</i> probe, except that each such probe handler run when the session ends after errors have occurred. In such cases, &quot;end&quot; probes are skipped, but each &quot;error&quot; probe is still attempted. This kind of probe can be used to clean up or emit a &quot;final gasp&quot;. It may also be numerically parametrized to set a sequence.</p>
 <h3>NEVER</h3>
<p>The probe point <i>never</i> is specially defined by the translator to mean &quot;never&quot;. Its probe handler is never run, though its statements are analyzed for symbol / type correctness as usual. This probe point may be useful in conjunction with optional probes.</p>
 <h3>SYSCALL and ND_SYSCALL</h3>
<p>The <i>syscall.*</i> and <i>nd_syscall.*</i> aliases define several hundred probes, too many to detail here. They are of the general form:</p>

 <pre>syscall.NAME
nd_syscall.NAME
syscall.NAME.return
nd_syscall.NAME.return</pre>
<p>Generally, a pair of probes are defined for each normal system call as listed in the <i><a href="/docs/linux/man/2-syscalls/">syscalls</a>(2)</i> manual page, one for entry and one for return. Those system calls that never return do not have a corresponding <i>.return</i> probe. The nd_* family of probes are about the same, except it uses <b>non-DWARF</b> based searching mechanisms, which may result in a lower quality of symbolic context data (parameters), and may miss some system calls. You may want to try them first, in case kernel debugging information is not immediately available.</p>
<p>Each probe alias provides a variety of variables. Looking at the tapset source code is the most reliable way. Generally, each variable listed in the standard manual page is made available as a script-level variable, so <i>syscall.open</i> exposes <i>filename</i>, <i>flags</i>, and <i>mode</i>. In addition, a standard suite of variables is available at most aliases:</p>
<dl> 
<dt><i>argstr</i></dt> 
<dd>A pretty-printed form of the entire argument list, without parentheses.</dd> 
<dt><i>name</i></dt> 
<dd>The name of the system call.</dd> 
<dt><i>retval</i></dt> 
<dd>For return probes, the raw numeric system-call result.</dd> 
<dt><i>retstr</i></dt> 
<dd>For return probes, a pretty-printed string form of the system-call result.</dd>
</dl>
<p>As usual for probe aliases, these variables are all initialized once from the underlying $context variables, so that later changes to $context variables are not automatically reflected. Not all probe aliases obey all of these general guidelines. Please report any bothersome ones you encounter as a bug. Note that on some kernel/userspace architecture combinations (e.g., 32-bit userspace on 64-bit kernel), the underlying $context variables may need explicit sign extension / masking. When this is an issue, consider using the tapset-provided variables instead of raw $context variables.</p>
<p>If debuginfo availability is a problem, you may try using the non-DWARF syscall probe aliases instead. Use the <i>nd_syscall.</i> prefix instead of <i>syscall.</i> The same context variables are available, as far as possible.</p>
<p><i>nd_syscall</i> probes on kernels that use syscall wrappers to pass arguments via pt_regs (currently 4.17+ on x86_64 and 4.19+ on aarch64) support syscall argument writing when guru mode is enabled. If a probe syscall parameter is modified in the probe body then immediately before the probe exits the parameter's current value will be written to pt_regs. This overwrites the previous value. <i>nd_syscall</i> probes also include two parameters for each of the syscall's string parameters. One holds a quoted version of the string passed to the syscall. The other holds an unquoted version of the string intended to be used when modifying the parameter. If the probe modifies the unquoted string variable then as the probe is about to exit the contents of this variable will be written to the user space buffer passed to the syscall. It is the user's responsibility to ensure that this buffer is large enough to hold the modified string and that it is located in a writable memory segment.</p>
 <h3>TIMERS</h3>
<p>There are two main types of timer probes: &quot;jiffies&quot; timer probes and time interval timer probes.</p>
<p>Intervals defined by the standard kernel &quot;jiffies&quot; timer may be used to trigger probe handlers asynchronously. Two probe point variants are supported by the translator:</p>

 <pre>timer.jiffies(N)
timer.jiffies(N).randomize(M)</pre>
<p>The probe handler is run every N jiffies (a kernel-defined unit of time, typically between 1 and 60 ms). If the &quot;randomize&quot; component is given, a linearly distributed random value in the range [-M..+M] is added to N every time the handler is run. N is restricted to a reasonable range (1 to around a million), and M is restricted to be smaller than N. There are no target variables provided in either context. It is possible for such probes to be run concurrently on a multi-processor computer.</p>
<p>Alternatively, intervals may be specified in units of time. There are two probe point variants similar to the jiffies timer:</p>

 <pre>timer.ms(N)
timer.ms(N).randomize(M)</pre>
<p>Here, N and M are specified in milliseconds, but the full options for units are seconds (s/sec), milliseconds (ms/msec), microseconds (us/usec), nanoseconds (ns/nsec), and hertz (hz). Randomization is not supported for hertz timers.</p>
<p>The actual resolution of the timers depends on the target kernel. For kernels prior to 2.6.17, timers are limited to jiffies resolution, so intervals are rounded up to the nearest jiffies interval. After 2.6.17, the implementation uses hrtimers for tighter precision, though the actual resolution will be arch-dependent. In either case, if the &quot;randomize&quot; component is given, then the random value will be added to the interval before any rounding occurs.</p>
<p>Profiling timers are also available to provide probes that execute on all CPUs at the rate of the system tick (CONFIG_HZ) or at a given frequency (hz). On some kernels, this is a one-concurrent-user-only or disabled facility, resulting in error -16 (EBUSY) during probe registration.</p>

 <pre>timer.profile.tick
timer.profile.freq.hz(N)</pre>
<p>Full context information of the interrupted process is available, making this probe suitable for a time-based sampling profiler.</p>
<p>It is recommended to use the tapset probe <i>timer.profile</i> rather than timer.profile.tick. This probe point behaves identically to timer.profile.tick when the underlying functionality is available, and falls back to using perf.sw.cpu_clock on some recent kernels which lack the corresponding profile timer facility.</p>
<p>Profiling timers with specified frequencies are only accurate up to around 100 hz. You may need to provide a larger value to achieve the desired rate.</p>
<p>Note that if a timer probe is set to fire at a very high rate and if the probe body is complex, succeeding timer probes can get skipped, since the time for them to run has already passed. Normally systemtap reports missed probes, but it will not report these skipped probes.</p>
 <h3>DWARF</h3>
<p>This family of probe points uses symbolic debugging information for the target kernel/module/program, as may be found in unstripped executables, or the separate <i>debuginfo</i> packages. They allow placement of probes logically into the execution path of the target program, by specifying a set of points in the source or object code. When a matching statement executes on any processor, the probe handler is run in that context.</p>
<p>Probe points in the DWARF family can be identified by the target kernel module (or user process), source file, line number, function name, or some combination of these.</p>
<p>Here is a list of DWARF probe points currently supported:</p>
 <pre>kernel.function(PATTERN)
kernel.function(PATTERN).call
kernel.function(PATTERN).callee(PATTERN)
kernel.function(PATTERN).callee(PATTERN).return
kernel.function(PATTERN).callee(PATTERN).call
kernel.function(PATTERN).callees(DEPTH)
kernel.function(PATTERN).return
kernel.function(PATTERN).inline
kernel.function(PATTERN).label(LPATTERN)
module(MPATTERN).function(PATTERN)
module(MPATTERN).function(PATTERN).call
module(MPATTERN).function(PATTERN).callee(PATTERN)
module(MPATTERN).function(PATTERN).callee(PATTERN).return
module(MPATTERN).function(PATTERN).callee(PATTERN).call
module(MPATTERN).function(PATTERN).callees(DEPTH)
module(MPATTERN).function(PATTERN).return
module(MPATTERN).function(PATTERN).inline
module(MPATTERN).function(PATTERN).label(LPATTERN)
kernel.statement(PATTERN)
kernel.statement(PATTERN).nearest
kernel.statement(ADDRESS).absolute
module(MPATTERN).statement(PATTERN)
process(&quot;PATH&quot;).function(&quot;NAME&quot;)
process(&quot;PATH&quot;).statement(&quot;*@FILE.c:123&quot;)
process(&quot;PATH&quot;).library(&quot;PATH&quot;).function(&quot;NAME&quot;)
process(&quot;PATH&quot;).library(&quot;PATH&quot;).statement(&quot;*@FILE.c:123&quot;)
process(&quot;PATH&quot;).library(&quot;PATH&quot;).statement(&quot;*@FILE.c:123&quot;).nearest
process(&quot;PATH&quot;).function(&quot;*&quot;).return
process(&quot;PATH&quot;).function(&quot;myfun&quot;).label(&quot;foo&quot;)
process(&quot;PATH&quot;).function(&quot;foo&quot;).callee(&quot;bar&quot;)
process(&quot;PATH&quot;).function(&quot;foo&quot;).callee(&quot;bar&quot;).return
process(&quot;PATH&quot;).function(&quot;foo&quot;).callee(&quot;bar&quot;).call
process(&quot;PATH&quot;).function(&quot;foo&quot;).callees(DEPTH)
process(PID).function(&quot;NAME&quot;)
process(PID).function(&quot;myfun&quot;).label(&quot;foo&quot;)
process(PID).plt(&quot;NAME&quot;)
process(PID).plt(&quot;NAME&quot;).return
process(PID).statement(&quot;*@FILE.c:123&quot;)
process(PID).statement(&quot;*@FILE.c:123&quot;).nearest
process(PID).statement(ADDRESS).absolute
debuginfod.process(&quot;PATH&quot;).**</pre><p>(See the USER-SPACE section below for more information on the process probes.)</p>
<p>The list above includes multiple variants and modifiers which provide additional functionality or filters. They are:</p> <dl> 
<dt><b>.function</b></dt> 
<dd>Places a probe near the beginning of the named function, so that parameters are available as context variables.</dd> 
<dt><b>.return</b></dt> 
<dd>Places a probe at the moment <b>after</b> the return from the named function, so the return value is available as the &quot;$return&quot; context variable.</dd> 
<dt><b>.inline</b></dt> 
<dd>Filters the results to include only instances of inlined functions. Note that inlined functions do not have an identifiable return point, so <b>.return</b> is not supported on <b>.inline</b> probes.</dd> 
<dt><b>.call</b></dt> 
<dd>Filters the results to include only non-inlined functions (the opposite set of <b>.inline</b>)</dd> 
<dt><b>.exported</b></dt> 
<dd>Filters the results to include only exported functions.</dd> 
<dt><b>.statement</b></dt> 
<dd>Places a probe at the exact spot, exposing those local variables that are visible there.</dd> 
<dt><b>.statement.nearest</b></dt> 
<dd>Places a probe at the nearest available line number for each line number given in the statement.</dd> 
<dt><b>.callee</b></dt> 
<dd>Places a probe on the callee function given in the <b>.callee</b> modifier, where the callee must be a function called by the target function given in <b>.function</b>. The advantage of doing this over directly probing the callee function is that this probe point is run only when the callee is called from the target function (add the -DSTAP_CALLEE_MATCHALL directive to override this when calling <b><a href="/docs/linux/man/1-stap/">stap</a></b>(1)). <p>Note that only callees that can be statically determined are available. For example, calls through function pointers are not available. Additionally, calls to functions located in other objects (e.g. libraries) are not available (instead use another probe point). This feature will only work for code compiled with GCC 4.7+.</p> </dd> 
<dt><b>.callees</b></dt> 
<dd>Shortcut for <b>.callee(&quot;*&quot;)</b>, which places a probe on all callees of the function.</dd> 
<dt><b>.callees</b>(DEPTH)</dt> 
<dd>Recursively places probes on callees. For example, <b>.callees(2)</b> will probe both callees of the target function, as well as callees of those callees. And <b>.callees(3)</b> goes one level deeper, etc... A callee probe at depth N is only triggered when the N callers in the callstack match those that were statically determined during analysis (this also may be overridden using -DSTAP_CALLEE_MATCHALL).</dd>
</dl> <p>In the above list of probe points, MPATTERN stands for a string literal that aims to identify the loaded kernel module of interest. For in-tree kernel modules, the name suffices (e.g. &quot;btrfs&quot;). The name may also include the &quot;*&quot;, &quot;[]&quot;, and &quot;?&quot; wildcards to match multiple in-tree modules. Out-of-tree modules are also supported by specifying the full path to the ko file. Wildcards are not supported. The file must follow the convention of being named &lt;module_name&gt;.ko (characters ',' and '-' are replaced by '_').</p>
<p>LPATTERN stands for a source program label. It may also contain &quot;*&quot;, &quot;[]&quot;, and &quot;?&quot; wildcards. PATTERN stands for a string literal that aims to identify a point in the program. It is made up of three parts:</p>
<ul> <li>The first part is the name of a function, as would appear in the <i>nm</i> program's output. This part may use the &quot;*&quot; and &quot;?&quot; wildcarding operators to match multiple names.</li> <li>The second part is optional and begins with the &quot;@&quot; character. It is followed by the path to the source file containing the function, which may include a wildcard pattern, such as mm/slab*. If it does not match as is, an implicit &quot;*/&quot; is optionally added <i>before</i> the pattern, so that a script need only name the last few components of a possibly long source directory path.</li> <li>Finally, the third part is optional if the file name part was given, and identifies the line number in the source file preceded by a &quot;:&quot; or a &quot;+&quot;. The line number is assumed to be an absolute line number if preceded by a &quot;:&quot;, or relative to the declaration line of the function if preceded by a &quot;+&quot;. All the lines in the function can be matched with &quot;:*&quot;. A range of lines x through y can be matched with &quot;:x-y&quot;. Ranges and specific lines can be mixed using commas, e.g. &quot;:x,y-z&quot;.</li>
</ul>
<p>As an alternative, PATTERN may be a numeric constant, indicating an address. Such an address may be found from symbol tables of the appropriate kernel / module object file. It is verified against known statement code boundaries, and will be relocated for use at run time.</p>
<p>In guru mode only, absolute kernel-space addresses may be specified with the &quot;.absolute&quot; suffix. Such an address is considered already relocated, as if it came from <b>/proc/kallsyms</b>, so it cannot be checked against statement/instruction boundaries.</p>
 <h3>CONTEXT VARIABLES</h3>
<p>Many of the source-level context variables, such as function parameters, locals, globals visible in the compilation unit, may be visible to probe handlers. They may refer to these variables by prefixing their name with &quot;$&quot; within the scripts. In addition, a special syntax allows limited traversal of structures, pointers, and arrays. More syntax allows pretty-printing of individual variables or their groups. See also <b>@cast</b>. Note that variables may be inaccessible due to them being paged out, or for a few other reasons. See also man <i>error::fault</i>(7stap).</p>

<p>Functions called from DWARF class probe points and from process.mark probes may also refer to context variables.</p>

<dl> 
<dt>$var</dt> 
<dd>refers to an in-scope variable or thread local storage variable &quot;var&quot;. If it's an integer-like type, it will be cast to a 64-bit int for systemtap script use. String-like pointers (char *) may be copied to systemtap string values using the <i>kernel_string</i> or <i>user_string</i> functions.</dd> 
<dt>@var(&quot;varname&quot;)</dt> 
<dd>an alternative syntax for <i>$varname</i></dd> 
<dt>@var(&quot;varname&quot;,&quot;module&quot;)</dt> 
<dd>The global variable or global thread local storage variable in scope of the given module already loaded into the current probed process. Useful to get an exported variable in a shared library loaded into the process being probed, or a global variable in a process while a shared library probe is being executed. For user-space modules only. For example: <i>@var(&quot;_r_debug&quot;,&quot;/lib/ld-linux.so.2&quot;)</i></dd> 
<dt>@var(&quot;varname@src/file.c&quot;)</dt> 
<dd>refers to the global (either file local or external) variable <i>varname</i> defined when the file <i>src/file.c</i> was compiled. The CU in which the variable is resolved is the first CU in the module of the probe point which matches the given file name at the end and has the shortest file name path (e.g. given <i>@var(&quot;foo@bar/baz.c&quot;)</i> and CUs with file name paths <i>src/sub/module/bar/baz.c</i> and <i>src/bar/baz.c</i> the second CU will be chosen to resolve the (file) global variable <i>foo</i>  </dd> 
<dt>@var(&quot;varname@src/file.c&quot;,&quot;module&quot;)</dt> 
<dd>The global variable in scope of the given CU, defined in the given module, even if the variable is static (so the name is not unique without the CU name).  </dd> 
<dt>$var-&gt;field traversal via a structure's or a pointer's field. This</dt> 
<dd>generalized indirection operator may be repeated to follow more levels. Note that the <i>.</i> operator is not used for plain structure members, only <i>-&gt;</i> for both purposes. (This is because &quot;.&quot; is reserved for string concatenation.) Also note that for direct dereferencing of $var pointer {kernel,user}_{char,int,...}($var) should be used. (Refer to stapfuncs(5) for more details.)</dd> 
<dt>$return</dt> 
<dd>is available in return probes only for functions that are declared with a return value, which can be determined using @defined($return).</dd> 
<dt>$var[N]</dt> 
<dd>indexes into an array. The index given with a literal number or even an arbitrary numeric expression.</dd>
</dl>
<p>A number of operators exist for such basic context variable expressions:</p>
<dl> 
<dt>$$vars</dt> 
<dd>expands to a character string that is equivalent to  </dd>
</dl> <pre>sprintf(&quot;parm1=%x ... parmN=%x var1=%x ... varN=%x&quot;,
        parm1, ..., parmN, var1, ..., varN)</pre><p>for each variable in scope at the probe point. Some values may be printed as <i>=?</i> if their run-time location cannot be found.</p>
<dl> 
<dt>$$locals</dt> 
<dd>expands to a subset of $$vars for only local variables.</dd> 
<dt>$$parms</dt> 
<dd>expands to a subset of $$vars for only function parameters.</dd> 
<dt>$$return</dt> 
<dd>is available in return probes only. It expands to a string that is equivalent to sprintf(&quot;return=%x&quot;, $return) if the probed function has a return value, or else an empty string.</dd> 
<dt>&amp; $EXPR</dt> 
<dd>expands to the address of the given context variable expression, if it is addressable.</dd> 
<dt>@defined($EXPR)</dt> 
<dd>expands to 1 or 0 iff the given context variable expression is resolvable, for use in conditionals such as  </dd>
</dl> <pre>@defined($foo-&gt;bar) ? $foo-&gt;bar : 0</pre><p>Use full $context variables or @cast() expressions in @define parameters for unambiguous processing. The TYPECAST script-level variable facility is incompletely supported. Simplify the parameters by reducing nesting or indirection, if encountering &quot;Collapsing unresolved @define to ...&quot; warnings.</p>
<dl> 
<dt>@probewrite($VAR)</dt> 
<dd>see the PROBES section of <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1).</dd> 
<dt>$EXPR$</dt> 
<dd>expands to a string with all of $EXPR's members, equivalent to  </dd>
</dl> <pre>sprintf(&quot;{.a=%i, .b=%u, .c={...}, .d=[...]}&quot;,
         $EXPR-&gt;a, $EXPR-&gt;b)</pre>
<dl> 
<dt>$EXPR$$</dt> 
<dd>expands to a string with all of $var's members and submembers, equivalent to  </dd>
</dl> <pre>sprintf(&quot;{.a=%i, .b=%u, .c={.x=%p, .y=%c}, .d=[%i, ...]}&quot;,
        $EXPR-&gt;a, $EXPR-&gt;b, $EXPR-&gt;c-&gt;x, $EXPR-&gt;c-&gt;y, $EXPR-&gt;d[0])</pre>
<dl> 
<dt>@errno</dt> 
<dd>expands to the last value the C library global variable errno was set to.  </dd>
</dl> <h3>MORE ON RETURN PROBES</h3>
<p>For the kernel &quot;.return&quot; probes, only a certain fixed number of returns may be outstanding. The default is a relatively small number, on the order of a few times the number of physical CPUs. If many different threads concurrently call the same blocking function, such as <a href="/docs/linux/man/2-futex/">futex</a>(2) or <a href="/docs/linux/man/2-read/">read</a>(2), this limit could be exceeded, and skipped &quot;kretprobes&quot; would be reported by &quot;stap -t&quot;. To work around this, specify a</p>
 <pre>probe FOO.return.maxactive(NNN)</pre><p>suffix, with a large enough NNN to cover all expected concurrently blocked threads. Alternately, use the</p>
 <pre>stap -DKRETACTIVE=NNNN</pre><p>stap command line macro setting to override the default for all &quot;.return&quot; probes.</p>

<p>For &quot;.return&quot; probes, context variables other than the &quot;$return&quot; may be accessible, as a convenience for a script programmer wishing to access function parameters. These values are <b>snapshots</b> taken at the time of function entry. (Local variables within the function are <b>not</b> generally accessible, since those variables did not exist in allocated/initialized form at the snapshot moment.) These entry-snapshot variables should be accessed via <i>@entry($var)</i>.</p>
<p>In addition, arbitrary entry-time expressions can also be saved for &quot;.return&quot; probes using the <i>@entry(expr)</i> operator. For example, one can compute the elapsed time of a function:</p>
 <pre>probe kernel.function(&quot;do_filp_open&quot;).return {
    println( get_timeofday_us() - @entry(get_timeofday_us()) )
}</pre>

<p>The following table summarizes how values related to a function parameter context variable, a pointer named <b>addr</b>, may be accessed from a <i>.return</i> probe.</p>
<table> <tr> <td><b>at-entry value</b></td> <td>past-exit value</td> </tr> <tr> </tr> <tr> <td>$addr</td> <td><i>not available</i></td> </tr> <tr> <td>$addr-&gt;x-&gt;y</td> <td>@cast(@entry($addr),&quot;struct zz&quot;)-&gt;x-&gt;y</td> </tr> <tr> <td>$addr[0]</td> <td>{kernel,user}_{char,int,...}(&amp; $addr[0])</td> </tr>
</table>

 <h3>DWARFLESS</h3>
<p>In absence of debugging information, entry &amp; exit points of kernel &amp; module functions can be probed using the &quot;kprobe&quot; family of probes. However, these do not permit looking up the arguments / local variables of the function. Following constructs are supported :</p>
 <pre>kprobe.function(FUNCTION)
kprobe.function(FUNCTION).call
kprobe.function(FUNCTION).return
kprobe.module(NAME).function(FUNCTION)
kprobe.module(NAME).function(FUNCTION).call
kprobe.module(NAME).function(FUNCTION).return
kprobe.statement(ADDRESS).absolute</pre>
<p>Probes of type <b>function</b> are recommended for kernel functions, whereas probes of type <b>module</b> are recommended for probing functions of the specified module. In case the absolute address of a kernel or module function is known, <b>statement</b> probes can be utilized.</p>
<p>Note that <i>FUNCTION</i> and <i>MODULE</i> names <b>must not</b> contain wildcards, or the probe will not be registered. Also, statement probes must be run under guru-mode only.</p>

 <h3>USER-SPACE</h3>
<p>Support for user-space probing is available for kernels that are configured with the utrace extensions, or have the uprobes facility in linux 3.5. (Various kernel build configuration options need to be enabled; systemtap will advise if these are missing.)</p>

<p>There are several forms. First, a non-symbolic probe point:</p>
 <pre>process(PID).statement(ADDRESS).absolute</pre><p>is analogous to kernel.statement(ADDRESS).absolute in that both use raw (unverified) virtual addresses and provide no $variables. The target PID parameter must identify a running process, and ADDRESS should identify a valid instruction address. All threads of that process will be probed.</p>
<p>Second, non-symbolic user-kernel interface events handled by utrace may be probed:</p>
 <pre>process(PID).begin
process(&quot;FULLPATH&quot;).begin
process.begin
process(PID).thread.begin
process(&quot;FULLPATH&quot;).thread.begin
process.thread.begin
process(PID).end
process(&quot;FULLPATH&quot;).end
process.end
process(PID).thread.end
process(&quot;FULLPATH&quot;).thread.end
process.thread.end
process(PID).syscall
process(&quot;FULLPATH&quot;).syscall
process.syscall
process(PID).syscall.return
process(&quot;FULLPATH&quot;).syscall.return
process.syscall.return</pre>

<p>A <b>process.begin</b> probe gets called when new process described by PID or FULLPATH gets created. In addition, it is called once from the context of each preexisting process, at systemtap script startup. This is useful to track live processes. A <b>process.thread.begin</b> probe gets called when a new thread described by PID or FULLPATH gets created. A <b>process.end</b> probe gets called when process described by PID or FULLPATH dies. A <b>process.thread.end</b> probe gets called when a thread described by PID or FULLPATH dies. A <b>process.syscall</b> probe gets called when a thread described by PID or FULLPATH makes a system call. The system call number is available in the <b>$syscall</b> context variable, and the first 6 arguments of the system call are available in the <b>$argN</b> (ex. $arg1, $arg2, ...) context variable. A <b>process.syscall.return</b> probe gets called when a thread described by PID or FULLPATH returns from a system call. The system call number is available in the <b>$syscall</b> context variable, and the return value of the system call is available in the <b>$return</b> context variable. A</p>

<p>If a process probe is specified without a PID or FULLPATH, all user threads will be probed. However, if systemtap was invoked with the <i>-c</i> or <i>-x</i> options, then process probes are restricted to the process hierarchy associated with the target process. If a process probe is unspecified (i.e. without a PID or FULLPATH), but with the <i>-c</i> option, the PATH of the <i>-c</i> cmd will be heuristically filled into the process PATH. In that case, only command parameters are allowed in the <i>-c</i> command (i.e. no command substitution allowed and no occurrences of any of these characters: '|&amp;;&lt;&gt;(){}').</p>

<p>Third, symbolic static instrumentation compiled into programs and shared libraries may be probed:</p>
 <pre>process(&quot;PATH&quot;).mark(&quot;LABEL&quot;)
process(&quot;PATH&quot;).provider(&quot;PROVIDER&quot;).mark(&quot;LABEL&quot;)
process(PID).mark(&quot;LABEL&quot;)
process(PID).provider(&quot;PROVIDER&quot;).mark(&quot;LABEL&quot;)</pre>
<p>A <b>.mark</b> probe gets called via a static probe which is defined in the application by STAP_PROBE1(PROVIDER,LABEL,arg1), which are macros defined in <b>sys/sdt.h</b>. The PROVIDER is an arbitrary application identifier, LABEL is the marker site identifier, and arg1 is the integer-typed argument. STAP_PROBE1 is used for probes with 1 argument, STAP_PROBE2 is used for probes with 2 arguments, and so on. The arguments of the probe are available in the context variables $arg1, $arg2, ... An alternative to using the STAP_PROBE macros is to use the dtrace script to create custom macros. Additionally, the variables $$name and $$provider are available as parts of the probe point name. The <b>sys/sdt.h</b> macro names DTRACE_PROBE* are available as aliases for STAP_PROBE*.</p>

<p>Finally, full symbolic source-level probes in user-space programs and shared libraries are supported. These are exactly analogous to the symbolic DWARF-based kernel/module probes described above. They expose the same sorts of context $variables for function parameters, local variables, and so on.</p>
 <pre>process(&quot;PATH&quot;).function(&quot;NAME&quot;)
process(&quot;PATH&quot;).statement(&quot;*@FILE.c:123&quot;)
process(&quot;PATH&quot;).plt(&quot;NAME&quot;)
process(&quot;PATH&quot;).library(&quot;PATH&quot;).plt(&quot;NAME&quot;)
process(&quot;PATH&quot;).library(&quot;PATH&quot;).function(&quot;NAME&quot;)
process(&quot;PATH&quot;).library(&quot;PATH&quot;).statement(&quot;*@FILE.c:123&quot;)
process(&quot;PATH&quot;).function(&quot;*&quot;).return
process(&quot;PATH&quot;).function(&quot;myfun&quot;).label(&quot;foo&quot;)
process(&quot;PATH&quot;).function(&quot;foo&quot;).callee(&quot;bar&quot;)
process(&quot;PATH&quot;).plt(&quot;NAME&quot;).return
debuginfod.process(&quot;PATH&quot;).**
process(PID).function(&quot;NAME&quot;)
process(PID).statement(&quot;*@FILE.c:123&quot;)
process(PID).plt(&quot;NAME&quot;)</pre>

<p>Note that for all process probes, <i>PATH</i> names refer to executables that are searched the same way shells do: relative to the working directory if they contain a &quot;/&quot; character, otherwise in <b>$PATH</b>. If PATH names refer to scripts, the actual interpreters (specified in the script in the first line after the #! characters) are probed. In the debuginfod probe family <i>PATH</i> names likewise refer to executables, but are searched for in the currently defined <b>$DEBUGINFOD_URLS</b>.</p>

<p>Tapset process probes placed in the special directory $prefix/share/systemtap/tapset/PATH/ with relative paths will have their process parameter prefixed with the location of the tapset. For example,</p>

 <pre>process(&quot;foo&quot;).function(&quot;NAME&quot;)</pre>
<p>expands to</p>
 <pre>process(&quot;/usr/bin/foo&quot;).function(&quot;NAME&quot;)</pre>

<p>when placed in $prefix/share/systemtap/tapset/PATH/usr/bin/</p>

<p>If PATH is a process component parameter referring to shared libraries then all processes that map it at runtime would be selected for probing. If PATH is a library component parameter referring to shared libraries then the process specified by the process component would be selected. Note that the PATH pattern in a library component will always apply to libraries statically determined to be in use by the process. However, you may also specify the full path to any library file even if not statically needed by the process.</p>

<p>A .plt probe will probe functions in the program linkage table corresponding to the rest of the probe point. .plt can be specified as a shorthand for .plt(&quot;*&quot;). The symbol name is available as a $$name context variable; function arguments are not available, since PLTs are processed without debuginfo. A .plt.return probe places a probe at the moment <b>after</b> the return from the named function.</p>

<p>If the PATH string contains wildcards as in the MPATTERN case, then standard globbing is performed to find all matching paths. In this case, the <b>$PATH</b> environment variable is not used.</p>

<p>If systemtap was invoked with the <i>-c</i> or <i>-x</i> options, then process probes are restricted to the process hierarchy associated with the target process.</p>
 <h3>DEBUGINFOD</h3>
<p>These probes take the form</p>
 <pre>debuginfod.process(&quot;PATH&quot;).**</pre>
<p>They are very similar to the process(&quot;PATH&quot;).** probe family. The key difference is that the process probes search for <i>PATH</i> in the host filesystem, while debuginfod probes search the current federation of debuginfod servers, using the currently defined <b>$DEBUGINFOD_URLS</b> (see <i>debuginfod(8)</i> ).</p>

<p>In order to probe the contents of one or more elf/archive files and/or elf/archive containing directories, the below will create a debuginfod server which will scan and process the elf files within and prepare them for systemtap.</p>
 <pre>$ debuginfod [options] [-F -R -Z etc.] /path1 /path2
$ env DEBUGINFOD_URLS=http://localhost:8002/ stap ...</pre>
 <h3>JAVA</h3>
<p>Support for probing Java methods is available using Byteman as a backend. Byteman is an instrumentation tool from the JBoss project which systemtap can use to monitor invocations for a specific method or line in a Java program.</p>
<p>Systemtap does so by generating a Byteman script listing the probes to instrument and then invoking the Byteman <i>bminstall</i> utility.</p>
<p>This Java instrumentation support is currently a prototype feature with major limitations. Moreover, Java probing currently does not work across users; the stap script must run (with appropriate permissions) under the same user that the Java process being probed. (Thus a stap script under root currently cannot probe Java methods in a non-root-user Java process.)</p>

<p>The first probe type refers to Java processes by the name of the Java process:</p>
 <pre>java(&quot;PNAME&quot;).class(&quot;CLASSNAME&quot;).method(&quot;PATTERN&quot;)
java(&quot;PNAME&quot;).class(&quot;CLASSNAME&quot;).method(&quot;PATTERN&quot;).return</pre><p>The PNAME argument must be a pre-existing jvm pid, and be identifiable via a jps listing.</p>
<p>The PATTERN parameter specifies the signature of the Java method to probe. The signature must consist of the exact name of the method, followed by a bracketed list of the types of the arguments, for instance &quot;myMethod(int,double,Foo)&quot;. Wildcards are not supported.</p>
<p>The probe can be set to trigger at a specific line within the method by appending a line number with colon, just as in other types of probes: &quot;myMethod(int,double,Foo):245&quot;.</p>
<p>The CLASSNAME parameter identifies the Java class the method belongs to, either with or without the package qualification. By default, the probe only triggers on descendants of the class that do not override the method definition of the original class. However, CLASSNAME can take an optional caret prefix, as in <i>^org.my.MyClass,</i> which specifies that the probe should also trigger on all descendants of MyClass that override the original method. For instance, every method with signature foo(int) in program org.my.MyApp can be probed at once using</p>
 <pre>java(&quot;org.my.MyApp&quot;).class(&quot;^java.lang.Object&quot;).method(&quot;foo(int)&quot;)</pre>
<p>The second probe type works analogously, but refers to Java processes by PID:</p>
 <pre>java(PID).class(&quot;CLASSNAME&quot;).method(&quot;PATTERN&quot;)
java(PID).class(&quot;CLASSNAME&quot;).method(&quot;PATTERN&quot;).return</pre><p>(PIDs for an already running process can be obtained using the <i><a href="/docs/linux/man/1-jps/">jps</a></i>(1) utility.)</p>
<p>Context variables defined within java probes include <i>$arg1</i> through <i>$arg10</i> (for up to the first 10 arguments of a method), represented as character-pointers for the <b>toString()</b> form of each actual argument. The <i>arg1</i> through <i>arg10</i> script variables provide access to these as ordinary strings, fetched via <i>user_string_warn()</i>.</p>
<p>Prior to systemtap version 3.1, <i>$arg1</i> through <i>$arg10</i> could contain either integers or character pointers, depending on the types of the objects being passed to each particular java method. This previous behaviour may be invoked with the <i>stap --compatible=3.0</i> flag.</p>
 <h3>PROCFS</h3>
<p>These probe points allow procfs &quot;files&quot; in /proc/systemtap/MODNAME to be created, read and written using a permission that may be modified using the proper umask value. Default permissions are 0400 for read probes, and 0200 for write probes. If both a read and write probe are being used on the same file, a default permission of 0600 will be used. Using procfs.umask(0040).read would result in a 0404 permission set for the file. (<i>MODNAME</i> is the name of the systemtap module). The <i>proc</i> filesystem is a pseudo-filesystem which is used as an interface to kernel data structures. There are several probe point variants supported by the translator:</p>

 <pre>procfs(&quot;PATH&quot;).read
procfs(&quot;PATH&quot;).umask(UMASK).read
procfs(&quot;PATH&quot;).read.maxsize(MAXSIZE)
procfs(&quot;PATH&quot;).umask(UMASK).maxsize(MAXSIZE)
procfs(&quot;PATH&quot;).write
procfs(&quot;PATH&quot;).umask(UMASK).write
procfs.read
procfs.umask(UMASK).read
procfs.read.maxsize(MAXSIZE)
procfs.umask(UMASK).read.maxsize(MAXSIZE)
procfs.write
procfs.umask(UMASK).write</pre>
<p>Note that there are a few differences when procfs probes are used in the stapbpf runtime. FIFO special files are used instead of proc filesystem files. These files are created in /var/tmp/systemtap-USER/MODNAME. (USER is the name of the user). Additionally, users cannot create both read and write probes on the same file.</p>
<p><i>PATH</i> is the file name (relative to /proc/systemtap/MODNAME or /var/tmp/systemtap-USER/MODNAME) to be created. If no <i>PATH</i> is specified (as in the last two variants above), <i>PATH</i> defaults to &quot;command&quot;. The file name &quot;__stdin&quot; is used internally by systemtap for input probes and should not be used as a <i>PATH</i> for procfs probes; see the input probe section below.</p>
<p>When a user reads /proc/systemtap/MODNAME/PATH (normal runtime) or /var/tmp/systemtap-USER/MODNAME (stapbpf runtime), the corresponding procfs <i>read</i> probe is triggered. The string data to be read should be assigned to a variable named <i>$value</i>, like this:</p>

 <pre>procfs(&quot;PATH&quot;).read { $value = &quot;100\n&quot; }</pre>
<p>When a user writes into /proc/systemtap/MODNAME/PATH (normal runtime) or /var/tmp/systemtap-USER/MODNAME (stapbpf runtime), the corresponding procfs <i>write</i> probe is triggered. The data the user wrote is available in the string variable named <i>$value</i>, like this:</p>

 <pre>procfs(&quot;PATH&quot;).write { printf(&quot;user wrote: %s&quot;, $value) }</pre>
<p><i>MAXSIZE</i> is the size of the procfs read buffer. Specifying <i>MAXSIZE</i> allows larger procfs output. If no <i>MAXSIZE</i> is specified, the procfs read buffer defaults to <i>STP_PROCFS_BUFSIZE</i> (which defaults to <i>MAXSTRINGLEN</i>, the maximum length of a string). If setting the procfs read buffers for more than one file is needed, it may be easiest to override the <i>STP_PROCFS_BUFSIZE</i> definition. Here's an example of using <i>MAXSIZE</i>:</p>

 <pre>procfs.read.maxsize(1024) {
    $value = &quot;long string...&quot;
    $value .= &quot;another long string...&quot;
    $value .= &quot;another long string...&quot;
    $value .= &quot;another long string...&quot;
}</pre>
 <h3>INPUT</h3>
<p>These probe points make input from stdin available to the script during runtime. The translator currently supports two variants of this family:</p>
 <pre>input.char
input.line</pre>
<p><b>input.char</b> is triggered each time a character is read from stdin. The current character is available in the string variable named <i>char</i>. There is no newline buffering; the next character is read from stdin as soon as it becomes available.</p>
<p><b>input.line</b> causes all characters read from stdin to be buffered until a newline is read, at which point the probe will be triggered. The current line of characters (including the newline) is made available in a string variable named <i>line</i>. Note that no more than MAXSTRINGLEN characters will be buffered. Any additional characters will not be included in <i>line</i>.</p>

<p>Input probes are aliases for <b>procfs(&quot;__stdin&quot;).write</b>. Systemtap reconfigures stdin if the presence of this procfs probe is detected, therefore &quot;__stdin&quot; should not be used as a path argument for procfs probes. Additionally, input probes will not work with the -F and --remote options.</p>
 <h3>NETFILTER HOOKS</h3>
<p>These probe points allow observation of network packets using the netfilter mechanism. A netfilter probe in systemtap corresponds to a netfilter hook function in the original netfilter probes API. It is probably more convenient to use <i>tapset::netfilter</i>(3stap), which wraps the primitive netfilter hooks and does the work of extracting useful information from the context variables.</p>

<p>There are several probe point variants supported by the translator:</p>

 <pre>netfilter.hook(&quot;HOOKNAME&quot;).pf(&quot;PROTOCOL_F&quot;)
netfilter.pf(&quot;PROTOCOL_F&quot;).hook(&quot;HOOKNAME&quot;)
netfilter.hook(&quot;HOOKNAME&quot;).pf(&quot;PROTOCOL_F&quot;).priority(&quot;PRIORITY&quot;)
netfilter.pf(&quot;PROTOCOL_F&quot;).hook(&quot;HOOKNAME&quot;).priority(&quot;PRIORITY&quot;)</pre>

<p><i>PROTOCOL_F</i> is the protocol family to listen for, currently one of <i>NFPROTO_IPV4,</i> <i>NFPROTO_IPV6,</i> <i>NFPROTO_ARP,</i> or <i>NFPROTO_BRIDGE.</i></p>

<p><i>HOOKNAME</i> is the point, or 'hook', in the protocol stack at which to intercept the packet. The available hook names for each protocol family are taken from the kernel header files &lt;linux/netfilter_ipv4.h&gt;, &lt;linux/netfilter_ipv6.h&gt;, &lt;linux/netfilter_arp.h&gt; and &lt;linux/netfilter_bridge.h&gt;. For instance, allowable hook names for <i>NFPROTO_IPV4</i> are <i>NF_INET_PRE_ROUTING,</i> <i>NF_INET_LOCAL_IN,</i> <i>NF_INET_FORWARD,</i> <i>NF_INET_LOCAL_OUT,</i> and <i>NF_INET_POST_ROUTING.</i></p>

<p><i>PRIORITY</i> is an integer priority giving the order in which the probe point should be triggered relative to any other netfilter hook functions which trigger on the same packet. Hook functions execute on each packet in order from smallest priority number to largest priority number. If no <i>PRIORITY</i> is specified (as in the first two probe point variants above), <i>PRIORITY</i> defaults to &quot;0&quot;.</p>
<p>There are a number of predefined priority names of the form <i>NF_IP_PRI_*</i> and <i>NF_IP6_PRI_*</i> which are defined in the kernel header files &lt;linux/netfilter_ipv4.h&gt; and &lt;linux/netfilter_ipv6.h&gt; respectively. The script is permitted to use these instead of specifying an integer priority. (The probe points for <i>NFPROTO_ARP</i> and <i>NFPROTO_BRIDGE</i> currently do not expose any named hook priorities to the script writer.) Thus, allowable ways to specify the priority include:</p>

 <pre>priority(&quot;255&quot;)
priority(&quot;NF_IP_PRI_SELINUX_LAST&quot;)</pre>
<p>A script using guru mode is permitted to specify any identifier or number as the parameter for hook, pf, and priority. This feature should be used with caution, as the parameter is inserted verbatim into the C code generated by systemtap.</p>
<p>The netfilter probe points define the following context variables:</p>
<dl> 
<dt><i>$hooknum</i></dt> 
<dd>The hook number.</dd> 
<dt><i>$skb</i></dt> 
<dd>The address of the sk_buff struct representing the packet. See &lt;linux/skbuff.h&gt; for details on how to use this struct, or alternatively use the tapset <i>tapset::netfilter</i>(3stap) for easy access to key information.  </dd> 
<dt><i>$in</i></dt> 
<dd>The address of the net_device struct representing the network device on which the packet was received (if any). May be 0 if the device is unknown or undefined at that stage in the protocol stack.  </dd> 
<dt><i>$out</i></dt> 
<dd>The address of the net_device struct representing the network device on which the packet will be sent (if any). May be 0 if the device is unknown or undefined at that stage in the protocol stack.  </dd> 
<dt><i>$verdict</i></dt> 
<dd>(Guru mode only.) Assigning one of the verdict values defined in &lt;linux/netfilter.h&gt; to this variable alters the further progress of the packet through the protocol stack. For instance, the following guru mode script forces all ipv6 network packets to be dropped:   </dd>
</dl> <pre>probe netfilter.pf(&quot;NFPROTO_IPV6&quot;).hook(&quot;NF_IP6_PRE_ROUTING&quot;) {
  $verdict = 0 /* nf_drop */
}</pre>
<p>For convenience, unlike the primitive probe points discussed here, the probes defined in <i>tapset::netfilter</i>(3stap) export the lowercase names of the verdict constants (e.g. NF_DROP becomes nf_drop) as local variables.</p>
 <h3>KERNEL TRACEPOINTS</h3>
<p>This family of probe points hooks up to static probing tracepoints inserted into the kernel or modules. As with markers, these tracepoints are special macro calls inserted by kernel developers to make probing faster and more reliable than with DWARF-based probes, and DWARF debugging information is not required to probe tracepoints. Tracepoints have an extra advantage of more strongly-typed parameters than markers.</p>
<p>Tracepoint probes look like: <b>kernel.trace(&quot;name&quot;)</b>. The tracepoint name string, which may contain the usual wildcard characters, is matched against the names defined by the kernel developers in the tracepoint header files. To restrict the search to specific subsystems (e.g. sched, ext3, etc...), the following syntax can be used: <b>kernel.trace(&quot;system:name&quot;)</b>. The tracepoint system string may also contain the usual wildcard characters.</p>
<p>The handler associated with a tracepoint-based probe may read the optional parameters specified at the macro call site. These are named according to the declaration by the tracepoint author. For example, the tracepoint probe <b>kernel.trace(&quot;sched:sched_switch&quot;)</b> provides the parameters <b>$prev</b> and <b>$next</b>. If the parameter is a complex type, as in a struct pointer, then a script can access fields with the same syntax as DWARF $target variables. Also, tracepoint parameters cannot be modified, but in guru-mode a script may modify fields of parameters.</p>
<p>The subsystem and name of the tracepoint are available in <b>$$system</b> and <b>$$name</b> and a string of name=value pairs for all parameters of the tracepoint is available in <b>$$vars</b> or <b>$$parms</b>.</p>
 <h3>KERNEL MARKERS (OBSOLETE)</h3>
<p>This family of probe points hooks up to an older style of static probing markers inserted into older kernels or modules. These markers are special STAP_MARK macro calls inserted by kernel developers to make probing faster and more reliable than with DWARF-based probes. Further, DWARF debugging information is <i>not</i> required to probe markers.</p>
<p>Marker probe points begin with <b>kernel</b>. The next part names the marker itself: <b>mark(&quot;name&quot;)</b>. The marker name string, which may contain the usual wildcard characters, is matched against the names given to the marker macros when the kernel and/or module was compiled. Optionally, you can specify <b>format(&quot;format&quot;)</b>. Specifying the marker format string allows differentiation between two markers with the same name but different marker format strings.</p>
<p>The handler associated with a marker-based probe may read the optional parameters specified at the macro call site. These are named <b>$arg1</b> through <b>$argNN</b>, where NN is the number of parameters supplied by the macro. Number and string parameters are passed in a type-safe manner.</p>
<p>The marker format string associated with a marker is available in <b>$format</b>. And also the marker name string is available in <b>$name</b>.</p>
 <h3>KERNEL HARDWARE BREAKPOINTS</h3>
<p>This family of probes is used to set hardware watchpoints for a given <br/> (global) kernel symbol. The probes take three components as inputs :</p>
<p>1. The <b>virtual</b> address / name of the kernel symbol to be traced is supplied as argument to this class of probes. ( Probes for only data segment variables are supported. Probing local variables of a function cannot be done.)</p>
<p>2. Nature of access to be probed : a. <i>.write</i> probe gets triggered when a write happens at the specified address/symbol name. b. <i>rw</i> probe is triggered when either a read or write happens.</p>
<p>3. <b>.length</b> (optional) Users have the option of specifying the address interval to be probed using &quot;length&quot; constructs. The user-specified length gets approximated to the closest possible address length that the architecture can support. If the specified length exceeds the limits imposed by architecture, an error message is flagged and probe registration fails. Wherever 'length' is not specified, the translator requests a hardware breakpoint probe of length 1. It should be noted that the &quot;length&quot; construct is not valid with symbol names.</p>
<p>Following constructs are supported :</p>
 <pre>probe kernel.data(ADDRESS).write
probe kernel.data(ADDRESS).rw
probe kernel.data(ADDRESS).length(LEN).write
probe kernel.data(ADDRESS).length(LEN).rw
probe kernel.data(&quot;SYMBOL_NAME&quot;).write
probe kernel.data(&quot;SYMBOL_NAME&quot;).rw</pre>
<p>This set of probes make use of the debug registers of the processor, which is a scarce resource. (4 on x86 , 1 on powerpc ) The script translation flags a warning if a user requests more hardware breakpoint probes than the limits set by architecture. For example,a pass-2 warning is flashed when an input script requests 5 hardware breakpoint probes on an x86 system while x86 architecture supports a maximum of 4 breakpoints. Users are cautioned to set probes judiciously.</p>
<p>It is possible to specify userspace virtual memory addresses in this family of probes and the handlers would trigger upon the corresponding memory read/write events in those processes. But one cannot easily control which processes are monitored. Using `if (pid() == target())` is a workaround but it is inefficient. Better use the userland hardware breakpoint probes below instead.</p>
 <h3>USERLAND HARDWARE BREAKPOINTS</h3>
<p>This family of probes is very similar to its kernel-space counterpart but it targets the userland processes only.</p>
<p>The following constructs are currently supported:</p>
 <pre>probe process.data(ADDRESS).write
probe process.data(ADDRESS).rw
probe process.data(ADDRESS).length(LEN).write
probe process.data(ADDRESS).length(LEN).rw</pre>
<p>Currently, only the target process specified by -x PID or -c CMD has the watchpoints registered. The ADDRESS must be a valid virtual memory address in that process's address space.</p>
 <h3>PERF</h3>
<p>This family of probe points interfaces to the kernel &quot;perf event&quot; infrastructure for controlling hardware performance counters. The events being attached to are described by the &quot;type&quot;, &quot;config&quot; fields of the <i>perf_event_attr</i> structure, and are sampled at an interval governed by the &quot;sample_period&quot; and &quot;sample_freq&quot; fields.</p>
<p>These fields are made available to systemtap scripts using the following syntax:</p>
 <pre>probe perf.type(NN).config(MM).sample(XX)
probe perf.type(NN).config(MM).hz(XX)
probe perf.type(NN).config(MM)
probe perf.type(NN).config(MM).process(&quot;PROC&quot;)
probe perf.type(NN).config(MM).counter(&quot;COUNTER&quot;)
probe perf.type(NN).config(MM).process(&quot;PROC&quot;).counter(&quot;NAME&quot;)</pre><p>The systemtap probe handler is called once per XX increments of the underlying performance counter when using the .sample field or at a frequency in hertz when using the .hz field. When not specified, the default behavior is to sample at a count of 1000000. The range of valid type/config is described by the <i><a href="/docs/linux/man/2-perf_event_open/">perf_event_open</a></i>(2) system call, and/or the <i>linux/perf_event.h</i> file. Invalid combinations or exhausted hardware counter resources result in errors during systemtap script startup. Systemtap does not sanity-check the values: it merely passes them through to the kernel for error- and safety-checking. By default the perf event probe is systemwide unless .process is specified, which will bind the probe to a specific task. If the name is omitted then it is inferred from the stap -c argument. A perf event can be read on demand using .counter. The body of the perf probe handler will not be invoked for a .counter probe; instead, the counter is read in a user space probe via:</p>
<dl> 
<dt> <br/> process(&quot;PROC&quot;).statement(&quot;func@file&quot;) {stat &lt;&lt;&lt; @perf(&quot;NAME&quot;)}</dt> 

</dl> <h3>PYTHON</h3>
<p>Support for probing python 2 and python 3 function is available with the help of an extra python support module. Note that the debuginfo for the version of python being probed is required. To run a python script with the extra python support module you'd add the '-m HelperSDT' option to your python command, like this:</p>
 <pre>stap foo.stp -c &quot;python -m HelperSDT foo.py&quot;</pre><p>Python probes look like the following:</p>
 <pre>python2.module(&quot;MPATTERN&quot;).function(&quot;PATTERN&quot;)
python2.module(&quot;MPATTERN&quot;).function(&quot;PATTERN&quot;).call
python2.module(&quot;MPATTERN&quot;).function(&quot;PATTERN&quot;).return
python3.module(&quot;MPATTERN&quot;).function(&quot;PATTERN&quot;)
python3.module(&quot;MPATTERN&quot;).function(&quot;PATTERN&quot;).call
python3.module(&quot;MPATTERN&quot;).function(&quot;PATTERN&quot;).return</pre><p>The list above includes multiple variants and modifiers which provide additional functionality or filters. They are:</p> <dl> 
<dt><b>.function</b></dt> 
<dd>Places a probe at the beginning of the named function by default, unless modified by PATTERN. Parameters are available as context variables.</dd> 
<dt><b>.call</b></dt> 
<dd>Places a probe at the beginning of the named function. Parameters are available as context variables.</dd> 
<dt><b>.return</b></dt> 
<dd>Places a probe at the moment <b>before</b> the return from the named function. Parameters and local/global python variables are available as context variables.</dd>
</dl> <p>PATTERN stands for a string literal that aims to identify a point in the python program. It is made up of three parts:</p>
<ul> <li>The first part is the name of a function (e.g. &quot;foo&quot;) or class method (e.g. &quot;bar.baz&quot;). This part may use the &quot;*&quot; and &quot;?&quot; wildcarding operators to match multiple names.</li> <li>The second part is optional and begins with the &quot;@&quot; character. It is followed by the path to the source file containing the function, which may include a wildcard pattern. The python path is searched for a matching filename.</li> <li>Finally, the third part is optional if the file name part was given, and identifies the line number in the source file preceded by a &quot;:&quot; or a &quot;+&quot;. The line number is assumed to be an absolute line number if preceded by a &quot;:&quot;, or relative to the declaration line of the function if preceded by a &quot;+&quot;. All the lines in the function can be matched with &quot;:*&quot;. A range of lines x through y can be matched with &quot;:x-y&quot;. Ranges and specific lines can be mixed using commas, e.g. &quot;:x,y-z&quot;.</li>
</ul>
<p>In the above list of probe points, MPATTERN stands for a python module or script name that names the python module of interest. This part may use the &quot;*&quot; and &quot;?&quot; wildcarding operators to match multiple names. The python path is searched for a matching filename.</p>

 <h2>EXAMPLES</h2>
<p>Here are some example probe points, defining the associated events.</p>
<dl> 
<dt>begin, end, end</dt> 
<dd>refers to the startup and normal shutdown of the session. In this case, the handler would run once during startup and twice during shutdown.</dd> 
<dt>timer.jiffies(1000).randomize(200)</dt> 
<dd>refers to a periodic interrupt, every 1000 +/- 200 jiffies.</dd> 
<dt>kernel.function(&quot;*init*&quot;), kernel.function(&quot;*exit*&quot;)</dt> 
<dd>refers to all kernel functions with &quot;init&quot; or &quot;exit&quot; in the name.</dd> 
<dt>kernel.function(&quot;*@kernel/time.c:240&quot;)</dt> 
<dd>refers to any functions within the &quot;kernel/time.c&quot; file that span line 240. Note that this is <b>not</b> a probe at the statement at that line number. Use the kernel.statement probe instead.</dd> 
<dt>kernel.trace(&quot;sched_*&quot;)</dt> 
<dd>refers to all scheduler-related (really, prefixed) tracepoints in the kernel.</dd> 
<dt>kernel.mark(&quot;getuid&quot;)</dt> 
<dd>refers to an obsolete STAP_MARK(getuid, ...) macro call in the kernel.</dd> 
<dt>module(&quot;usb*&quot;).function(&quot;*sync*&quot;).return</dt> 
<dd>refers to the moment of return from all functions with &quot;sync&quot; in the name in any of the USB drivers.</dd> 
<dt>kernel.statement(0xc0044852)</dt> 
<dd>refers to the first byte of the statement whose compiled instructions include the given address in the kernel.</dd> 
<dt>kernel.statement(&quot;*@kernel/time.c:296&quot;)</dt> 
<dd>refers to the statement of line 296 within &quot;kernel/time.c&quot;.</dd> 
<dt>kernel.statement(&quot;bio_init@fs/bio.c+3&quot;)</dt> 
<dd>refers to the statement at line bio_init+3 within &quot;fs/bio.c&quot;.</dd> 
<dt>kernel.data(&quot;pid_max&quot;).write</dt> 
<dd>refers to a hardware breakpoint of type &quot;write&quot; set on pid_max</dd> 
<dt>syscall.*.return</dt> 
<dd>refers to the group of probe aliases with any name in the third position  </dd>
</dl> <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>probe::*</i>(3stap),
<i>tapset::*</i>(3stap)
</pre>
