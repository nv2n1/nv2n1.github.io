---
title: "coreinject(1)"
name: "coreinject"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coreinject/"
description: "coreinject – inject binary dumps from minicoredumper(8) into a core file"
---

<p>coreinject – inject binary dumps from <b>minicoredumper</b>(8) into a core file</p> <h2>SYNOPSIS</h2>
<pre><code>coreinject [OPTION]... core symbol.map binary-dump...</code></pre><h2>DESCRIPTION</h2>
<p>If an application using <b>libminicoredumper</b>(7) registers a binary dump to not be included in the core file, the <b>minicoredumper</b>(8) will create a separate dump file containing the contents of that variable. A symbol map file <i>symbol.map</i> is also created by the <b>minicoredumper</b>(8)<b>.</b> Using these files, <b>coreinject</b> can inject that binary data into the stripped <i>core</i> file for use with <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1).</p>
<p>The options are as follows:</p>
<dl> 
<dt><b>--data=</b><i>IDENT</i>:<i>SIZE</i>@<i>SRCFILE</i>+<i>SRCOFF</i></dt> 
<dd>Inject <i>SIZE</i> bytes of data at offset <i>SRCOFF</i> of file <i>SRCFILE</i> to the <b><a href="/docs/linux/man/5-core/">core</a></b>(5). The data is injected at the location of the <i>IDENT</i> as stored in the symbol map. This option is useful for injecting data other than that which was actually dumped by the <b>minicoredumper</b>(8).</dd>
</dl> <h2>NOTES</h2>
<p>If the binary dump used <i>MCD_DATA_PTR_DIRECT</i>, the separate binary file contains exactly that data. If <i>MCD_DATA_PTR_INDIRECT</i> was used, the separate binary file contains first the pointer value followed by the data pointed to by the pointer.</p> <h2>EXAMPLE</h2>
<p>Insert the binary data in <i>bdump.bin</i> into <i>core</i>.</p>

<p>coreinject core symbol.map bdump.bin</p> <h2>SEE ALSO</h2>
<p><b>minicoredumper</b>(8), <b>libminicoredumper</b>(7), <b>mcd_dump_data_register_bin</b>(3)</p>
<p>The DiaMon Workgroup: &lt;http://www.diamon.org&gt;</p>
