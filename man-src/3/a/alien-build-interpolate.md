---
title: "Alien::Build::Interpolate(3)"
name: "alien-build-interpolate"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alien-build-interpolate/"
description: "Alien::Build::Interpolate – Advanced interpolation engine for Alien builds"
---

<p>Alien::Build::Interpolate – Advanced interpolation engine for Alien builds</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre> my $intr = Alien::Build::Interpolate-&gt;new;
</pre> <h3>add_helper</h3>
<pre> $intr-&gt;add_helper($name =&gt; $code);
 $intr-&gt;add_helper($name =&gt; $code, %requirements);
</pre> <h3>replace_helper</h3>
<pre> $intr-&gt;replace_helper($name =&gt; $code);
 $intr-&gt;replace_helper($name =&gt; $code, %requirements);
</pre> <h3>has_helper</h3>
<pre> my $coderef = $intr-&gt;has_helper($name);
</pre>
<p>Used to discover if a helper exists with the given name. Returns the code reference.</p> <h3>execute_helper</h3>
<pre> my $value = $intr-&gt;execute_helper($name);
</pre>
<p>This evaluates the given helper and returns the result.</p> <h3>interpolate</h3>
<pre> my $string = $intr-&gt;interpolate($template, $build);
 my $string = $intr-&gt;interpolate($template);
</pre>
<p>This takes a template and fills in the appropriate values of any helpers used in the template.</p>
<p>[version 2.58]</p>
<p>If you pass in an Alien::Build instance as the second argument, you can use properties as well as helpers in the template. Example:</p>

<pre> my $patch = $intr-&gt;template(&quot;%{.install.patch}/foo-%{.runtime.version}.patch&quot;, $build);
</pre> <h3>requires</h3>
<pre> my %requires = $intr-&gt;requires($template);
</pre>
<p>This returns a hash of modules required in order to execute the given template. The keys are the module names and the values are the versions. Version will be set to 0 if any version is sufficient.</p> <h3>clone</h3>
<pre> my $intr2 = $intr-&gt;clone;
</pre>
<p>This creates a clone of the interpolator.</p> <h2>AUTHOR</h2>
<p>Author: Graham Ollis &lt;plicease@cpan.org&gt;</p>
<p>Contributors:</p>
<p>Diab Jerius (DJERIUS)</p>
<p>Roy Storey (KIWIROY)</p>
<p>Ilya Pavlov</p>
<p>David Mertens (run4flat)</p>
<p>Mark Nunberg (mordy, mnunberg)</p>
<p>Christian Walde (Mithaldu)</p>
<p>Brian Wightman (MidLifeXis)</p>
<p>Zaki Mughal (zmughal)</p>
<p>mohawk (mohawk2, ETJ)</p>
<p>Vikas N Kumar (vikasnkumar)</p>
<p>Flavio Poletti (polettix)</p>
<p>Salvador Fandiño (salva)</p>
<p>Gianni Ceccarelli (dakkar)</p>
<p>Pavel Shaydo (zwon, trinitum)</p>
<p>Kang-min Liu (劉康民, gugod)</p>
<p>Nicholas Shipp (nshp)</p>
<p>Juan Julián Merelo Guervós (JJ)</p>
<p>Joel Berger (JBERGER)</p>
<p>Petr Písař (ppisar)</p>
<p>Lance Wicks (LANCEW)</p>
<p>Ahmad Fatoum (a3f, ATHREEF)</p>
<p>José Joaquín Atria (JJATRIA)</p>
<p>Duke Leto (LETO)</p>
<p>Shoichi Kaji (SKAJI)</p>
<p>Shawn Laffan (SLAFFAN)</p>
<p>Paul Evans (leonerd, PEVANS)</p>
<p>Håkon Hægland (hakonhagland, HAKONH)</p>
<p>nick nauwelaerts (INPHOBIA)</p>
<p>Florian Weimer</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011-2022 by Graham Ollis.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
