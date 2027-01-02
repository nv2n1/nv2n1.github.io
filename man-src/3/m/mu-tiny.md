---
title: "Mu::Tiny(3)"
name: "mu-tiny"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mu-tiny/"
description: "Mu::Tiny – NAE KING! NAE QUIN! NAE CAPTAIN! WE WILLNAE BE FOOLED AGAIN!"
---

<p>Mu::Tiny – NAE KING! NAE QUIN! NAE CAPTAIN! WE WILLNAE BE FOOLED AGAIN!</p> <h2>SYNOPSIS</h2>
<pre><code>  BEGIN {
    package Feegle;
  
    use Mu::Tiny;
  
    ro 'name';
    lazy plan =&gt; sub { 'PLN' };
  }
  
  my $rob = Feegle-&gt;new(name =&gt; 'Rob Anybody'); # name is required
  
  say $rob-&gt;plan; # outputs 'PLN'</code></pre><h2>DESCRIPTION</h2>
<p>This is the aaaabsoluuuute baaaaare minimumimumimum subset o' Mu, for those o' ye who value yer independence over yer sanity. It doesnae trouble wi' anythin' but the read-onlies, for tis a terrible thing to make a feegle try t' write.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $new = Feegle-&gt;new(%attrs|\%attrs);
</pre>
<p>The new method be inherited from &quot;Mu::Tiny::Object&quot; like a shiny thing or the duties o' a Kelda.</p>
<p>Ye may hand it a hash, or if ye already made yer own hash o' things, a reference to the one so pre-prepared.</p>
<p>An ye forget any o' the attrs declared as &quot;ro&quot;, then &quot;new&quot; will go waily waily waily and &quot;croak&quot; with a list of all that ye missed.</p> <h2>EXPORTS</h2> <h3>ro</h3>
<pre>  ro 'attr';
</pre>
<p>An &quot;ro&quot; attr be required and read only, and knows nothin' but its own name.</p> <h3>lazy</h3>
<pre>  lazy 'attr' =&gt; sub { &lt;build default value&gt; };
</pre>
<p>A &quot;lazy&quot; attr be read only but not required, an' if ye make us, we'll take a guess at what ye wanted, but only when we must.</p>
<p>If'n ye be slightly less lazy than us, then subclass and override yan &quot;_build_attr&quot; method t' change tha guess.</p> <h2>WHUT</h2>
<p>Dinnae fash yersel', Hamish, you prob'ly wanted Mu anyway.</p> <h2>APOLOGIES</h2>
<p>... to Terry Pratchett, Mithaldu, and probably everybody else as well.</p> <h2>AUTHOR</h2>
<pre> mst - Matt S. Trout (cpan:MSTROUT) &lt;mst@shadowcat.co.uk&gt;
</pre> <h2>CONTRIBUTORS</h2>
<p>None yet - maybe this software is perfect! (ahahahahahahahahaha)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2020 the Mu::Tiny &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
