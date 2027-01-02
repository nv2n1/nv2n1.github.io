---
title: "valabind-cc(1)"
name: "valabind-cc"
section: "1"
letter: "v"
url: "/docs/linux/man/1-valabind-cc/"
description: "valabind-cc – Vala to swig interface compiler"
---

<p><code>valabind-cc</code> – Vala to swig interface compiler</p>
 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>valabind-cc</code></td> <td><var>language</var> <var>modname</var> [<code>--version</code>] [<code>--vapidir</code> <var>dir</var>] [<code>--glib</code>] [<code>--test</code> <var>lang</var>] [<code>-n</code>] [<code>-x</code>] [<code>-X</code>] [<code>-I</code> <var>path</var>] [<code>-L</code> <var>path</var>] [<code>-l</code> <var>libname</var>] [<code>-D</code> <var>SYMBOL</var>] [<code>-C</code>] <var>vapifile</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>valabind-cc is a frontend for valabind, swig and the C compiler (gcc by default).</p>
<p>It aims to simplify the use of all the wrapped tools and compile usable bindings for many programming languages.</p> <h2>EXAMPLE</h2>
<p>valabind-cc python r_bp -I/usr/include/r_bp r_bp.vapi</p> <h2>ENVIRONMENT</h2>
<p><var>XDG_DATA_DIRS</var> Standard freedesktop environment variable to point to the share prefix directory where vala looks for vapi files.</p>
<dl>
</dl> <h2>SEE ALSO</h2>
<p>valabind(1)</p> <h2>AUTHORS</h2>
<p>pancake &lt;@nopcode.org&gt;</p>
