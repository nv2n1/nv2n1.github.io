---
title: "Test::BDD::Cucumber::StepFile(3)"
name: "test-bdd-cucumber-stepfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-bdd-cucumber-stepfile/"
description: "Test::BDD::Cucumber::StepFile – Functions for creating and loading Step Definitions"
---

<p>Test::BDD::Cucumber::StepFile – Functions for creating and loading Step Definitions</p> <h2>VERSION</h2>
<p>version 0.87</p> <h2>DESCRIPTION</h2>
<p>Provides the Given/When/Then functions, and a method for loading Step Definition files and returning the steps.</p> <h2>SYNOPSIS</h2>
<p>Defining steps:</p><pre><code> #!perl
 use strict; use warnings; use Test::More;
 # or: use strict; use warnings; use Test2::V0;
 use Test::BDD::Cucumber::StepFile;
 Given     'something',          sub { print "YEAH!" }
 When      qr/smooooth (\d+)/,   sub { print "YEEEHAH $1" }
 Then      qr/something (else)/, sub { S-&gt;{'match'} = $1 }
 Step      qr/die now/,          sub { die "now" }
 Transform qr/^(\d+)$/,          sub { int $1 }
 Before                          sub { setup_db() }
 After                           sub { teardown() }</code></pre><p>Loading steps, in a different file:</p><pre><code> use Test::BDD::Cucumber::StepFile;
 my @steps = Test::BDD::Cucumber::StepFile-&gt;load('filename_steps.pl');</code></pre><h2>EXPORTED FUNCTIONS</h2> <h3>Given</h3> <h3>When</h3> <h3>Then</h3> <h3>Step</h3> <h3>Transform</h3> <h3>Before</h3> <h3>After</h3>
<p>Accept a regular expression or string, and a coderef. Some cute tricks ensure that when you call the load() method on a file with these statements in, these are returned to it...</p> <h3>C</h3> <h3>S</h3>
<p>Return the context and the Scenario stash, respectively, <b>but only when called</b> <b>inside a step definition</b>.</p> <h3>load</h3>
<p>Loads a file containing step definitions, and returns a list of the steps defined in it, of the form:</p>

<pre> (
  [ 'Given', qr/abc/, sub { etc } ],
  [ 'Step',  'asdf',  sub { etc } ]
 )
</pre> <h2>AUTHOR</h2>
<p>Peter Sergeant &quot;pete@clueball.com&quot;</p> <h2>LICENSE</h2>
<pre>  Copyright 2019-2023, Erik Huelsmann
  Copyright 2011-2019, Peter Sergeant; Licensed under the same terms as Perl
</pre>
