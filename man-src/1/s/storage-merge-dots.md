---
title: "storage-merge-dots(1)"
name: "storage-merge-dots"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storage-merge-dots/"
description: "storage-merge-dots – merge dot files created by storage2dot, adding inter links if possible"
---

<p>storage-merge-dots – merge dot files created by storage2dot, adding inter links if possible</p> <h2>VERSION</h2>
<p>version 2.06</p> <h2>SYNOPSIS</h2>
<p>storage-merge-dots [OPTIONS] DOTFILES...</p><pre><code>  Options:
    --vm VMNAME=HOSTNAME  associate vmname and hostname
    --help|-h             brief documentation
    --man                 full documentation</code></pre><p>This program can be used to merge several DOT files created by storage2dot and produce (on stdout) a new DOT file with all the machine storage states. If DOT files contains a host and a virtual machine storage state, then they should be linked toguether in the generated DOT file.</p><h2>OPTIONS</h2>
<dl> 
<dt><b>--vm VMNAME=HOSTNAME</b></dt> 
<dd>Use this option (possibly several times) in order to associate the <b>VMNAME</b> virtual machine name on the host to the <b>HOSTNAME</b> hostname of the virtual machine. By default, this program considers both are the same.</dd>
</dl> <h2>AUTHOR</h2>
<p>Vincent Danjean &lt;Vincent.Danjean@ens-lyon.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014-2023 by Vincent Danjean.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
