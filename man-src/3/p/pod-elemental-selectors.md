---
title: "Pod::Elemental::Selectors(3)"
name: "pod-elemental-selectors"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-elemental-selectors/"
description: "Pod::Elemental::Selectors – predicates for selecting elements"
---

<p>Pod::Elemental::Selectors – predicates for selecting elements</p> <h2>VERSION</h2>
<p>version 0.103006</p> <h2>OVERVIEW</h2>
<p>Pod::Elemental::Selectors provides a number of routines to check for Pod::Elemental paragraphs with given qualities.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>SELECTORS</h2>
<p>Selectors are predicates: they examine paragraphs and return either true or false. All the selectors have (by default) names like: &quot;s_whatever&quot;. They expect zero or more parameters to affect the selection. If these parameters are given, but no paragraph, a callback will be returned that will expect a paragraph. If a paragraph is given, the selector will return immediately.</p>
<p>For example, the &quot;s_command&quot; selector expects a parameter that can be the name of the command desired. Both of the following uses are valid:</p>

<pre>  # create and use a callback:
  my $selector = s_command('head1');
  my @headers  = grep { $selector-&gt;($_) } @paragraphs;
  # just check a paragraph right now:
  if ( s_command('head1', $paragraph) ) { ... }
</pre>
<p>The selectors can be imported individually or as the &quot;-all&quot; group, and can be renamed with Sub::Exporter features. (Selectors cannot <i>yet</i> be curried by Sub::Exporter.)</p> <h3>s_blank</h3>
<pre>  my $callback = s_blank;
  if( s_blank($para) ) { ... }
</pre>
<p>&quot;s_blank&quot; tests whether a paragraph is a Generic::Blank element.</p> <h3>s_flat</h3>
<pre>  my $callback = s_flat;
  if( s_flat($para) ) { ... }
</pre>
<p>&quot;s_flat&quot; tests whether a paragraph does Pod::Elemental::Flat -- in other words, is content-only.</p> <h3>s_node</h3>
<pre>  my $callback = s_node;
  if( s_node($para) ) { ... }
</pre>
<p>&quot;s_node&quot; tests whether a paragraph does Pod::Elemental::Node -- in other words, whether it may have children.</p> <h3>s_command</h3>
<pre>  my $callback = s_command;
  my $callback = s_command( $command_name);
  my $callback = s_command(\@command_names);
  if( s_command(undef, \$para) ) { ... }
  if( s_command( $command_name,  \$para) ) { ... }
  if( s_command(\@command_names, \$para) ) { ... }
</pre>
<p>&quot;s_command&quot; tests whether a paragraph does Pod::Elemental::Command. If a command name (or a reference to an array of command names) is given, the tested paragraph's command must match one of the given command names.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
