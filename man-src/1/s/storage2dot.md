---
title: "storage2dot(1)"
name: "storage2dot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storage2dot/"
description: "storage2dot – analyse and generate a graphical view of a machine storage"
---

<p>storage2dot – analyse and generate a graphical view of a machine storage</p> <h2>VERSION</h2>
<p>version 2.06</p> <h2>SYNOPSIS</h2>
<p>storage2dot [OPTIONS]</p><pre><code>  Options:
    --remote|-r MACHINE   collect data on MACHINE (through SSH)
    --collect-only|-c     generate plain data instead of dot file
    --data|-d FILE        use FILE as data source
    --output|-o FILE      write output into FILE
    --record-file FILE    record shell commandsinto FILE [for tests]
    --replay-file FILE    collect data from FILE [for tests]
    --help|-h             brief documentation
    --man                 full documentation</code></pre><p>This program can be used to collect data about the storage state from local or remote machines (through SSH) and use them to generate a DOT graphic representing them.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--remote MACHINE</b></dt> 
<dd>Collect storage data on MACHINE (through SSH). By default, local storage data are collected (without SSH).</dd> 
<dt><b>--collect-only</b></dt> 
<dd>By default, a DOT file is generated from the storage data. With this option, the program do not create the DOT file but only output the raw collected data for later analyze.</dd> 
<dt><b>--data FILE</b></dt> 
<dd>In order to generate the DOT file, use the provided data. <b>FILE</b> must have been created with the help of the previous option. No new data are collected when this option is used.</dd> 
<dt><b>--output FILE</b></dt> 
<dd>Write generated data (DOT by default) into <b>FILE</b> instead of the standard output.</dd> 
<dt><b>--record-file FILE</b></dt> 
<dd>Write shell commands (and their output) that are used to collect data into <b>FILE</b>. This is mainly used for reproducibility during tests.</dd> 
<dt><b>--replay-file FILE</b></dt> 
<dd>Use information from <b>FILE</b> instead of running real shell commands in order to collect data. <b>FILE</b> must be This is mainly used for reproducibility during tests.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd> 
<dt><b>--man</b></dt> 
<dd>Prints the manual page and exits.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>storage2dot -o state.dot</b></dt> 
<dd>Generate a DOT file representing the state of the storage on the local machine.</dd> 
<dt><b>storage2dot -r host -o state.dot</b></dt> 
<dd>Generate a DOT file representing the state of the storage on the remote <b>host</b> machine. Only perl (and its standard modules) are required on the remote machine. Of course, a SSH account is also required.</dd> 
<dt><b>storage2dot -c -o state.data</b></dt> 
<dd>Just collect data on current machine without generating a DOT file. Only perl (and its standard modules) are required on the current machine.</dd> 
<dt><b>storage2dot --data state.data -o state.dot</b></dt> 
<dd>Generate a DOT file representing the state of the storage recorded in the state.data file. Extra perl modules are required for this command.</dd> 
<dt><b>dot -Tpdf state.dot </b>&gt;<b> state.pdf</b></dt> 
<dd>Generate a PDF from the DOT file using <b><a href="/docs/linux/man/1-dot/">dot</a></b>(1).</dd>
</dl> <h2>AUTHOR</h2>
<p>Vincent Danjean &lt;Vincent.Danjean@ens-lyon.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014-2023 by Vincent Danjean.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
