---
title: "File::Find::Object::Rule::Procedural(3)"
name: "file-find-object-rule-procedural"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-object-rule-procedural/"
description: "File::Find::Object::Rule::Procedural – File::Find::Object::Rule's procedural interface"
---

<p>File::Find::Object::Rule::Procedural – File::Find::Object::Rule's procedural interface</p> <h2>VERSION</h2>
<p>version 0.0313</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Find::Object::Rule;
  # find all .pm files, procedurally
  my @files = find(file =&gt; name =&gt; '*.pm', in =&gt; \@INC);</code></pre><h2>DESCRIPTION</h2>
<p>In addition to the regular object-oriented interface, File::Find::Object::Rule provides two subroutines for you to use.</p>
<dl> 
<dt>&quot;find( @clauses )&quot;</dt> 
 
<dt>&quot;rule( @clauses )&quot;</dt> 
<dd>&quot;find&quot; and &quot;rule&quot; can be used to invoke any methods available to the OO version. &quot;rule&quot; is a synonym for &quot;find&quot;</dd>
</dl>
<p>Passing more than one value to a clause is done with an anonymous array:</p>

<pre> my $finder = find( name =&gt; [ '*.mp3', '*.ogg' ] );
</pre>
<p>&quot;find&quot; and &quot;rule&quot; both return a File::Find::Object::Rule instance, unless one of the arguments is &quot;in&quot;, in which case it returns a list of things that match the rule.</p>

<pre> my @files = find( name =&gt; [ '*.mp3', '*.ogg' ], in =&gt; $ENV{HOME} );
</pre>
<p>Please note that &quot;in&quot; will be the last clause evaluated, and so this code will search for mp3s regardless of size.</p>

<pre> my @files = find( name =&gt; '*.mp3', in =&gt; $ENV{HOME}, size =&gt; '&lt;2k' );
                                                    ^
                                                    |
               Clause processing stopped here ------/
</pre>
<p>It is also possible to invert a single rule by prefixing it with &quot;!&quot; like so:</p>

<pre> # large files that aren't videos
 my @files = find( file    =&gt;
                   '!name' =&gt; [ '*.avi', '*.mov' ],
                   size    =&gt; '&gt;20M',
                   in      =&gt; $ENV{HOME} );
</pre> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Find::Object::Rule</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/File-Find-Object-Rule&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=File-Find-Object-Rule&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/File-Find-Object-Rule&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/F/File-Find-Object-Rule&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=File-Find-Object-Rule&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=File::Find::Object::Rule&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-file-find-object-rule at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=File-Find-Object-Rule&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/http://bitbucket.org/shlomif/perl-file-find-object-rule&gt;</p>

<pre>  git clone git://github.com/shlomif/http://bitbucket.org/shlomif/perl-file-find-object-rule.git
</pre> <h2>AUTHORS</h2>
<ul> <li>Richard Clamp &lt;richardc@unixbeard.net&gt;</li> <li>Andy Lester andy@petdance.com.</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/http://bitbucket.org/shlomif/perl-file-find-object-rule/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Richard Clamp.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
