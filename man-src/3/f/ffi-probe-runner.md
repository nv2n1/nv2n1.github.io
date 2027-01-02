---
title: "FFI::Probe::Runner(3)"
name: "ffi-probe-runner"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-probe-runner/"
description: "FFI::Probe::Runner – Probe runner for FFI"
---

<p>FFI::Probe::Runner – Probe runner for FFI</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Probe::Runner;
 
 my $runner = FFI::Probe::Runner-&gt;new;
 $runner-&gt;run('foo.so');</code></pre><h2>DESCRIPTION</h2>
<p>This class executes code in a dynamic library for probing and detecting platform properties.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $runner = FFI::Probe::Runner-&gt;new(%args);
</pre>
<p>Creates a new instance.</p>
<dl> 
<dt>exe</dt> 
<dd>The path to the dlrun wrapper. The default is usually correct.</dd> 
<dt>flags</dt> 
<dd>The flags to pass into &quot;dlopen&quot;. The default is &quot;RTLD_LAZY&quot; on Unix and 0 on windows..</dd>
</dl> <h2>METHODS</h2> <h3>exe</h3>
<pre> my $exe = $runner-&gt;exe;
</pre>
<p>The path to the dlrun wrapper.</p> <h3>flags</h3>
<pre> my $flags = $runner-&gt;flags;
</pre>
<p>The flags to pass into &quot;dlopen&quot;.</p> <h3>verify</h3>
<pre> $runner-&gt;verify;
</pre>
<p>Verifies the dlrun wrapper is working. Throws an exception in the event of failure.</p> <h3>run</h3>
<pre> $runner-&gt;run($dll, @args);
</pre>
<p>Runs the &quot;dlmain&quot; function in the given dynamic library, passing in the given arguments. Returns a FFI::Probe::Runner::Result object which contains the results.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Bakkiaraj Murugesan (bakkiaraj)</p>
<p>Dylan Cali (calid)</p>
<p>pipcet</p>
<p>Zaki Mughal (zmughal)</p>
<p>Fitz Elliott (felliott)</p>
<p>Vickenty Fesunov (vyf)</p>
<p>Gregor Herrmann (gregoa)</p>
<p>Shlomi Fish (shlomif)</p>
<p>Damyan Ivanov</p>
<p>Ilya Pavlov (Ilya33)</p>
<p>Petr Písař (ppisar)</p>
<p>Mohammad S Anwar (MANWAR)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>Meredith (merrilymeredith, MHOWARD)</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Eric Brine (IKEGAMI)</p>
<p>szTheory</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Pete Houston (openstrike, HOUSTON)</p>
<p>Lukas Mai (MAUKE)</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
