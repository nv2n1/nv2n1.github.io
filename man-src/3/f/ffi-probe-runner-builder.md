---
title: "FFI::Probe::Runner::Builder(3)"
name: "ffi-probe-runner-builder"
section: "3"
letter: "f"
url: "/docs/linux/man/3-ffi-probe-runner-builder/"
description: "FFI::Probe::Runner::Builder – Probe runner builder for FFI"
---

<p>FFI::Probe::Runner::Builder – Probe runner builder for FFI</p> <h2>VERSION</h2>
<p>version 2.11</p> <h2>SYNOPSIS</h2>
<pre><code> use FFI::Probe::Runner::Builder;
 my $builder = FFI::Probe::Runner::Builder-&gt;new
   dir =&gt; "/foo/bar",
 );
 my $exe = $builder-&gt;build;</code></pre><h2>DESCRIPTION</h2>
<p>This is a builder class for the FFI probe runner. It is mostly only of interest if you are hacking on FFI::Platypus itself.</p>
<p>The interface may and will change over time without notice. Use in external dependencies at your own peril.</p> <h2>CONSTRUCTORS</h2> <h3>new</h3>
<pre> my $builder = FFI::Probe::Runner::Builder-&gt;new(%args);
</pre>
<p>Create a new instance.</p>
<dl> 
<dt>dir</dt> 
<dd>The root directory for where to place the probe runner files. Will be created if it doesn't already exist. The default makes sense for when FFI::Platypus is being built.</dd>
</dl> <h2>METHODS</h2> <h3>dir</h3>
<pre> my $dir = $builder-&gt;dir(@subdirs);
</pre>
<p>Returns a subdirectory from the builder root. Directory will be created if it doesn't already exist.</p> <h3>cc</h3>
<pre> my @cc = @{ $builder-&gt;cc };
</pre>
<p>The C compiler to use. Returned as an array reference so that it may be modified.</p> <h3>ccflags</h3>
<pre> my @ccflags = @{ $builder-&gt;ccflags };
</pre>
<p>The C compiler flags to use. Returned as an array reference so that it may be modified.</p> <h3>optimize</h3>
<p>The C optimize flags to use. Returned as an array reference so that it may be modified.</p> <h3>ld</h3>
<pre> my @ld = @{ $builder-&gt;ld };
</pre>
<p>The linker to use. Returned as an array reference so that it may be modified.</p> <h3>ldflags</h3>
<pre> my @ldflags = @{ $builder-&gt;ldflags };
</pre>
<p>The linker flags to use. Returned as an array reference so that it may be modified.</p> <h3>libs</h3>
<pre> my @libs = @{ $builder-&gt;libs };
</pre>
<p>The library flags to use. Returned as an array reference so that it may be modified.</p> <h3>file</h3>
<pre> my $file = $builder-&gt;file(@subdirs, $filename);
</pre>
<p>Returns a file in a subdirectory from the builder root. Directory will be created if it doesn't already exist. File will not be created.</p> <h3>exe</h3>
<pre> my $exe = $builder-&gt;exe;
</pre>
<p>The name of the executable, once it is built.</p> <h3>source</h3>
<pre> my $source = $builder-&gt;source;
</pre>
<p>The C source for the probe runner.</p> <h3>extract</h3>
<pre> $builder-&gt;extract;
</pre>
<p>Extract the source for the probe runner.</p> <h3>run</h3>
<pre> $builder-&gt;run($type, @command);
</pre>
<p>Runs the given command. Dies if the command fails.</p> <h3>run_list</h3>
<pre> $builder-&gt;run($type, \@command, \@command, ...);
</pre>
<p>Runs the given commands in order until one succeeds. Dies if they all fail.</p> <h3>build</h3>
<pre> my $exe = $builder-&gt;build;
</pre>
<p>Builds the probe runner. Returns the path to the executable.</p> <h2>AUTHOR</h2>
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
