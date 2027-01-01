---
title: "IPC::Run3::ProfPP(3)"
name: "ipc-run3-profpp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-ipc-run3-profpp/"
description: "IPC::Run3::ProfPP – Generate reports from IPC::Run3 profiling data"
---

<p>IPC::Run3::ProfPP – Generate reports from IPC::Run3 profiling data</p>  <h2>DESCRIPTION</h2>
<p>Used by IPC::Run3 and/or run3profpp to print out profiling reports for human readers. Use other classes for extracting data in other ways.</p>
<p>The output methods are plain text, override these (see the source for now) to provide other formats.</p>
<p>This class generates reports on each <b>run3_exit()</b> and <b>app_exit()</b> call.</p> <h2>METHODS</h2> <h3>&quot;IPC::Run3::ProfPP-&gt;new()&quot;</h3>
<p>Returns a new profile reporting object.</p> <h3>&quot;$profpp-&gt;handle_app_call()&quot;</h3> <h3>&quot;$profpp-&gt;handle_app_exit()&quot;</h3> <h3>&quot;$profpp-&gt;handle_run_exit()&quot;</h3>  <h2>COPYRIGHT</h2>
<pre>    Copyright 2003, R. Barrie Slaymaker, Jr., All Rights Reserved
</pre> <h2>LICENSE</h2>
<p>You may use this module under the terms of the BSD, Artistic, or GPL licenses, any version.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p>
