---
title: "kaem(1)"
name: "kaem"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kaem/"
description: "kaem – Like running with scissors but shell scripts without a shell"
---

<p>kaem – Like running with scissors but shell scripts without a shell</p>
 <h2>SYNOPSIS</h2>
<pre><code>kaem [--file FILE --strict --verbose --nightmare-mode]</code></pre><h2>DESCRIPTION</h2>
<p>kaem exists to be the most minimal shell needed in the bootstrap processes; that has the ability to function as an init thus allowing the bootstrap to occur with only itself and a hex0 assembler as the only binaries running on the system.</p>
<p>At its core is read a line (except when the line is terminated with a '\', when it is read the next line too) and then collect the arguments into an array, lookup the program in the path provided by the name or if not found in the ENVIRONMENT and then execute the program with the specified options.</p>
<p>If no filename is passed, it then attempts to execute a file called kaem.run; which is the standard name for kaem scripts. If you wish for kaem to stop when one of the lines throws or returns an error code, simply add --strict. If you wish to see what is being executed, simply add --verbose. If you hate dealing with an environment and want to eliminate it entirely --nightmare-mode.</p>
 <h2>EXAMPLES</h2>
<p>Typically, kaem will be in running scripts used in bootstrapping <br/> # kaem --verbose --strict <br/> # kaem -f bootstrap.sh --nightmare-mode</p>
 <h2>COMPATIBILITY</h2>
<p>kaem is compatible with all Turing complete machines; even the ones that try to be Turing complete -1</p>
 <h2>AUTHORS</h2>
<p>Jeremiah Orians &lt;Jeremiah@pdp10.guru&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2016-2019 Jeremiah Orians &lt;Jeremiah@pdp10.guru&gt; <br/> License GPLv3+.</p>
 <h2>SEE ALSO</h2>
<p>M1(1), hex2(1), blood-elf(1), get_machine(1), <a href="/docs/linux/man/2-syscalls/">syscalls</a>(2)</p>
