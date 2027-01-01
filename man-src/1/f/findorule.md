---

title: "findorule(1)"
name: "findorule"
section: "1"
letter: "f"
url: "/docs/linux/man/1-findorule/"
description: "findorule – command line wrapper to File::Find::Object::Rule"
---

<p>findorule – command line wrapper to File::Find::Object::Rule</p> <h2>VERSION</h2>
<p>version 0.0313</p> <h2>DESCRIPTION</h2>
<p>&quot;findorule&quot; mostly borrows the interface from GNU <b><a href="/docs/linux/man/1-find/">find</a></b>(1) to provide a command-line interface onto the File::Find::Object::Rule hierarchy of modules.</p>
<p>The syntax for expressions is the rule name, preceded by a dash, followed by an optional argument. If the argument is an opening parenthesis it is taken as a list of arguments, terminated by a closing parenthesis.</p>
<p>Some examples:</p>

<pre> find -file -name ( foo bar )
</pre>
<p>files named &quot;foo&quot; or &quot;bar&quot;, below the current directory.</p>

<pre> find -file -name foo -bar
</pre>
<p>files named &quot;foo&quot;, that have pubs (for this is what our fictitious &quot;bar&quot; clause specifies), below the current directory.</p>

<pre> find -file -name ( -bar )
</pre>
<p>files named &quot;-bar&quot;, below the current directory. In this case if we'd have omitted the parenthesis it would have parsed as a call to name with no arguments, followed by a call to -bar.</p> <h3>Supported switches</h3>
<p>I'm very slack. Please consult the File::Find::Object::Rule manpage for now, and prepend - to the commands that you want.</p> <h3>Extra bonus switches</h3>
<p>findorule automatically loads all of your installed File::Find::Object::Rule::* extension modules, so check the documentation to see what those would be.</p> <h2>USAGE</h2>
<pre>  findorule [path...] [expression]
</pre> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt; from a suggestion by Tatsuhiko Miyagawa</p>
<p>Adapted to File::Find::Object::Rule by Shlomi Fish (all copyrights disclaimed).</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Richard Clamp. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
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
