---
title: "Clone::Choose(3)"
name: "clone-choose"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clone-choose/"
description: "Clone::Choose – Choose appropriate clone utility"
---

<p>Clone::Choose – Choose appropriate clone utility</p> <h2>SYNOPSIS</h2>
<pre><code>  use Clone::Choose;
  my $data = {
      value =&gt; 42,
      href  =&gt; {
          set   =&gt; [ 'foo', 'bar' ],
          value =&gt; 'baz',
      },
  };
  my $cloned_data = clone $data;
  # it's also possible to use Clone::Choose and pass a clone preference
  use Clone::Choose qw(:Storable);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Clone::Choose&quot; checks several different modules which provides a &quot;clone()&quot; function and selects an appropriate one. The default preference is</p>

<pre>  Clone
  Storable
  Clone::PP
</pre>
<p>This list might evolve in future. Please see &quot;EXPORTS&quot; how to pick a particular one.</p> <h2>EXPORTS</h2>
<p>&quot;Clone::Choose&quot; exports &quot;clone()&quot; by default.</p>
<p>One can explicitly import &quot;clone&quot; by using</p>

<pre>  use Clone::Choose qw(clone);
</pre>
<p>or pick a particular &quot;clone&quot; implementation</p>

<pre>  use Clone::Choose qw(:Storable clone);
</pre>
<p>The exported implementation is resolved dynamically, which means that any using module can either rely on the default backend preference or choose a particular one.</p>
<p>It is also possible to select a particular &quot;clone&quot; backend by setting the environment variable CLONE_CHOOSE_PREFERRED_BACKEND to your preferred backend.</p>
<p>This also means, an already chosen import can't be modified like</p>

<pre>  use Clone::Choose qw(clone :Storable);
</pre>
<p>When one seriously needs different clone implementations, our <i>recommended</i> way to use them would be:</p>

<pre>  use Clone::Choose (); # do not import
  my ($xs_clone, $st_clone);
  { local @Clone::Choose::BACKENDS = (Clone =&gt; &quot;clone&quot;); $xs_clone = Clone::Choose-&gt;can(&quot;clone&quot;); }
  { local @Clone::Choose::BACKENDS = (Storable =&gt; &quot;dclone&quot;); $st_clone = Clone::Choose-&gt;can(&quot;clone&quot;); }
</pre>
<p>Don't misinterpret <i>recommended</i> - modifying @Clone::Choose::BACKENDS has a lot of pitfalls and is unreliable beside such small examples. Do not hesitate open a request with an appropriate proposal for choosing implementations dynamically.</p>
<p>The use of @Clone::Choose::BACKENDS is discouraged and will be deprecated as soon as anyone provides a better idea.</p> <h2>PACKAGE METHODS</h2> <h3>backend</h3>
<p>&quot;backend&quot; tells the caller about the dynamic chosen backend:</p>

<pre>  use Clone::Choose;
  say Clone::Choose-&gt;backend; # Clone
</pre>
<p>This method currently exists for debug purposes only.</p> <h3>get_backends</h3>
<p>&quot;get_backends&quot; returns a list of the currently supported backends.</p> <h2>AUTHOR</h2>
<pre>  Jens Rehsack &lt;rehsack at cpan dot org&gt;
  Stefan Hermes &lt;hermes at cpan dot org&gt;
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-Clone-Choose at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Clone-Choose&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Clone::Choose
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Clone-Choose&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Clone-Choose&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Clone-Choose&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Clone-Choose/&gt;</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<pre>  Copyright 2017 Jens Rehsack
  Copyright 2017 Stefan Hermes
</pre>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p> <h2>SEE ALSO</h2>
<p>Clone, Clone::PP, Storable</p>
