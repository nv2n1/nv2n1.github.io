---
title: "Devel::CheckCompiler(3)"
name: "devel-checkcompiler"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-checkcompiler/"
description: "Devel::CheckCompiler – Check the compiler's availability"
---

<p>Devel::CheckCompiler – Check the compiler's availability</p> <h2>SYNOPSIS</h2>
<pre><code>    use Devel::CheckCompiler;
    check_c99_or_exit();</code></pre><h2>DESCRIPTION</h2>
<p>Devel::CheckCompiler is checker for compiler's availability.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>&quot;check_c99()&quot;</dt> 
<dd>Returns true if the current system has a working C99 compiler, false otherwise.</dd> 
<dt>&quot;check_c99_or_exit()&quot;</dt> 
<dd>Check the current system has a working C99 compiler, if it's not available, exit by 0.</dd> 
<dt>&quot;check_compile($src: Str, %options)&quot;</dt> 
<dd>Compile $src as C code. Return 1 if it's available, 0 otherwise. <p>Possible options are:</p> </dd>
</dl> <dl> 
<dt>executable :Bool = false</dt> 
<dd>Check to see if generating executable is possible if this parameter is true.</dd> 
<dt>extra_linker_flags : Str | ArrayRef[Str]</dt> 
<dd>Any additional flags you wish to pass to the linker. This option is used only when &quot;executable&quot; option specified.</dd>
</dl>  <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF@ GMAIL COM&gt;</p> <h2>SEE ALSO</h2>
<p>ExtUtils::CBuilder</p> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
