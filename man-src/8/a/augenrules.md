---
title: "augenrules(8)"
name: "augenrules"
section: "8"
letter: "a"
url: "/docs/linux/man/8-augenrules/"
description: "augenrules – a script that merges component audit rule files"
---

<p>augenrules – a script that merges component audit rule files</p> <h2>SYNOPSIS</h2>
<pre><code>augenrules [--check] [--load]</code></pre><h2>DESCRIPTION</h2>
<p><b>augenrules</b> is a script that merges all component audit rules files, found in the audit rules directory, <i>/etc/audit/rules.d</i>, placing the merged file in <i>/etc/audit/audit.rules</i>. Component audit rule files, must end in <i>.rules</i> in order to be processed. All other files in <i>/etc/audit/rules.d</i> are ignored.</p>
<p>The files are concatenated in order, based on their natural sort (see -v option of <a href="/docs/linux/man/1-ls/">ls</a>(1)) and stripped of empty and comment (#) lines.</p>
<p>The last processed -<i>D</i> directive without an option, if present, is always emitted as the first line in the resultant file. Those with an option are replicated in place. The last processed -<i>b</i> directive, if present, is always emitted as the second line in the resultant file. The last processed -<i>f</i> directive, if present, is always emitted as the third line in the resultant file. The last processed -<i>e</i> directive, if present, is always emitted as the last line in the resultant file.</p>
<p>The generated file is only copied to <i>/etc/audit/audit.rules</i>, if it differs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--check</b></dt> 
<dd>test if rules have changed and need updating without overwriting audit.rules.</dd> 
<dt><b>--load</b></dt> 
<dd>load old or newly built rules into the kernel.  </dd>
</dl> <h2>FILES</h2>
<p>/etc/audit/rules.d/ /etc/audit/audit.rules</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-audit-rules/">audit.rules</a></b>(7), <b><a href="/docs/linux/man/8-auditctl/">auditctl</a></b>(8), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8).</p>
