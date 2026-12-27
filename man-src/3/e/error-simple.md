---
title: "Error::Simple(3)"
name: "error-simple"
section: "3"
letter: "e"
url: "/docs/linux/man/3-error-simple/"
description: "Error::Simple – the simple error sub-class of Error"
---

<p>Error::Simple – the simple error sub-class of Error</p> <h2>VERSION</h2>
<p>version 0.17030</p> <h2>SYNOPSIS</h2>
<pre><code>    use base 'Error::Simple';</code></pre><h2>DESCRIPTION</h2>
<p>The only purpose of this module is to allow one to say:</p>

<pre>    use base 'Error::Simple';
</pre>
<p>and the only thing it does is &quot;use&quot; Error.pm. Refer to the documentation of Error for more information about Error::Simple.</p> <h2>METHODS</h2> <h3>Error::Simple-&gt;new($text [, $value])</h3>
<p>Constructs an Error::Simple with the text $text and the optional value $value.</p> <h3>$err-&gt;<b>stringify()</b></h3>
<p>Error::Simple overloads this method.</p> <h2>KNOWN BUGS</h2>
<p>None.</p> <h2>AUTHORS</h2>
<p>Shlomi Fish ( &lt;http://www.shlomifish.org/&gt; )</p> <h2>SEE ALSO</h2>
<p>Error</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Error&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Error&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Error&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/E/Error&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Error&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Error&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-error at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Error&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/perl-error.pm&gt;</p>

<pre>  git clone git://github.com/shlomif/perl-error.pm.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish ( http://www.shlomifish.org/ )</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/perl-error.pm/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Shlomi Fish ( http://www.shlomifish.org/ ).</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
