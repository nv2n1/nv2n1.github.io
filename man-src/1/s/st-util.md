---
title: "st-util(1)"
name: "st-util"
section: "1"
letter: "s"
url: "/docs/linux/man/1-st-util/"
description: "st-util – Run GDB server to interact with STM32 device"
---

<p>st-util – Run GDB server to interact with STM32 device</p> <h2>SYNOPSIS</h2>
<pre><code>st-util [&lt;ARGS&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Start a GDB server to interact with a STM32 device Run the main binary of the local package (src/main.rs).</p>
<p>If a port number is not specified using the <b>–listen_port</b> option, the default <b>4242</b> port will be used.</p>
<p>Stlink version 2 is used by default unless the option <b>–stlinkv1</b> is given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print this message.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information</dd> 
<dt><b>-v <i>XX</i>, --verbose=XX</b></dt> 
<dd>Specify a specific verbosity level (0..99)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Specify generally verbose logging</dd> 
<dt><b>-s <i>X</i>, --stlink_version=X</b></dt> 
<dd>Choose what version of stlink to use, (defaults to 2)</dd> 
<dt><b>-1, --stlinkv1</b></dt> 
<dd>Force stlink version 1</dd> 
<dt><b>-p <i>4242</i>, --listen_port=1234</b></dt> 
<dd>Set the gdb server listen port. (default port: 4242)</dd> 
<dt><b>-m, --multi</b></dt> 
<dd>Set gdb server to extended mode. st-util will continue listening for connections after disconnect.</dd> 
<dt><b>-n, --no-reset</b></dt> 
<dd>Do not reset board on connection.</dd> 
<dt><b>--semihosting</b></dt> 
<dd>Enable ARM Semihosting output on stdout</dd>
</dl> <h2>EXAMPLES</h2>
<p>Run GDB server on port 4500 and connect to it</p>
<dl> 
 
<dd> <pre>$ st-util -p 4500
$ gdb
(gdb) target extended-remote localhost:4500
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>st-flash(1), st-info(1)</p> <h2>COPYRIGHT</h2>
<p>This work is copyrighted. Stlink contributors. See <i>LICENSE</i> file in the stlink source distribution.</p>
