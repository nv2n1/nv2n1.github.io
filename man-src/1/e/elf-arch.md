---
title: "elf-arch(1)"
name: "elf-arch"
section: "1"
letter: "e"
url: "/docs/linux/man/1-elf-arch/"
description: "elf-arch – recognize architecture of an ELF executable/shlib"
---

<p>elf-arch – recognize architecture of an ELF executable/shlib</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>elf-arch </b><i>&lt;file&gt;</i></dt> 
<dd>says the arch of given binary</dd> 
<dt><b>elf-arch</b> <b>-a</b> <b><i>&lt;arch&gt;</i></b><i> </i><b><i></i><i>&lt;file&gt;</i></b></dt> 
<dd>checks if <i>&lt;file&gt;</i> matches ABI <i>&lt;arch&gt;</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>elf-arch</b> detects the kernel ABI needed to run a given binary, and prints its Debian arch name. This doesn't necessarily mean the arch can actually run that program/library: markings available in the ELF header are pretty much restricted to just word width, endianness and instruction set family. Architectures can also differ by the set of syscalls they use (although these can usually be mixed) or required CPU instructions; you can't generally distinguish between those other than trying to run the program.</p>
<p>The difference usually shows in the kernel refusing to run a binary vs executing it and crashing at runtime.</p>
<p>Thus, as far as ELF markings are concerned, there's often a set of Debian architectures which are aliases for the same kernel arch.</p> <h3><b>-a</b> <i>&lt;arch&gt;</i></h3>
<p>With this option, elf-arch instead of printing the detected architecture will check if <i>&lt;arch&gt;</i> matches one of aliases for the file, and return an exit code: 0 if there's a plausible match, non-zero if the given arch won't even try executing that file.</p>
