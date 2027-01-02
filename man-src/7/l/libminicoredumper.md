---
title: "libminicoredumper(7)"
name: "libminicoredumper"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libminicoredumper/"
description: "libminicoredumper – a library for registering application data for dumping with the minicoredumper(8)"
---

<p>libminicoredumper – a library for registering application data for dumping with the <b>minicoredumper</b>(8)</p> <h2>DESCRIPTION</h2>
<p><b>libminicoredumper</b> provides an interface for registering binary and text data for dumping with the <b>minicoredumper</b>(8). The data can be dumped into a <b><a href="/docs/linux/man/5-core/">core</a></b>(5) file (in case this application crashes), or into separate files for simple access.</p>
<p>If any data is registered for dumping, an anonymous UNIX domain socket is used to send a message to <b>minicoredumper_regd</b>(8), thus registering this application with the <b>minicoredumper</b>(8). When some other application crashes, the <b>minicoredumper</b>(8) will dump the registered data from this application as well. This feature allows variable information from multiple applications to be dumped soon after any application crashes. To minimize the time between an application crash and the dumping of other registered applications, the <b>minicoredumper</b>(8) uses PTRACE_SEIZE and PTRACE_INTERRUPT to temporarily pause registered applications until all dumping is complete.</p> <h2>SEE ALSO</h2>
<p><b>mcd_dump_data_register_bin</b>(3), <b>mcd_dump_data_register_text</b>(3), <b>mcd_dump_data_unregister</b>(3), <b>minicoredumper</b>(8), <b>minicoredumper.cfg.json</b>(5), <b>minicoredumper.recept.json</b>(5), <b>minicoredumper_regd</b>(8), <b>minicoredumper_trigger</b>(8), <b>coreinject</b>(1) <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2)</p>
<p>The DiaMon Workgroup: &lt;http://www.diamon.org&gt;</p>
