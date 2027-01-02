---
title: "casacore_assay(1)"
name: "casacore_assay"
section: "1"
letter: "c"
url: "/docs/linux/man/1-casacore_assay/"
description: "casacore_assay – invoke an AIPS++ test program and verify its output"
---

<p>casacore_assay – invoke an AIPS++ test program and verify its output</p> <h2>SYNOPSIS</h2>
<pre><code>casacore_assay testexe</code></pre><h2>DESCRIPTION</h2>
<p><b>casacore_assay</b> invokes a casacore test program. If the test program has an associated .run file then it simply invokes it. Otherwise <b>casacore_assay</b> invokes the test executable directly, and, if there is a corresponding .out file, compares its output with that.</p>
<p>If there is a .in file associated with the test program then assay will redirect stdin from it.</p>
 <h3>Exit status:</h3>
<dl> 
<dt>0</dt> 
<dd>success</dd> 
<dt>1</dt> 
<dd>test execution failed</dd> 
<dt>2</dt> 
<dd>test output disagreement</dd> 
<dt>3</dt> 
<dd>untested (usually returned from a .run)</dd> 
<dt>130</dt> 
<dd>interrupt  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p><b>CASACORE_CHECK</b> Do checking using tools like valgrind. It defines a script that will execute the command. The script can invoke the checking tool. If set to 1, yes, or YES, the script <b>casacore_memcheck</b> will be used that uses valgrind's memcheck tool.</p>
 <h2>AUTHOR</h2>
<p>This manual page was written according to the in-program comments by Benda Xu &lt;heroxbd@gentoo.org&gt;, for the Debian GNU/Linux system.</p>
