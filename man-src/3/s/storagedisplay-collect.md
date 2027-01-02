---
title: "StorageDisplay::Collect(3)"
name: "storagedisplay-collect"
section: "3"
letter: "s"
url: "/docs/linux/man/3-storagedisplay-collect/"
description: "StorageDisplay::Collect – modules required to collect data."
---

<p>StorageDisplay::Collect – modules required to collect data.</p> <h2>VERSION</h2>
<p>version 2.06</p>
<p>Main class, allows one to register collectors and run them (through the collect method)</p>
<p>Collectors will be registered when their class is loaded</p>
<p>Wrapper around JSON:PP as old versions do not support the boolean_value method.</p>
<p>Base (abstract) class to run command to collect infos</p>
<p>Only one instance should be created</p>
<p># sub classes must implement open_cmd_pipe and open_cmd_pipe_root</p>
<p>Run commands locally</p>
<p>Run commands through SSH</p>
<p>Record commands</p>
<p>Used to declare a class to be a collector.</p>
<p>The collector will be registered</p>
<p>Base class for collectors</p> <h2>AUTHOR</h2>
<p>Vincent Danjean &lt;Vincent.Danjean@ens-lyon.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014-2023 by Vincent Danjean.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
