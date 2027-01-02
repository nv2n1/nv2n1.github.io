---
title: "Test::Attean::Store::LDF::Role::CreateStore(3)"
name: "test-attean-store-ldf-role-createstore"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-attean-store-ldf-role-createstore/"
description: "Test::Attean::Store::LDF::Role::CreateStore – Create a LDF store for tests"
---

<p>Test::Attean::Store::LDF::Role::CreateStore – Create a LDF store for tests</p> <h2>SYNOPSIS</h2>
<p>Either:</p><pre><code>  use Test::More;
  use Test::Roo;
  with 'Test::Attean::TripleStore', 'Test::Attean::Store::LDF::Role::CreateStore';
  run_me;
  done_testing;</code></pre><p>or:</p><pre><code>  package TestCreateStore {
        use Moo;
        with 'Test::Attean::Store::LDF::Role::CreateStore';
  };
  my $triples = [
                                   triple(iri('http://example.org/bar'), iri('http://example.org/c'), iri('http://example.org/foo')),
               # [...]
                                  ];
  my $test = TestCreateStore-&gt;new;
  my $store = $test-&gt;create_store(triples =&gt; $triples);</code></pre><h2>DESCRIPTION</h2>
<p>There are two ways of using this. The original idea is to use it to test a triple/quad that uses Test::Attean::TripleStore, like in the first example in the synopsis.</p>
<p>It is also possible to utilize this role like in the second example to create a store for testing other parts of the code too. In that example, first wrap a class around the role, then create an arrayref of triples, which should be used to populate the store. Then, instantiate an object of the class, and call it's &quot;create_store&quot; method with the triples. Now, you have a proper store that can be used in tests.</p> <h2>AUTHOR</h2>
<p>Kjetil Kjernsmo &lt;kjetilk@cpan.org&gt;. Patrick Hochstenbach &quot;&lt;patrick.hochstenbach@ugent.be&gt;&quot;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2015 by Patrick Hochstenbach. This software is copyright (c) 2015, 2016 by Kjetil Kjernsmo.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
