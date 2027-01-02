---
title: "gp2c(1)"
name: "gp2c"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gp2c/"
description: "GP2C – The GP to C compiler"
---

<p>GP2C – The GP to C compiler</p> <h2>DESCRIPTION</h2>
<p>gp2c [-ghfltvydWSTGV] [-i N] [-o &lt;file&gt;] [-p &lt;prefix&gt;] [file.gp]</p>
<p>gp2c is a program that translate GP code to C code that use the libpari library. It tries to generate code looking like the PARI source code.</p>
 <h3>user option:</h3>
<p><b>-o</b> &lt;file&gt; : Place output in file &lt;file&gt;.</p>
<p><b>-g</b> : Generate automatic garbage collection code.</p>
<p><b>-iN</b>: Set indentation level to N spaces (default 2).</p>
<p><b>-W</b> : Output warning about types and global variables usage.</p>
<p><b>-C</b> : Generate range checking code.</p>
<p><b>-L</b> : Generate #line directive for better C compiler messages.</p>
<p><b>-p</b> &lt;prefix&gt;: Prefix user-defined symbol by &lt;prefix&gt; to avoid conflict.</p>
<p><b>-s</b> &lt;suffix&gt;: Add suffix &lt;suffix&gt; to GP install names of functions.</p>
<p><b>-S</b>: Assume strict declarations for functions.</p> <h3>query options:</h3>
<p><b>-h</b> : This help.</p>
<p><b>-f</b> : Dump information about functions to stderr.</p>
<p><b>-l</b> : Output the list of functions known to the compiler.</p>
<p><b>-t</b> : Output the table of types known to the compiler.</p>
<p><b>-v</b> : Output version information and exit.</p> <h3>debugging options:</h3>
<p><b>-d</b> : Increase debugging level.</p>
<p><b>-y</b> : Switch parser to debug mode.</p>
<p><b>-T</b> : Output syntactic tree in treetool format.</p>
<p><b>-TT</b> : Output syntactic tree in VCG/GRL format.</p>
<p><b>-G</b> : Generate GP code in place of C code. Don't smile.</p>
<p><b>-V</b> : Do not clean up variables.</p>
<p>file.gp: file to be processed, default to stdin. The generated C code is output to stdout unless option <b>-o</b> is used.</p>
<p>See the script <i>gp2c-run</i> for an automated compilation process.</p>
 <h2>COPYING</h2>
<p>Copyright 2000-2018 The PARI Group</p>
<p>GP2C is free software, covered by the GNU General Public License, and you are welcome to change it and/or distribute copies of it under certain conditions. There is absolutely no warranty for GP2C.</p> <h2>AUTHOR</h2>
<p>Bill Allombert &lt;Bill.Allombert@math.u-bordeaux.fr&gt;</p> <h2>SEE ALSO</h2>
<p><i>gp2c-run(1),</i> <i>gp2c-dbg(1),</i> <i>gp(1),</i> <i><a href="/docs/linux/man/1-gcc/">gcc</a>(1)</i></p>
