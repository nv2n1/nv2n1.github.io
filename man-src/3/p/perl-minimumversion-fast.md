---
title: "Perl::MinimumVersion::Fast(3)"
name: "perl-minimumversion-fast"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-minimumversion-fast/"
description: "Perl::MinimumVersion::Fast – Find a minimum required version of perl for Perl code"
---

<p>Perl::MinimumVersion::Fast – Find a minimum required version of perl for Perl code</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl::MinimumVersion::Fast;
    my $p = Perl::MinimumVersion::Fast-&gt;new($filename);
    print $p-&gt;minimum_version, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Perl::MinimumVersion::Fast&quot; takes Perl source code and calculates the minimum version of perl required to be able to run it. Because it is based on goccy's Compiler::Lexer, it can do this without having to actually load the code.</p>
<p>Perl::MinimumVersion::Fast is an alternative fast &amp; lightweight implementation of Perl::MinimumVersion.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;my $p = Perl::MinimumVersion::Fast-&gt;new($filename);&quot;</dt> 
 
<dt>&quot;my $p = Perl::MinimumVersion::Fast-&gt;new(\$src);&quot;</dt> 
<dd>Create new instance. You can create object from $filename and &quot;\$src&quot; in string.</dd> 
<dt>&quot;$p-&gt;minimum_version();&quot;</dt> 
<dd>Get a minimum perl version the code required.</dd> 
<dt>&quot;$p-&gt;minimum_explicit_version()&quot;</dt> 
<dd>The &quot;minimum_explicit_version&quot; method checks through Perl code for the use of explicit version dependencies such as.  <pre>  use 5.006;
  require 5.005_03;
    </pre> <p>Although there is almost always only one of these in a file, if more than one are found, the highest version dependency will be returned.</p> <p>Returns a version object, &quot;undef&quot; if no dependencies could be found.</p> </dd> 
<dt>&quot;$p-&gt;minimum_syntax_version()&quot;</dt> 
<dd>The &quot;minimum_syntax_version&quot; method will explicitly test only the Document's syntax to determine it's minimum version, to the extent that this is possible. <p>Returns a version object, &quot;undef&quot; if no dependencies could be found.</p> </dd> 
<dt>version_markers</dt> 
<dd>This method returns a list of pairs in the form:  <pre>    ($version, \@markers)
    </pre> <p>Each pair represents all the markers that could be found indicating that the version was the minimum needed version. @markers is an array of strings. Currently, these strings are not as clear as they might be, but this may be changed in the future. In other words: don't rely on them as specific identifiers.</p> </dd>
</dl> <h2>BENCHMARK</h2>
<p>Perl::MinimumVersion::Fast is faster than Perl::MinimumVersion. Because Perl::MinimumVersion::Fast uses Compiler::Lexer, that is a Perl5 lexer implemented in C++. And Perl::MinimumVersion::Fast omits some features implemented in Perl::MinimumVersion.</p>
<p>But, but, Perl::MinimumVersion::Fast is really fast.</p>

<pre>                                Rate Perl::MinimumVersion Perl::MinimumVersion::Fast
    Perl::MinimumVersion       5.26/s                   --                       -97%
    Perl::MinimumVersion::Fast  182/s                3365%                         --
</pre> <h2>LICENSE</h2>
<p>Copyright (C) tokuhirom.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>THANKS TO</h2>
<p>Most of documents are taken from Perl::MinimumVersion.</p> <h2>AUTHOR</h2>
<p>tokuhirom &lt;tokuhirom@gmail.com&gt;</p> <h2>SEE ALSO</h2>
<p>This module using Compiler::Lexer as a lexer for Perl5 code.</p>
<p>This module is inspired from Perl::MinimumVersion.</p>
