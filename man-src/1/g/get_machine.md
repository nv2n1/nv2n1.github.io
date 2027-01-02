---
title: "get_machine(1)"
name: "get_machine"
section: "1"
letter: "g"
url: "/docs/linux/man/1-get_machine/"
description: "get_machine – identify running hardware architecture"
---

<p>get_machine – identify running hardware architecture</p>
 <h2>SYNOPSIS</h2>
<pre><code>get_machine [ --exact --override OVERRIDE --os ]</code></pre><h2>DESCRIPTION</h2>
<p>get_machine exists to make simple shell scripts that need to know that hardware architecture it is assuming or what host operating system is being used.</p>
<p>At its core is figure out the general hardware architecture and return it as quickly as possible. Although it is sometimes useful to return something different; which is why --override exists and thus what ever is supplied by with it is returned. Scripts that wish to expose that can leverage the environment variable GET_MACHINE_FLAGS to allow efficient overriding in their scripts. Or if they wish to only override what Operating system is running the environment variable GET_MACHINE_OS_FLAGS should be used. <br/> If one wishes for something more exact than x86 or amd64, the option --exact will return more specific values like i686-pae. <br/> Should one desire to know the host operating system: --os <br/> A word of warning; --override always will take top precedence and can return anything you desire.</p>
 <h2>EXAMPLES</h2>
<p>Typically, get_machine will be in scripts used in bootstrapping <br/> # get_machine <br/> # get_machine --override &quot;I am the very model of a modern major general&quot; <br/> # get_machine ${GET_MACHINE_FLAGS} <br/> # get_machine ${GET_MACHINE_OS_FLAGS} --os</p>
 <h2>COMPATIBILITY</h2>
<p>get_machine is compatible with all Turing complete machines; even the ones that try to be Turing complete -1</p>
 <h2>AUTHORS</h2>
<p>Jeremiah Orians &lt;Jeremiah@pdp10.guru&gt;</p>
 <h2>COPYRIGHT</h2>
<p>Copyright 2016-2021 Jeremiah Orians &lt;Jeremiah@pdp10.guru&gt; <br/> License GPLv3+.</p>
 <h2>SEE ALSO</h2>
<p>M1(1), hex2(1), blood-elf(1), kaem(1), <a href="/docs/linux/man/2-syscalls/">syscalls</a>(2)</p>
