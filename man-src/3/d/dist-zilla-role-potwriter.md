---
title: "Dist::Zilla::Role::PotWriter(3)"
name: "dist-zilla-role-potwriter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-potwriter/"
description: "Dist::Zilla::Plugin::PotWriter – Something that writes gettext language translation template file"
---

<p>Dist::Zilla::Plugin::PotWriter - Something that writes gettext language translation template file</p> <h2>Synopsis</h2>
<pre><code>  with 'Dist::Zilla::Role::PotWriter';
  # ...
  sub execute {
      my $self = shift;
      $self-&gt;write_pot(%params);
  }</code></pre><h2>Description</h2>
<p>This role provides a utility method for generating a GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;-style language translation template.</p> <h3>Instance Methods</h3>
<p><i>&quot;write_pot&quot;</i><i></i></p>

<pre>  $self-&gt;write_pot(%params);
</pre>
<p>Creates or updates a GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;-style language translation file. The supported parameters are:</p>
<dl> 
<dt>&quot;to&quot;</dt> 
<dd>Path::Tiny object representing the file to write to. Required.</dd> 
<dt>&quot;scan_files&quot;</dt> 
<dd>Array reference listing the files to scan. Defaults to all <i>*.pm</i> files gathered by Dist::Zilla.</dd> 
<dt>&quot;xgettext&quot;</dt> 
<dd>Path to the &quot;xgettext&quot; application. Defaults to just &quot;xgettext&quot; (&quot;xgettext.exe&quot; on Windows), which should work if it's in your path.</dd> 
<dt>&quot;encoding&quot;</dt> 
<dd>Encoding to assume when scanning for localizable strings. Defaults to &quot;UTF-8&quot;.</dd> 
<dt>&quot;package&quot;</dt> 
<dd>The name of the localization package. Defaults to the distribution name as configured for Dist::Zilla.</dd> 
<dt>&quot;version&quot;</dt> 
<dd>The version of the package. Defaults to the version as configured for Dist::Zilla.</dd> 
<dt>&quot;copyright_holder&quot;</dt> 
<dd>The name of the translation copyright holder. Defaults to the copyright holder configured for Dist::Zilla.</dd> 
<dt>&quot;bugs_email&quot;</dt> 
<dd>Email address for reporting translation bugs. Defaults to the email address of the first author known to Dist::Zilla, if available and parseable by Email::Address::XS.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Contributor</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>Copyright and License</h2>
<p>This software is copyright (c) 2012-2017 by David E. Wheeler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
