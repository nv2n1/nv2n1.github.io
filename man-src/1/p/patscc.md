---
title: "patscc(1)"
name: "patscc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-patscc/"
description: "patscc – ATS2 compiler frontend"
---

<p>patscc – ATS2 compiler frontend</p> <h2>SYNOPSIS</h2>
<pre><code>patscc [options] files...</code></pre><h2>DESCRIPTION</h2>
<p><b>patscc</b> is a frontend to the Postiats compiler <b>patsopt</b> for the ATS2 language.</p> <h2>OPTIONS</h2>
<p><b>patscc</b> has a command-line option syntax in the style of <b>gcc</b> and accepts all the same options, many of them being passed directly to the <b>gcc</b> backend. Here are summarized the non-<b>gcc</b> options.</p>
<dl> 
<dt><b>-atsccomp &lt;command&gt;</b></dt> 
<dd>Specify the name of the C compiler on the command line. Otherwise, use environment variable <b>ATSCCOMP</b> or the default. See further details on environment variables.</dd> 
<dt><b>-cleanaft</b></dt> 
<dd>Clean up incidental generated C files after compilation finishes.</dd> 
<dt><b>--compile, -ccats</b></dt> 
<dd>Only compile the given ATS source files into C files.</dd> 
<dt><b>-DATS &lt;name&gt;[=&lt;value&gt;], -DDATS &lt;name&gt;[=&lt;value&gt;]</b></dt> 
<dd>Define a name/value macro toplevel value in ATS. <b>-DDATS</b> also passes this option to the C compiler.</dd> 
<dt><b>-IATS &lt;path&gt;, -IIATS &lt;path&gt;</b></dt> 
<dd>Add a path to search for ATS files when doing static and dynamic loads. <b>-IIATS</b> also passes this path to the C compiler.</dd> 
<dt><b>-fsats &lt;file&gt;, -fdats &lt;file&gt;</b></dt> 
<dd>These indicate that the following file is a SATS or a DATS file. Unnecessary if standard filename extensions <b>.sats</b> or <b>.dats</b> are used.</dd> 
<dt><b>--gline</b></dt> 
<dd>Place line pragma information based on ATS source in the generated C code.</dd> 
<dt><b>--typecheck, -tcats</b></dt> 
<dd>Typecheck the given ATS source files, but go no further.</dd> 
<dt><b>--version, -vats</b></dt> 
<dd>Show ATS2/Postiats version and gcc version.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>PATSCCOMP, ATSCCOMP</b></dt> 
<dd>Use the value of this environment variable as the command name of the C compiler. The default is <b>gcc -D_XOPEN_SOURCE -I${ATSHOME} -I${ATSHOME}/ccomp/runtime -L${ATSHOME}/ccomp/atslib/lib</b></dd> 
<dt><b>PATSHOME, ATSHOME</b></dt> 
<dd>Use the value of this environment variable as the path to the ATS library installation. The default is distribution-specific.</dd> 
<dt><b>PATSOPT, ATSOPT</b></dt> 
<dd>Use the value of this environment variable as the command name of the ATS compiler. The default is <b>patsopt.</b></dd>
</dl> <h2>EXAMPLES</h2>
<p><b>patscc -o test -O3 test.dats</b></p>
<p>Compile test.dats to an executable named test. Tell <b>gcc</b> to use the third level of optimization.</p>
<p><b>patscc -tcats test.dats</b></p>
<p>Typecheck test.dats only.</p>
<p><b>patscc -ccats test.dats</b></p>
<p>Compile to C file test_dats.c only.</p>
<p><b>patscc -o test.o -c test.dats -cleanaft</b></p>
<p>Compile test.dats to an object file named test.o, and delete intermediate C file.</p> <h2>SEE ALSO</h2>
<p><b>patsopt</b>(1), <br/> These programs are documented fully by <b>The ATS2/Postiats user's manual</b> available via the web at http://www.ats-lang.org/</p> <h2>AUTHOR</h2>
<p>patscc was written by Hongwei Xi.</p>
<p>This manual page was written by Matthew Danish &lt;mrd@debian.org&gt;, for the Debian project (and may be used by others).</p>
