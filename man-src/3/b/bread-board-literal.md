---
title: "Bread::Board::Literal(3)"
name: "bread-board-literal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bread-board-literal/"
description: "Bread::Board::Literal – service providing a literal value"
---

<p>Bread::Board::Literal – service providing a literal value</p> <h2>VERSION</h2>
<p>version 0.37</p> <h2>SYNOPSIS</h2>
<pre><code>  my $c = container PrettyBoring =&gt; as {
      # These are Bread::Board::Literal services
      service connect_string =&gt; 'dbi:mysql:boring_db';
      service service_url =&gt; 'http://api.example.com/v0/boring';
      # And some other services depending on them...
      service dbconn =&gt; (
          class =&gt; 'DBI',
          block =&gt; sub {
              my $s = shift;
              DBI-&gt;new($s-&gt;param('connect_string');
          },
          dependencies =&gt; wire_names(qw( connect_string )),
      );
      service service_request =&gt; (
          class =&gt; 'HTTP::Request',
          block =&gt; sub {
              my $s = shift;
              HTTP::Request-&gt;new(POST =&gt; $s-&gt;param('service_url'));
          },
          dependencies =&gt; wire_names(qw( service_url ));
      };
  };
  # OR to use directly:
  my $literal = Bread::Board::Literal-&gt;new(
      name  =&gt; 'the_answer_to_life_the_universe_and_everything',
      value =&gt; 42,
  );
  $c-&gt;add_service($literal);</code></pre><h2>DESCRIPTION</h2>
<p>A literal service is one that stores a literal scalar or reference for use in your Bread::Board.</p>
<p>Beware of using references in your literals as they may cause your Bread::Board to leak memory. If this is a concern, you may want to weaken your references.</p>
<p>See &quot;weaken&quot; in Scalar::Util.</p> <h2>ATTRIBUTES</h2> <h3>&quot;value&quot;</h3>
<p>Required attribute with read/write accessor. This is the value that &quot;get&quot; will return.</p> <h2>METHODS</h2> <h3>&quot;get&quot;</h3>
<p>Returns the &quot;value&quot;, unaltered.</p> <h3>&quot;clone_and_inherit_params&quot;</h3>
<p>Dies: a literal service is (essentially) a constant, it does not make sense to inherit from it.</p> <h2>AUTHOR</h2>
<p>Stevan Little &lt;stevan@iinteractive.com&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/stevan/BreadBoard/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2019, 2017, 2016, 2015, 2014, 2013, 2011, 2009 by Infinity Interactive.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
