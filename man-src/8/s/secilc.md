---
title: "secilc(8)"
name: "secilc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-secilc/"
description: "secilc – invoke the SELinux Common Intermediate Language (CIL) Compiler"
---

<p>secilc – invoke the SELinux Common Intermediate Language (CIL) Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>secilc [OPTION...] file</code></pre><h2>DESCRIPTION</h2>
<p><i>secilc</i> invokes the CIL compiler with the specified <i>argument</i>s to build a kernel binary policy. A <b>file_contexts</b> file will also be built as described in the <b>FILE FORMAT</b> section of <b><a href="/docs/linux/man/5-file_contexts/">file_contexts</a></b>(5).</p> <h2>OPTIONS</h2>
<p><b>-o, --output=&lt;file&gt;</b></p>
<p>Write binary policy to <i>file</i> (default: policy.<i>version</i>)</p>
<p><b>-f, --filecontext=&lt;file&gt;</b></p>
<p>Write file contexts to <i>file</i> (default: <b>file_contexts</b>)</p>
<p><b>-t, --target=&lt;type&gt;</b></p>
<p>Specify target architecture. May be <b>selinux</b> or <b>xen</b> (default: <b>selinux</b>)</p>
<p><b>-M, --mls true|false</b></p>
<p>Build an mls policy. Must be <b>true</b> or <b>false</b>. This will override the <b>(mls </b><b></b><i>boolean</i><b>)</b> statement if present in the policy.</p>
<p><b>-c, --policyvers=&lt;version&gt;</b></p>
<p>Build a binary policy with a given <i>version</i> (default: depends on the systems SELinux policy <i>version</i>, see <b><a href="/docs/linux/man/8-sestatus/">sestatus</a></b>(8))</p>
<p><b>-U, --handle-unknown=&lt;action&gt;</b></p>
<p>How to handle unknown classes or permissions. May be <b>deny</b>, <b>allow</b>, or <b>reject</b> (default: <b>deny</b>). This will override the <b>(handleunknown </b><b></b><i>action</i><b>)</b> statement if present in the policy.</p>
<p><b>-D, --disable-dontaudit</b></p>
<p>Do not add <b>dontaudit</b> rules to the binary policy.</p>
<p><b>-P, --preserve-tunables</b></p>
<p>Treat tunables as booleans.</p>
<p><b>-Q, --qualified-names</b></p>
<p>Allow names containing dots (qualified names). Blocks, blockinherits, blockabstracts, and in-statements will not be allowed.</p>
<p><b>-m, --multiple-decls</b></p>
<p>Allow some statements to be re-declared.</p>
<p><b>-N, --disable-neverallow</b></p>
<p>Do not check <b>neverallow</b> rules.</p>
<p><b>-G, --expand-generated</b></p>
<p>Expand and remove auto-generated attributes</p>
<p><b>-X, --expand-size &lt;size&gt;</b></p>
<p>Expand type attributes with fewer than <b>&lt;SIZE&gt;</b> members.</p>
<p><b>-O, --optimize</b></p>
<p>Optimize final policy (remove redundant rules).</p>
<p><b>-v, --verbose</b></p>
<p>Increment verbosity level.</p>
<p><b>-h, --help</b></p>
<p>Display usage information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-file_contexts/">file_contexts</a></b>(5), <b><a href="/docs/linux/man/8-sestatus/">sestatus</a></b>(8)</p>
<p>HTML documentation describing the CIL language statements is available starting with <i>docs/html/index.html</i>.</p>
<p>PDF documentation describing the CIL language statements is available at: <i>docs/pdf/CIL_Reference_Guide.pdf</i>.</p>
<p>There is a CIL Design Wiki at: <b>http://github.com/SELinuxProject/cil/wiki</b> that describes the goals and features of the CIL language.</p> <h2>AUTHOR</h2>
<p><b>Richard Haines</b></p>
