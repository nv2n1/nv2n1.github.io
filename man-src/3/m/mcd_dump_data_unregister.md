---
title: "mcd_dump_data_unregister(3)"
name: "mcd_dump_data_unregister"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mcd_dump_data_unregister/"
description: "mcd_dump_data_unregister – unregister previously registered dump data"
---

<p>mcd_dump_data_unregister – unregister previously registered dump data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;minicoredumper.h&gt;
int mcd_dump_data_unregister(mcd_dump_data_t dd);</code></pre><p>Compile and link with -lminicoredumper.</p><h2>DESCRIPTION</h2>
<p>The <b>mcd_dump_data_unregister</b>() function unregisters dump data previously registered with <b>mcd_dump_data_register_bin</b>(3), <b>mcd_dump_data_register_text</b>(3), <b>mcd_vdump_data_register_text</b>(3). <i>dd</i> is a pointer to the registered dump that was saved during registration.</p> <h2>RETURN VALUE</h2>
<p><b>mcd_dump_data_unregister</b>() returns 0 on success, otherwise an error value is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOKEY</b></dt> 
<dd><i>dd</i> was not found in the list of registered dumps.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>libminicoredumper</b>(7), <b>mcd_dump_data_register_bin</b>(3), <b>mcd_dump_data_register_text</b>(3), <b>mcd_vdump_data_register_text</b>(3)</p>
<p>The DiaMon Workgroup: &lt;http://www.diamon.org&gt;</p>
