---
title: "Perl::Critic::Policy::InputOutput::ProhibitReadlineInForLoop(3)"
name: "perl-critic-policy-inputoutput-prohibitreadlineinforloop"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-inputoutput-prohibitreadlineinforloop/"
description: "Perl::Critic::Policy::InputOutput::ProhibitReadlineInForLoop – Write \"while( $line = <> ){...}\" instead of \"for(<>){...}\"."
---

<p>Perl::Critic::Policy::InputOutput::ProhibitReadlineInForLoop – Write &quot;while( $line = &lt;&gt; ){...}&quot; instead of &quot;for(&lt;&gt;){...}&quot;.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Using the readline operator in a &quot;for&quot; or &quot;foreach&quot; loop is very slow. The iteration list of the loop creates a list context, which causes the readline operator to read the entire input stream before iteration even starts. Instead, just use a &quot;while&quot; loop, which only reads one line at a time.</p>

<pre>  for my $line ( &lt;$file_handle&gt; ){ do_something($line) }      #not ok
  while ( my $line = &lt;$file_handle&gt; ){ do_something($line) }  #ok
</pre> <h2>CONFIGURATION</h2>
<p>This Policy is not configurable except for the standard options.</p> <h2>AUTHOR</h2>
<p>Jeffrey Ryan Thalhammer &lt;jeff@imaginative-software.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005-2011 Imaginative Software Systems. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
