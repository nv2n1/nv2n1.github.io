---
title: "Dist::Zilla::Role::PotFile(3)"
name: "dist-zilla-role-potfile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-role-potfile/"
description: "Dist::Zilla::Plugin::PotFile – Something finds or creates a gettext language translation template file"
---

<p>Dist::Zilla::Plugin::PotFile - Something finds or creates a gettext language translation template file</p> <h2>Synopsis</h2>
<pre><code>  with 'Dist::Zilla::Role::PotFile';
  # ...
  sub execute {
      my $self = shift;
      my $pot_file = $self-&gt;pot_file(%params);
  }</code></pre><h2>Description</h2>
<p>This role provides a utility method for finding or creating a GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;-style language translation template.</p> <h3>Instance Methods</h3>
<p><i>&quot;pot_file&quot;</i><i></i></p>

<pre>  $self-&gt;pot_file(%params);
</pre>
<p>Finds or creates a temporary GNU gettext &lt;http://www.gnu.org/software/gettext/&gt;-style language translation file. It works in this order:</p>
<ul> <li>If the &quot;pot_file&quot; parameter is passed a value and the named file exists, it will be returned.</li> <li>If the file stored in the language directory, as specified for the &quot;LocaleTextDomain&quot; plugin, with the name of the distribution and ending in <i>.pot</i>, it will be returned. This is the default location for a template file created by the &quot;msg-scan&quot; command.</li> <li>The sources will be scanned for localizable strings and a temporary template file created. This file will automatically be deleted at program exit.</li>
</ul>
<p>The supported parameters are:</p>
<dl> 
<dt>&quot;pot_file&quot;</dt> 
<dd>A path to an existing translation template file. If this file does not exist, an exception will be thrown.</dd> 
<dt>&quot;xgettext&quot;</dt> 
<dd>Path to the &quot;xgettext&quot; application. Defaults to just &quot;xgettext&quot; (&quot;xgettext.exe&quot; on Windows), which should work if it's in your path.</dd> 
<dt>&quot;encoding&quot;</dt> 
<dd>Encoding to assume when scanning for localizable strings. Defaults to &quot;UTF-8&quot;.</dd> 
<dt>&quot;copyright_holder&quot;</dt> 
<dd>The name of the translation copyright holder. Defaults to the copyright holder configured for Dist::Zilla.</dd> 
<dt>&quot;bugs_email&quot;</dt> 
<dd>Email address for reporting translation bugs. Defaults to the email address of the first author known to Dist::Zilla, if available and parseable by Email::Address::XS.</dd>
</dl> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>Contributor</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>Copyright and License</h2>
<p>This software is copyright (c) 2012-2017 by David E. Wheeler.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
