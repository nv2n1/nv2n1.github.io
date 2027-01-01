---
title: "Math::Random::ISAAC::PP(3)"
name: "math-random-isaac-pp"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-random-isaac-pp/"
description: "Math::Random::ISAAC::PP – Pure Perl port of the ISAAC PRNG algorithm"
---

<p>Math::Random::ISAAC::PP – Pure Perl port of the ISAAC PRNG algorithm</p> <h2>VERSION</h2>
<p>version 1.004</p> <h2>SYNOPSIS</h2>
<p>This module implements the same interface as "Math::Random::ISAAC" and can be used as a drop-in replacement. However, it is recommended that you let the "Math::Random::ISAAC" module decide whether to use the PurePerl or XS version of this module, instead of choosing manually.</p><p>Selecting the backend to use manually really only has two uses:</p><ul> <li>If you are trying to avoid the small overhead incurred with dispatching method calls to the appropriate backend modules.</li> <li>If you are testing the module for performance and wish to explicitly decide which module you would like to use.</li>
</ul><p>Example code:</p><pre><code>  # With Math::Random::ISAAC
  my $rng = Math::Random::ISAAC-&gt;new(time);
  my $rand = $rng-&gt;rand();
  # With Math::Random::ISAAC::PP
  my $rng = Math::Random::ISAAC::PP-&gt;new(time);
  my $rand = $rng-&gt;rand();</code></pre><h2>DESCRIPTION</h2>
<p>See Math::Random::ISAAC for the full description.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  Math::Random::ISAAC::PP-&gt;new( @seeds )
</pre>
<p>Implements the interface as specified in &quot;Math::Random::ISAAC&quot;</p> <h3>rand</h3>
<pre>  $rng-&gt;rand()
</pre>
<p>Implements the interface as specified in &quot;Math::Random::ISAAC&quot;</p> <h3>irand</h3>
<pre>  $rng-&gt;irand()
</pre>
<p>Implements the interface as specified in &quot;Math::Random::ISAAC&quot;</p> <h2>SEE ALSO</h2>
<p>Math::Random::ISAAC</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website http://rt.cpan.org/NoAuth/Bugs.html?Dist=Math-Random-ISAAC</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Jonathan Yu &lt;jawnsy@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Legally speaking, this package and its contents are:</p>

<pre>  Copyright (c) 2011 by Jonathan Yu &lt;jawnsy@cpan.org&gt;.
</pre>
<p>But this is really just a legal technicality that allows the author to offer this package under the public domain and also a variety of licensing options. For all intents and purposes, this is public domain software, which means you can do whatever you want with it.</p>
<p>The software is provided &quot;AS IS&quot;, without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose and noninfringement. In no event shall the authors or copyright holders be liable for any claim, damages or other liability, whether in an action of contract, tort or otherwise, arising from, out of or in connection with the software or the use or other dealings in the software.</p>
