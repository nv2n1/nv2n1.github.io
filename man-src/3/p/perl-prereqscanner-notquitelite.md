---
title: "Perl::PrereqScanner::NotQuiteLite(3)"
name: "perl-prereqscanner-notquitelite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-prereqscanner-notquitelite/"
description: "Perl::PrereqScanner::NotQuiteLite – a tool to scan your Perl code for its prerequisites"
---

<p>Perl::PrereqScanner::NotQuiteLite – a tool to scan your Perl code for its prerequisites</p> <h2>SYNOPSIS</h2>
<pre><code>  use Perl::PrereqScanner::NotQuiteLite;
  my $scanner = Perl::PrereqScanner::NotQuiteLite-&gt;new(
    parsers =&gt; [qw/:installed -UniversalVersion/],
    suggests =&gt; 1,
    perl_minimum_version =&gt; 1,
  );
  my $context = $scanner-&gt;scan_file('path/to/file');
  my $requirements = $context-&gt;requires;
  my $recommends = $context-&gt;recommends;
  my $suggestions  = $context-&gt;suggests; # requirements in evals
  my $noes = $context-&gt;noes;</code></pre><h2>DESCRIPTION</h2>
<p>Perl::PrereqScanner::NotQuiteLite is yet another prerequisites scanner. It passes almost all the scanning tests for Perl::PrereqScanner and Module::ExtractUse (ie. except for a few dubious ones), and runs slightly faster than PPI-based Perl::PrereqScanner. However, it doesn't run as fast as Perl::PrereqScanner::Lite (which uses an XS lexer).</p>
<p>Perl::PrereqScanner::NotQuiteLite also recognizes &quot;eval&quot;. Prerequisites in &quot;eval&quot; are not considered as requirements, but you can collect them as suggestions.</p>
<p>Conditional requirements or requirements loaded in a block are treated as recommends. Noed modules are stored separately (since 0.94). You may or may not need to merge them into requires.</p>
<p>Perl::PrereqScanner::NotQuiteLite can also recognize some of the new language features such as &quot;say&quot;, subroutine signatures, and postfix dereferences, to improve the minimum perl requirement (since 0.9905).</p> <h2>METHODS</h2> <h3>new</h3>
<p>creates a scanner object. Options are:</p>
<dl> 
<dt>parsers</dt> 
<dd>By default, Perl::PrereqScanner::NotQuiteLite only recognizes modules loaded directly by &quot;use&quot;, &quot;require&quot;, &quot;no&quot; statements, plus modules loaded by a few common modules such as &quot;base&quot;, &quot;parent&quot;, &quot;if&quot; (that are in the Perl core), and by two keywords exported by Moose family (&quot;extends&quot; and &quot;with&quot;). <p>If you need more, you can pass extra parser names to the scanner, or &quot;:bundled&quot;, which loads and registers all the parsers bundled with this distribution. If you have your own parsers, you can specify &quot;:installed&quot; to load and register all the installed parsers.</p> <p>You can also pass a project-specific parser (that lies outside the &quot;Perl::PrereqScanner::NotQuiteLite::Parser&quot; namespace) by prepending &quot;+&quot; to the name.</p>  <pre>  use Perl::PrereqScanner::NotQuiteLite;
  my $scanner = Perl::PrereqScanner::NotQuiteLite-&gt;new(
    parsers =&gt; [qw/+PrereqParser::For::MyProject/],
  );
    </pre> <p>If you don't want to load a specific parser for some reason, prepend &quot;-&quot; to the parser name.</p> </dd> 
<dt>suggests</dt> 
<dd>Perl::PrereqScanner::NotQuiteLite ignores &quot;use&quot;-like statements in &quot;eval&quot; by default. If you set this option to true, Perl::PrereqScanner::NotQuiteLite also parses statements in &quot;eval&quot;, and records requirements as suggestions.</dd> 
<dt>recommends</dt> 
<dd>Perl::PrereqScanner::NotQuiteLite usually ignores &quot;require&quot;-like statements in a block by default. If you set this option to true, Perl::PrereqScanner::NotQuiteLite also records requirements in a block as recommendations.</dd> 
<dt>perl_minimum_version</dt> 
<dd>If you set this option to true, Perl::PrereqScanner::NotQuiteLite adds a specific version of perl as a requirement when it finds some of the new perl language features.</dd>
</dl> <h3>scan_file</h3>
<p>takes a path to a file and returns a ::Context object.</p> <h3>scan_string</h3>
<p>takes a string, scans and returns a ::Context object.</p> <h2>SEE ALSO</h2>
<p>Perl::PrereqScanner, Perl::PrereqScanner::Lite, Module::ExtractUse</p>
<p>Perl::PrereqScanner::NotQuiteLite::App to scan a whole distribution.</p>
<p>scan-perl-prereqs-nqlite is a command line interface of the above.</p> <h2>AUTHOR</h2>
<p>Kenichi Ishigaki, &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Kenichi Ishigaki.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
