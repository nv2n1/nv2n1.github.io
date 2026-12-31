---

title: "clipedit(1)"
name: "clipedit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clipedit/"
description: "clipedit – Edit clipboard contents in one swoop."
---

<p>clipedit – Edit clipboard contents in one swoop.</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>MOTIVATION</h2>
<p>Eliminating the &quot;Open editor, edit stuff, copy back to the clipboard&quot; shuffle.</p> <h2>NOTE</h2>
<p>If for some reason the clipboard contents changes during the edit session, you will be prompted to choose between 1) the original Clipboard contents, 2) the new Clipboard contents, and 3) the result of your edits (which is the default if you just hit &quot;Enter&quot;).</p> <h2>CONFIGURATION</h2>
<p>If you don't want the script to use &quot;vim&quot; to edit, set either the environment variable $VISUAL or $EDITOR.</p> <h2>AUTHOR</h2>
<p>Ryan King &lt;rking@panoptic.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010. Ryan King. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p> <h2>SUPPORT</h2> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;https://metacpan.org/release/Clipboard&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Clipboard&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Clipboard&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smoke testers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/C/Clipboard&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Clipboard&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Clipboard&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-clipboard at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Clipboard&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/shlomif/Clipboard&gt;</p>

<pre>  git clone git://github.com/shlomif/Clipboard.git
</pre> <h2>AUTHOR</h2>
<p>Shlomi Fish &lt;shlomif@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/shlomif/Clipboard/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Ryan King &lt;rking@panoptic.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
