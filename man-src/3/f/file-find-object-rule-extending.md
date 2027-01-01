---
title: "File::Find::Object::Rule::Extending(3)"
name: "file-find-object-rule-extending"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-find-object-rule-extending/"
description: "File::Find::Object::Rule::Extending – the mini-guide to extending File::Find::Object::Rule"
---

<p>File::Find::Object::Rule::Extending – the mini-guide to extending File::Find::Object::Rule</p> <h2>VERSION</h2>
<p>version 0.0313</p> <h2>SYNOPSIS</h2>
<pre><code>    package File::Find::Object::Rule::Random;
    use strict;
    use warnings;
    # take useful things from File::Find::Object::Rule
    use base 'File::Find::Object::Rule';
    # and force our crack into the main namespace
    sub File::Find::Object::Rule::random () {
        my $self = shift()-&gt;_force_object;
        $self-&gt;exec( sub { rand &gt; 0.5 } );
    }
    1;</code></pre><h2>DESCRIPTION</h2>
<p>File::Find::Object::Rule inherits File::Find::Rule's extensibility. It is now possible to extend it, using the following conventions.</p> <h3>Declare your package</h3>
<pre>    package File::Find::Object::Rule::Random;
    use strict;
    use warnings;
</pre> <h3>Inherit methods from File::Find::Object::Rule</h3>
<pre>    # take useful things from File::Find::Object::Rule
    use base 'File::Find::Object::Rule';
</pre>
<p><i>Force your madness into the main package</i></p>

<pre>    # and force our crack into the main namespace
    sub File::Find::Object::Rule::random () {
        my $self = shift()-&gt;_force_object;
        $self-&gt;exec( sub { rand &gt; 0.5 } );
    }
</pre>
<p>Yes, we're being very cavalier here and defining things into the main File::Find::Object::Rule namespace. This is due to lack of imaginiation on my part - I simply can't find a way for the functional and oo interface to work without doing this or some kind of inheritance, and inheritance stops you using two File::Find::Object::Rule::Foo modules together.</p>
<p>For this reason try and pick distinct names for your extensions. If this becomes a problem then I may institute a semi-official registry of taken names.</p> <h3>Taking no arguments.</h3>
<p>Note the null prototype on random. This is a cheat for the procedural interface to know that your sub takes no arguments, and so allows this to happen:</p>

<pre> find( random =&gt; in =&gt; '.' );
</pre>
<p>If you hadn't declared &quot;random&quot; with a null prototype it would have consumed &quot;in&quot; as a parameter to it, then got all confused as it doesn't know about a '.' rule.</p> <h2>NOTES ABOUT THE CALLBACK</h2>
<p>The callback can access the File::Find::Object::Result using &quot;$self-&gt;finder-&gt;item_obj()&quot;.</p> <h2>AUTHOR</h2>
<p>Richard Clamp &lt;richardc@unixbeard.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002 Richard Clamp. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Find::Object::Rule</p>
<p>File::Find::::Rule::MMagic was the first extension module for File::Find::Rule, so maybe check that out.</p> <h2>SUPPORT</h2> <h3>Websites</h3>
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
