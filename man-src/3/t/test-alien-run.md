---
title: "Test::Alien::Run(3)"
name: "test-alien-run"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-alien-run/"
description: "Test::Alien::Run – Run object"
---

<p>Test::Alien::Run – Run object</p> <h2>VERSION</h2>
<p>version 2.84</p> <h2>SYNOPSIS</h2>
<pre><code> use Test2::V0;
 use Test::Alien;
 
 run_ok([ $^X, -e =&gt; 'print "some output"; exit 22'])
   -&gt;exit_is(22)
   -&gt;out_like(qr{some});</code></pre><h2>DESCRIPTION</h2>
<p>This class stores information about a process run as performed by Test::Alien#run_ok. That function is the <i>ONLY</i> way to create an instance of this class.</p> <h2>ATTRIBUTES</h2> <h3>out</h3>
<pre> my $str = $run-&gt;out;
</pre>
<p>The standard output from the run.</p> <h3>err</h3>
<pre> my $str = $run-&gt;err;
</pre>
<p>The standard error from the run.</p> <h3>exit</h3>
<pre> my $int = $run-&gt;exit;
</pre>
<p>The exit value of the run.</p> <h3>signal</h3>
<pre> my $int = $run-&gt;signal;
</pre>
<p>The signal that killed the run, or zero if the process was terminated normally.</p> <h2>METHODS</h2>
<p>These methods return the run object itself, so they can be chained, as in the synopsis above.</p> <h3>success</h3>
<pre> $run-&gt;success;
 $run-&gt;success($message);
</pre>
<p>Passes if the process terminated normally with an exit value of 0.</p> <h3>exit_is</h3>
<pre> $run-&gt;exit_is($exit);
 $run-&gt;exit_is($exit, $message);
</pre>
<p>Passes if the process terminated with the given exit value.</p> <h3>exit_isnt</h3>
<pre> $run-&gt;exit_isnt($exit);
 $run-&gt;exit_isnt($exit, $message);
</pre>
<p>Passes if the process terminated with an exit value of anything but the given value.</p> <h3>out_like</h3>
<pre> $run-&gt;out_like($regex);
 $run-&gt;out_like($regex, $message);
</pre>
<p>Passes if the output of the run matches the given pattern.</p> <h3>out_unlike</h3>
<pre> $run-&gt;out_unlike($regex);
 $run-&gt;out_unlike($regex, $message);
</pre>
<p>Passes if the output of the run does not match the given pattern.</p> <h3>err_like</h3>
<pre> $run-&gt;err_like($regex);
 $run-&gt;err_like($regex, $message);
</pre>
<p>Passes if the standard error of the run matches the given pattern.</p> <h3>err_unlike</h3>
<pre> $run-&gt;err_unlike($regex);
 $run-&gt;err_unlike($regex, $message);
</pre>
<p>Passes if the standard error of the run does not match the given pattern.</p> <h3>note</h3>
<pre> $run-&gt;note;
</pre>
<p>Send the output and standard error as test note.</p> <h3>diag</h3>
<pre> $run-&gt;diag;
</pre>
<p>Send the output and standard error as test diagnostic.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>Test::Alien</dt> 

</dl> <h2>AUTHOR</h2>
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
