---
title: "gp2c-dbg(1)"
name: "gp2c-dbg"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gp2c-dbg/"
description: "GP2C-DBG – The GP to C debugger driver"
---

<p>GP2C-DBG – The GP to C debugger driver</p> <h2>DESCRIPTION</h2>
<p>gp2c-dbg <i>[gp2c options] [file.gp]</i></p>
<p>Compile <i>file.gp</i> with <b>gp2c</b> and launch a debugger session of gp where the functions of <i>file.gp</i> are loaded. [gp2c options] are passed to <b>gp2c</b>.</p>
<p>gp2c-dbg <i>file.c</i></p>
<p>Compile <i>file.c</i> and launch a debugger session of <b>gp</b> where the functions of <i>file.c</i> are loaded. The file <i>file.c</i> must have suitable <i>GP;install()</i> lines.</p> <h2>USAGE</h2>
<p>Since there is no debugger for the GP language, <b>gp2c-dbg</b> allows to debug GP scripts with the C debugger. To catch <b>PARI</b> errors, you can set a break point on the function &quot;pari_err&quot;. Note that your functions will not be loaded until <b>gp</b> read the .run file.</p> <h2>FILES</h2>
<p><i>file.gp.c</i> The C output of <b>gp2c</b>.</p>
<dl> 
<dt><i>file.gp.so</i></dt> 
<dd>The GP loadable module.</dd> 
<dt><i>file.gp.run</i></dt> 
<dd>The commands to load the module. Once a module is compiled, you can load it inside a <b>gp</b> session by running this script.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>GP2C</i></dt> 
<dd>Path to the gp2c compiler, default: /usr/bin/gp2c</dd> 
<dt><i>GP_DBG</i></dt> 
<dd>Path to the gp calculator, default: /usr/bin/gp</dd> 
<dt><i>GP2C_DBG</i></dt> 
<dd>Command to start the debugger, default: &quot;gdb --args&quot;</dd>
</dl> <h2>COPYING</h2>
<p>Copyright 2000-2018 The PARI Group</p>
<p>GP2C is free software, covered by the GNU General Public License, and you are welcome to change it and/or distribute copies of it under certain conditions. There is absolutely no warranty for GP2C.</p> <h2>SEE ALSO</h2>
<p>The GP2C manual, <i>gp2c-run(1),</i> <i>gp2c(1),</i> <i>gp(1),</i> <i><a href="/docs/linux/man/1-gdb/">gdb</a>(1)</i></p>
