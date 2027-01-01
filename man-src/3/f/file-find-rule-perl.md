---
title: "File::Find::Rule::Perl(3)"
name: "file-find-rule-perl"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-rule-perl/"
description: "File::Find::Rule::Perl – Common rules for searching for Perl things"
---

<p>File::Find::Rule::Perl – Common rules for searching for Perl things</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Find::Rule       ();
  use File::Find::Rule::Perl ();
  
  # Find all Perl files smaller than 10k
  my @files = File::Find::Rule-&gt;perl_file
                              -&gt;size('&lt;10Ki')
                              -&gt;in('dir');
  
  # Locate all the modules that PAUSE will index
  my @mod = File::Find::Rule-&gt;no_index
                            -&gt;perl_module
                            -&gt;in('My-Distribution');</code></pre><h2>DESCRIPTION</h2>
<p>I write a lot of things that muck with Perl files. And it always annoyed me that finding &quot;perl files&quot; requires a moderately complex File::Find::Rule pattern.</p>
<p><b>File::Find::Rule::Perl</b> provides methods for finding various types Perl-related files, or replicating search queries run on a distribution in various parts of the CPAN ecosystem.</p> <h2>METHODS</h2> <h3>perl_module</h3>
<p>The &quot;perl_module&quot; rule locates perl modules. That is, files that are named &quot;*.pm&quot;.</p>
<p>This rule is equivalent to &quot;-&gt;&quot;file-&gt;name( '*.pm' )&gt; and is included primarily for completeness.</p> <h3>perl_test</h3>
<p>The &quot;perl_test&quot; rule locates perl test scripts. That is, files that are named &quot;*.t&quot;.</p>
<p>This rule is equivalent to &quot;-&gt;&quot;file-&gt;name( '*.t' )&gt; and is included primarily for completeness.</p> <h3>perl_installer</h3>
<p>The &quot;perl_installer&quot; rule locates perl distribution installers. That is, it locates &quot;Makefile.PL&quot; and &quot;Build.PL&quot; files.</p> <h3>perl_script</h3>
<p>The &quot;perl_script&quot; rule locates perl scripts.</p>
<p>This is any file that ends in <i>.pl</i>, or any files without extensions that have a perl &quot;hash-bang&quot; line.</p> <h3>perl_file</h3>
<p>The &quot;perl_file&quot; rule locates all files containing Perl code.</p>
<p>This includes all the files matching the above &quot;perl_module&quot;, &quot;perl_test&quot;, &quot;perl_installer&quot; and &quot;perl_script&quot; rules.</p> <h3>no_index</h3>
<pre>  # Provide the rules directly
  $rule-&gt;no_index(
      directory =&gt; [ 'inc', 't', 'examples' ],
      file      =&gt; [ 'Foo.pm', 'lib/Foo.pm' ],
  );
  
  # Provide a META.yml to use
  $rule-&gt;no_index( 'META.yml' );
  
  # Provide a dist root directory to look for a META.yml in
  $rule-&gt;no_index( 'My-Distribution' );
  
  # Automatically pick up a META.yml from the target directory
  $rule-&gt;no_index-&gt;in( 'My-Distribution' );
</pre>
<p>The &quot;no_index&quot; method applies a set of rules as per the no_index section in a &quot;META.yml&quot; file.</p> <h2>SUPPORT</h2>
<p>Bugs should always be submitted via the CPAN bug tracker</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=File-Find-Rule-Perl&gt;</p>
<p>For other issues, contact the maintainer</p> <h2>AUTHOR</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;http://ali.as/&gt;, File::Find::Rule, File::Find::Rule::PPI</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 - 2012 Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
