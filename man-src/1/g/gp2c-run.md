---
title: "gp2c-run(1)"
name: "gp2c-run"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gp2c-run/"
description: "GP2C-RUN – The GP to C compiler driver"
---

<p>GP2C-RUN – The GP to C compiler driver</p> <h2>DESCRIPTION</h2>
<p>gp2c-run <i>[gp2c options] [file.gp]</i></p>
<p>Compile <i>file.gp</i> with <b>gp2c</b> and launch a <b>gp</b> session where the functions of functions of <i>file.gp</i> are preloaded. Any options are passed to <b>gp2c</b>.</p>
<p>gp2c-run <i>file.c</i></p>
<p>Compile <i>file.c</i> and launch a <b>gp</b> session where the functions of <i>file.c</i> are preloaded. the file <i>file.c</i> must have suitable <i>GP;install()</i> lines.</p>
<p>This is especially useful if you manually modify the <i>file.gp.c</i> produced by <b>gp2c-run</b>. In this case it is advised to rename it to <i>file.c</i> to avoid subsequent calls of <b>gp2c-run</b> to overwrite your changes.</p> <h2>FILES</h2>
<p><i>file.gp.c</i> The C output of <b>gp2c</b>.</p>
<dl> 
<dt><i>file.gp.so</i></dt> 
<dd>The GP loadable module.</dd> 
<dt><i>file.gp.run</i></dt> 
<dd>The commands to load the module. Once a module is compiled, you can load it inside a <b>gp</b> session by running this script.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>GP2C</i></dt> 
<dd>Path to the <b>gp2c</b> compiler, default: /usr/bin/gp2c</dd> 
<dt><i>GP</i></dt> 
<dd>Path to the <i>gp</i> calculator, default: /usr/bin/gp</dd>
</dl> <h2>FILES</h2>
<p><i>file.gp.c</i> The C output of <b>gp2c</b>.</p>
<dl> 
<dt><i>file.gp.so</i></dt> 
<dd>The GP loadable module.</dd> 
<dt><i>file.gp.run</i></dt> 
<dd>The commands to load the module. Once a module is compiled, you can load it inside a <b>gp</b> session by running this script.</dd>
</dl> <h2>COPYING</h2>
<p>Copyright 2000-2018 The PARI Group</p>
<p>GP2C is free software, covered by the GNU General Public License, and you are welcome to change it and/or distribute copies of it under certain conditions. There is absolutely no warranty for GP2C.</p> <h2>SEE ALSO</h2>
<p>The GP2C manual, <i>gp2c(1),</i> <i>gp2c-dbg(1),</i> <i>gp(1),</i> <i><a href="/docs/linux/man/1-gcc/">gcc</a>(1)</i></p>
