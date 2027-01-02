---
title: "blood-elf(1)"
name: "blood-elf"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blood-elf/"
description: "blood-elf – Get mescc with dwarfs"
---

<p>blood-elf – Get mescc with dwarfs</p>
 <h2>SYNOPSIS</h2>
<pre><code>blood-elf --file FILE [--output FILE --64]</code></pre><h2>DESCRIPTION</h2>
<p>blood-elf exists to generate ELF debug tables in M1-macro format from M1-macro assembly files.</p>
<p>At its core is read until you find :LABEL and then add it to the list of things to output. It will ignore labels that have '_' prefixing their name. eg :_foo will not get an entry. If no output is specified, the result will be sent to Standard Out.</p>
<p>Fortunately the only architecture difference that you need to concern yourself with is if your binary is going to be 64bits or 32bits (which is the default) and to pass the flag: --64 should you need that alternate format</p>
 <h2>EXAMPLES</h2>
<p>Typically, blood-elf will be called in scripts used in bootstrapping <br/> # blood-elf -f cc.M1 -o cc-footer.M1 <br/> # blood-elf --file cc.M1 --64 --output cc-footer.M1</p>
 <h2>COMPATIBILITY</h2>
<p>blood-elf is compatible with all Turing complete machines; even the ones that try to be Turing complete -1.</p>
 <h2>AUTHORS</h2>
<p>Jeremiah Orians &lt;Jeremiah@pdp10.guru&gt; <br/> Jan (janneke) Nieuwenhuizen &lt;janneke@gnu.org&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2016-2019 Jeremiah Orians &lt;Jeremiah@pdp10.guru&gt; <br/> Copyright 2017 Jan Nieuwenhuizen &lt;janneke@gnu.org&gt; <br/> License GPLv3+.</p>
 <h2>SEE ALSO</h2>
<p>M1(1), hex2(1), kaem(1), <a href="/docs/linux/man/2-syscalls/">syscalls</a>(2)</p>
