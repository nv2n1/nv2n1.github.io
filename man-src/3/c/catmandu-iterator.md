---
title: "Catmandu::Iterator(3)"
name: "catmandu-iterator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-iterator/"
description: "Catmandu::Iterator – Base class for all Catmandu iterators"
---

<p>Catmandu::Iterator – Base class for all Catmandu iterators</p> <h2>SYNOPSIS</h2>
<pre><code>  package My::MockIterator;
  use Catmandu;
  use Moo;
  with 'Catmandu::Iterable';
  sub generator {
    sub {
        # Generator some random data
        +{ random =&gt; rand };
    }
  }
  package main;
  my $it = My::MockIterator-&gt;new;
  my $first = $it-&gt;first;
  $it-&gt;each(sub {
  my $item = shift;
  print $item-&gt;{random} , "\n";
  });
  my $it2 = $it-&gt;map(sub { shift-&gt;{random} * 2 });</code></pre><h2>METHODS</h2> <h3>generator</h3>
<p>Should return a closure that generates one Perl hash.</p> <h2>INHERIT</h2>
<p>If you provide a generator, then the class will generator all methods from Catmandu::Iterable.</p> <h2>SEE ALSO</h2>
<p>Catmandu::Iterable</p>
