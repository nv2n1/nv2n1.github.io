---
title: "CPAN::Meta::Validator(3)"
name: "cpan-meta-validator"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpan-meta-validator/"
description: "CPAN::Meta::Validator – validate CPAN distribution metadata structures"
---

<p>CPAN::Meta::Validator – validate CPAN distribution metadata structures</p> <h2>VERSION</h2>
<p>version 2.150010</p> <h2>SYNOPSIS</h2>
<pre><code>  my $struct = decode_json_file('META.json');
  my $cmv = CPAN::Meta::Validator-&gt;new( $struct );
  unless ( $cmv-&gt;is_valid ) {
    my $msg = "Invalid META structure.  Errors found:\n";
    $msg .= join( "\n", $cmv-&gt;errors );
    die $msg;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module validates a CPAN Meta structure against the version of the the specification claimed in the &quot;meta-spec&quot; field of the structure.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $cmv = CPAN::Meta::Validator-&gt;new( $struct )
</pre>
<p>The constructor must be passed a metadata structure.</p> <h3>is_valid</h3>
<pre>  if ( $cmv-&gt;is_valid ) {
    ...
  }
</pre>
<p>Returns a boolean value indicating whether the metadata provided is valid.</p> <h3>errors</h3>
<pre>  warn( join &quot;\n&quot;, $cmv-&gt;errors );
</pre>
<p>Returns a list of errors seen during validation.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature using the CPAN Request Tracker. Bugs can be submitted through the web interface at &lt;http://rt.cpan.org/Dist/Display.html?Queue=CPAN-Meta&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by David Golden, Ricardo Signes, Adam Kennedy and Contributors.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
