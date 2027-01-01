---
title: "__pmFaultSummary(3)"
name: "__pmfaultsummary"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmfaultsummary/"
description: "__pmFaultInject, __pmFaultSummary, PM_FAULT_POINT, PM_FAULT_RETURN, PM_FAULT_CHECK, PM_FAULT_CLEAR – Fault Injection Infrastructure for QA"
---

<p><b>__pmFaultInject</b>, <b>__pmFaultSummary</b>, <b>PM_FAULT_POINT</b>, <b>PM_FAULT_RETURN</b>, <b>PM_FAULT_CHECK</b>, <b>PM_FAULT_CLEAR</b> - Fault Injection Infrastructure for QA</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/fault.h&gt;</p>
<p>void __pmFaultInject(const char *<i>ident</i>, int <i>class</i>); <br/> void __pmFaultSummary(FILE *<i>f</i>);</p>
<p>PM_FAULT_POINT(<i>ident</i>, <i>class</i>); <br/> PM_FAULT_RETURN(<i>retvalue</i>); <br/> PM_FAULT_CHECK; <br/> PM_FAULT_CLEAR;</p>
<p>cc -DPM_FAULT_INJECTION=1 ... -lpcp_fault</p> <h2>DESCRIPTION</h2>
<p>As part of the coverage-driven changes to QA in PCP 3.6, it became apparent that we needed someway to exercise the ``uncommon'' code paths associated with error detection and recovery.</p>
<p>The facilities described below provide a basic fault injection infrastructure (for <i>libpcp</i> only at this stage, although the mechanism is far more general and could easily be extended).</p>
<p>A special build is required to create <i>libpcp_fault</i> and the associated <i>&lt;pcp/fault.h&gt;</i> header file. Once this has been done, new QA applications may be built with <b>-DPM_FAULT_INJECTION=1</b> and/or existing applications can be exercised in presence of fault injection by forcing <i>libpcp_fault</i> to be used in preference to <i>libpcp</i> as described below.</p>
<p>In the code to be tested, <b>__pmFaultInject</b> defines a fault point at which a fault of type <i>class</i> may be injected. <i>ident</i> is a string to uniquely identify the fault point across all of the PCP source code, so something like &quot;libpcp/&quot; __FILE__ &quot;:&lt;number&gt;&quot; works just fine. The <i>ident</i> string also determines if a fault will be injected at run-time or not - refer to the <b>RUN-TIME CONTROL</b> section below. <i>class</i> selects a failure type, using one of the following defined values (this list may well grow over time):</p>
<dl> 
<dt><b>PM_FAULT_ALLOC</b></dt> 
<dd>Will cause the <b>next</b> call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-realloc/">realloc</a></b>(3) or <b><a href="/docs/linux/man/3-strdup/">strdup</a></b>(3) to fail, returning NULL and setting <i>errno</i> to <b>ENOMEM</b>. We could extend the coverage to all of the malloc-related routines, but these three are sufficient to cover the vast majority of the uses within <i>libpcp</i>.</dd> 
<dt><b>PM_FAULT_CALL</b></dt> 
<dd>Will cause the <b>next</b> call to an instrumented routine to fail by returning an error code (possibly the new <b>PM_ERR_FAULT</b> code). The actual error code is defined in the <b>PM_FAULT_RETURN</b> macro at the head of an instrumented routine. Initially, only <b>__pmRegisterAnon</b>(3) (returns <b>PM_ERR_FAULT</b>), <b>__pmGetPDU</b>(3) (returns <b>PM_ERR_TIMEOUT</b>) and <b>__pmAllocResult</b>(3) (returns <b>NULL</b>) were instrumented as a proof of concept for this part of the facility, however other routines may have this fault injection capability added over time.</dd> 
<dt><b>PM_FAULT_MISC</b></dt> 
<dd>The ``other'' class, currently used with <b>PM_FAULT_CHECK</b> as described below.</dd>
</dl>
<p>To allow fault injection to co-exist within the production source code, <b>PM_FAULT_POINT</b> is a macro that emits no code by default, but when <b>PM_FAULT_INJECTION</b> is defined this becomes a call to <b>__pmFaultInject</b>. Throughout <i>libpcp</i> we use <b>PM_FAULT_POINT</b> and <b>not</b> <b>__pmFaultInject</b> so that both <i>libpcp</i> and <i>libpcp_fault</i> can be built from the same source code.</p>
<p>Similarly, the macro <b>PM_FAULT_RETURN</b> emits no code unless <b>PM_FAULT_INJECTION</b> is defined, in which case if a fault of type <b>PM_FAULT_CALL</b> has been armed with <b>__pmFaultInject</b> then, the enclosing routine return with the function value <i>retvalue</i>.</p>
<p>The <b>PM_FAULT_CHECK</b> macro returns a value that may be 0 or 1. If <b>PM_FAULT_INJECTION</b> is defined then if a fault of type <b>PM_FAULT_MISC</b> has been armed with <b>__pmFaultInject</b> then the value is 1 else it is 0.</p>
<p><b>PM_FAULT_CHECK</b> is most often used in concert with the <b>PM_FAULT_POINT</b> macro with the <b>PM_FAULT_MISC</b> class to potentially arm a trigger, then test <b>PM_FAULT_CHECK</b> and if this has the value 1, then the <b>PM_FAULT_CLEAR</b> macro is used to clear any armed faults, and the fault injection code is executed.</p>
<p>This is illustrated in the example below from <i>src/libpcp/src/exec.c</i>:</p>

<pre>    pid = fork();
    /* begin fault-injection block */
    PM_FAULT_POINT(&quot;libpcp/&quot; __FILE__ &quot;:4&quot;, PM_FAULT_MISC);
    if (PM_FAULT_CHECK) {
	PM_FAULT_CLEAR;
	if (pid &gt; (pid_t)0)
	    kill(pid, SIGKILL);
	setoserror(EAGAIN);
	pid = -1;
    }
    /* end fault-injection block */</pre>
<p>A summary of fault points seen and faults injected is produced on stdio stream <i>f</i> by <b>__pmFaultSummary</b>.</p>
<p>Additional tracing (via <b>-Dfault</b> or <b>pmDebugOptions.fault</b>) and a new PMAPI error code (<b>PM_ERR_FAULT</b>) are also defined, although these will only ever be seen or used in <i>libpcp_fault</i>. If <b>pmDebugOptions.fault</b> is set the first time <b>__pmFaultInject</b> is called, then <b>__pmFaultSummary</b> will be called automatically to report on <i>stderr</i> when the application exits (via <b><a href="/docs/linux/man/3-atexit/">atexit</a></b>(3)).</p>
<p>Fault injection cannot be nested. Each call to <b>__pmFaultInject</b> clears any previous fault injection that has been armed, but not yet executed.</p>
<p>The fault injection infrastructure is <b>not</b> thread-safe and should only be used with applications that are known to be single-threaded.</p> <h2>RUN-TIME CONTROL</h2>
<p>By default, no fault injection is enabled at run-time, even when <b>__pmFaultInject</b> is called.</p>
<p>Faults are selectively enabled using a control file, identified by the environment variable <b>$PM_FAULT_CONTROL</b>; if this is not set, no faults are enabled.</p>
<p>The control file (if it exists) is read the first time <b>__pmFaultInject</b> is called, and contains lines of the form: <i>ident</i> <i>op</i> <i>number</i> <br/> that define fault injection guards.</p>
<p><i>ident</i> is a fault point string (as defined by a call to <b>__pmFaultInject</b>, or more usually the <b>PM_FAULT_POINT</b> macro). So one needs access to the <i>libpcp</i> source code to determine the available <i>ident</i> strings and their semantics.</p>
<p><i>op</i> is one of the C-style operators <b>&gt;=</b>, <b>&gt;</b>, <b>==</b>, <b>&lt;</b>, <b>&lt;=</b>, <b>!=</b> or <b>%</b> and <i>number</i> is an unsigned integer. <i>op</i> <i>number</i> is optional and the default is <b>&gt;0</b></p>
<p>The semantics of the fault injection guards are that each time <b>__pmFaultInject</b> is called for a particular <i>ident</i>, a trip count is incremented (the first trip is 1); if the C-style expression <i>tripcount</i> <i>op</i> <i>number</i> has the value 1 (so <b>true</b> for most <i>op</i>s, or the remainder equals 1 for the <b>%</b> <i>op</i>), then a fault of the <i>class</i> defined for the fault point associated with <i>ident</i> will be armed, and executed as soon as possible.</p>
<p>Within the control file, blank lines are ignored and lines beginning with # are treated as comments.</p>
<p>For an existing application linked with <i>libpcp</i> fault injection may still be used by forcing <i>libpcp_fault</i> to be used in the place of <i>libpcp</i>. The following example shows how this might be done.</p>

<pre>$ PM_FAULT_CONTROL=/tmp/control; export PM_FAULT_CONTROL
$ cat $PM_FAULT_CONTROL
# ok for 2 trips, then inject errors
libpcp/events.c:1  &gt;2
$ LD_PRELOAD=/usr/lib/libpcp_fault.so; export LD_PRELOAD
$ pmevent -Dfault -s 3 sample.event.records
host:      localhost
samples:   3
interval:  1.00 sec
sample.event.records[fungus]: 0 event records
__pmFaultInject(libpcp/events.c:1) ntrip=1 SKIP
sample.event.records[bogus]: 2 event records
  10:46:12.413 --- event record [0] flags 0x1 (point) ---
    sample.event.param_string &quot;fetch #0&quot;
  10:46:12.413 --- event record [1] flags 0x1 (point) ---
    sample.event.param_string &quot;bingo!&quot;
__pmFaultInject(libpcp/events.c:1) ntrip=2 SKIP
sample.event.records[fungus]: 1 event records
  10:46:03.416 --- event record [0] flags 0x1 (point) ---
__pmFaultInject(libpcp/events.c:1) ntrip=3 INJECT
sample.event.records[bogus]: pmUnpackEventRecords: Cannot allocate memory
__pmFaultInject(libpcp/events.c:1) ntrip=4 INJECT
sample.event.records[fungus]: pmUnpackEventRecords: Cannot allocate memory
__pmFaultInject(libpcp/events.c:1) ntrip=5 INJECT
sample.event.records[bogus]: pmUnpackEventRecords: Cannot allocate memory
=== Fault Injection Summary Report ===
libpcp/events.c:1: guard trip&gt;2, 5 trips, 3 faults</pre> <h2>EXAMPLES</h2>
<p>Refer to the PCP and PCP QA source code.</p>
<p>The macro definitions are in <i>src/include/pcp/fault.h</i>.</p>
<p><i>src/libpcp/src/fault.c</i> contains all of the the underlying implementation.</p>
<p><i>src/libpcp_fault</i> and <i>src/libpcp_fault/src</i> contains the recipe and Makefiles for creating and installing <i>libpcp_fault.so</i> and <i>&lt;pcp/fault.h&gt;</i>.</p>
<p><b>PM_FAULT_RETURN</b> was initiallly used in the following <i>libpcp</i> source files: <i>derive_parser.y.in</i>, <i>pdu.c</i> and <i>result.c</i>.</p>
<p><b>PM_FAULT_POINT</b>. was initiallly used in the following <i>libpcp</i> source files: <i>derive_parser.y.in</i>, <i>desc.c</i>, <i>e_indom.c</i>, <i>e_labels.c</i>, <i>err.c</i>, <i>events.c</i>, <i>exec.c</i>, <i>fetch.c</i>, <i>help.c</i>, <i>instance.c</i>, <i>interp.c</i>, <i>labels.c</i>, <i>logmeta.c</i>, <i>pmns.c</i>, <i>p_profile.c</i> and <i>store.c</i>.</p>
<p>The ``fault'' group of QA tests show examples of control file use. To see which tests are involved</p>

<pre>$ cd qa
$ check -n -g fault</pre> <h2>DIAGNOSTICS</h2>
<p>Some non-recoverable errors are reported on <i>stderr</i>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PM_FAULT_CONTROL</b></dt> 
<dd>Full path to the fault injection control file.</dd> 
<dt><b>LD_PRELOAD</b></dt> 
<dd>Force <i>libpcp_fault</i> to be used in preference to <i>libpcp</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3)</p>
