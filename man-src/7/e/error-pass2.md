---
title: "error::pass2(7)"
name: "error-pass2"
section: "7"
letter: "e"
url: "/docs/linux/man/7-error-pass2/"
description: "error::pass2 – systemtap pass-2 errors"
---

<p>error::pass2 – systemtap pass-2 errors</p>
 <h2>DESCRIPTION</h2>
<p>Errors that occur during pass 2 (elaboration) can have a variety of causes. Common types include:</p>

<dl> 
<dt>missing debuginfo</dt> 
<dd>The script requires debuginfo to resolve a probe point, but could not find any. See <i>error::dwarf</i>(7stap) and <i>warning::debuginfo</i>(7stap) for more details.  </dd> 
<dt>unavailable probe point classes</dt> 
<dd>Some types of probe points are only available on certain system versions, architectures, and configurations. For example, user-space <i>process.*</i> probes may require utrace or uprobes capability in the kernel for this architecture.  </dd> 
<dt>unavailable probe points</dt> 
<dd>Some probe points may be individually unavailable even when their class is fine. For example, <i>kprobe.function(&quot;foobar&quot;)</i> may fail if function <i>foobar</i> does not exist in the kernel any more. Debugging or symbol data may be absent for some types of <i>.function</i> or <i>.statement</i> probes; check for availability of debuginfo. Try the <i>stap-prep</i> program to download possibly-required debuginfo. Use a wildcard parameter such as <i>stap -l 'kprobe.function(&quot;*foo*&quot;)'</i> to locate still-existing variants. Use <i>!</i> or <i>?</i> probe point suffixes to denote optional / preferred-alternatives, to let the working parts of a script continue.  </dd> 
<dt>typos</dt> 
<dd>There might be a spelling error in the probe point name (&quot;sycsall&quot; vs. &quot;syscall&quot;). Wildcard probes may not find a match at all in the tapsets. Recheck the names using <i>stap -l PROBEPOINT</i>. Another common mistake is to use the <i>.</i> operator instead of the correct <i>-&gt;</i> when dereferencing context variable subfields or pointers: <i>$foo-&gt;bar-&gt;baz</i> even if in C one would say <i>foo-&gt;bar.baz</i>.  </dd> 
<dt>unavailable context variables</dt> 
<dd>Systemtap scripts often wish to refer to variables from the context of the probed programs using <i>$variable</i> notation. These variables may not always be available, depending on versions of the compiler, debugging/optimization flags used, architecture, etc. Use <i>stap -L PROBEPOINT</i> to list available context variables for given probes. Use the <i>@defined()</i> expression to test for the resolvability of a context variable expression. Consider using the <i>stap --skip-badvars</i> option to silently replace misbehaving context variable expressions with zero. Experiment with the <i>stap --prologue-searching</i> option.  </dd> 
<dt>module cache inconsistencies</dt> 
<dd>Occasionally, the systemtap module cache ($HOME/.systemtap/cache) might contain obsolete information from a prior system configuration/version, and produce false results as systemtap attempts to reuse it. Retrying with <i>stap --poison-cache ...</i> forces new information to be generated. <b>Note:</b> this should not happen and likely represents a systemtap bug. Please report it.  </dd>
</dl> <h2>GATHERING MORE INFORMATION</h2>
<p>Increasing the verbosity of pass-2 with an option such as <i>--vp 02</i> can help pinpoint the problem.</p>
 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>stap-prep</i>(1),
<i>stapprobes</i>(3stap),
<i>probe::*</i>(3stap),
<i>error::dwarf</i>(7stap),
<i>error::inode-uprobes</i>(7stap),
<i>warning::debuginfo</i>(7stap),
<i>error::reporting</i>(7stap)</pre>
