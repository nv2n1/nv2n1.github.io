---
title: "error::pass5(7)"
name: "error-pass5"
section: "7"
letter: "e"
url: "/docs/linux/man/7-error-pass5/"
description: "error::pass5 – systemtap pass-5 errors"
---

<p>error::pass5 – systemtap pass-5 errors</p>
 <h2>DESCRIPTION</h2>
<p>Errors that occur during pass 5 (execution) can have a variety of causes.</p>

<dl> 
<dt>exceptional events during script execution</dt> 
<dd>The systemtap translator and runtime include numerous error checks that aim to protect the systems and the users from mistakes or transient conditions. The script may deliberately call the <i>error()</i> tapset function to signal a problem. Some memory needed for accessing <i>$context</i> variables may be temporarily unavailable. Consider using the <i>try</i>/<i>catch</i> construct to wrap script fragments in exception-handling code. Consider using the <i>stap --suppress-handler-errors</i> or <i>stap --skip-badvars</i> option.  </dd> 
<dt>resource exhaustion</dt> 
<dd>One of several types of space or time resource limits may be exceeded by the script, including system overload, too many tuples to be stored in an array, etc. Some of the error messages identify the constraint by macro name, which may be individually raised. Consider using the <i>stap --suppress-handler-errors</i> and/or <i>stap -g --suppress-time-limits</i> options. Extend or disable individual resource limits using the <i>stap -DSOME_LIMIT=NNNN</i> option. The <i>stap -t</i> option may identify those probes that are taking too long.  </dd> 
<dt>remote execution server problems</dt> 
<dd>If you use the <i>stap --remote</i> option to direct a systemtap script to be executed somewhere else, ensure that an SSH connection may be made to the remote host, and that it has the current systemtap runtime installed &amp; available.  </dd> 
<dt>kernel version incompatibility</dt> 
<dd>If you see a &quot;Couldn't insert module ...&quot; error message when running the script, the version of the kernel development tree selected by stap (or the user via the <i>-r</i> option) may not have matched that of the actual running kernel. This can happen more easily if you run handbuilt kernels. Check <b>dmesg</b> output for hints.  </dd> 
<dt>installation/permission problems</dt> 
<dd>It is possible that your copy of systemtap was not correctly installed. For example, the <i>/usr/bin/staprun</i> program may lack the necessary setuid permissions, or your invoking userid might not have sufficient privileges (root, or <i>stapusr</i> and related group memberships). Environment variables may interfere with locating <i>/usr/libexec/.../stapio</i>.  </dd> 
<dt>security configuration</dt> 
<dd>SecureBoot or other module signing machinery may be in effect, preventing <b>.ko</b> module loading. A local or remote <i>stap-server</i> service would be necessary to securely manage keys. This situation is detected automatically on most kernels, but on some, the <i>SYSTEMTAP_SIGN</i> environment varible may have to be set to trigger this extra signing-related processing. Check <b>dmesg</b> output for hints. <p>The normal kernel-module based systemtap backend may be more than your script requires. Try <i>stap --runtime=bpf </i>and/or<i> stap --runtime=dyninst</i> backends. Though they have inherent limitations, they operate with lesser privileges and perceived risks.</p> <p>It may be possible to disable secure/lockdown measures temporarily with the SysRQ+x keystroke, or permanently with <i>sudo mokutil --disable-validation</i> and a reboot.</p>  </dd> 
<dt>errors from target program</dt> 
<dd>The program invoked by the <i>stap -c CMD</i> option may exit with a non-zero code.  </dd> 
<dt>uncaught exceptions in the target program</dt> 
<dd>When using <i>--runtime=dyninst</i> you may encounter an issue where the target program aborts with a message like &quot;terminate called after throwing an instance of 'foo_exception'&quot;. This is unfortunately a limitation of Dyninst, which sometimes prevents exceptions from properly unwinding through instrumented code.   </dd>
</dl> <h2>GATHERING MORE INFORMATION</h2>
<p>Increasing the verbosity of pass-5 with an option such as <i>--vp 00001</i> can help pinpoint the problem. See also: <i>dmesg</i> on the relevant machines.</p>

 <h2>SEE ALSO</h2>
<pre><i>stap</i>(1),
<i>http://sourceware.org/systemtap/wiki/TipExhaustedResourceErrors</i>,
<i>error::fault</i>(7stap),
<i>error::reporting</i>(7stap)
<i>warning::pass5</i>(7stap)</pre>
