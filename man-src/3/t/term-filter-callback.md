---
title: "Term::Filter::Callback(3)"
name: "term-filter-callback"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-filter-callback/"
description: "Term::Filter::Callback – Simple callback-based wrapper for Term::Filter"
---

<p>Term::Filter::Callback – Simple callback-based wrapper for Term::Filter</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>  use Term::Filter::Callback;
  my $term = Term::Filter::Callback-&gt;new(
      callbacks =&gt; {
          munge_input =&gt; sub {
              my $self = shift;
              my ($got) = @_;
              $got =~ s/\ce/E-  Elbereth\n/g;
              $got;
          },
          munge_output =&gt; sub {
              my $self = shift;
              my ($got) = @_;
              $got =~ s/(Elbereth)/\e[35m$1\e[m/g;
              $got;
          },
      },
  );
  $term-&gt;run('nethack');</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a callback-based API to Term::Filter. The desired callbacks can just be passed into the constructor of this class, rather than requiring a new class to be manually defined. This class consumes the Term::Filter role, so the rest of the documentation in that module applies here.</p> <h2>ATTRIBUTES</h2> <h3>callbacks</h3>
<p>A hashref of callbacks for Term::Filter. The keys are callback names and the values are coderefs to call for those callbacks.</p> <h2>AUTHOR</h2>
<p>Jesse Luehrs &lt;doy at tozt dot net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jesse Luehrs.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
