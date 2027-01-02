---
title: "FFI::Probe::Runner::Result(3)"
name: "ffi-probe-runner-result"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-probe-runner-result/"
description: "FFI::Probe::Runner::Result – The results from a probe run."
---

<p>FFI::Probe::Runner::Result – The results from a probe run.</p> <h2>VERSION</h2>
<p>version 2.11</p>   <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $result = FFI::Probe::Runner::Result-&gt;new(%args);
</pre>
<p>Creates a new instance of the class.</p> <h2>METHODS</h2> <h3>stdout</h3>
<pre> my $stdout = $result-&gt;stdout;
</pre> <h3>stderr</h3>
<pre> my $stderr = $result-&gt;stderr;
</pre> <h3>rv</h3>
<pre> my $rv = $result-&gt;rv;
</pre> <h3>signal</h3>
<pre> my $signal = $result-&gt;signal;
</pre> <h3>pass</h3>
<pre> my $pass = $result-&gt;pass;
</pre> <h2>AUTHOR</h2>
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
