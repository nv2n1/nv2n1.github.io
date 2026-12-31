---

title: "clipbrowse(1)"
name: "clipbrowse"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clipbrowse/"
description: "clipbrowse – Load a URL from the clipboard into your browser."
---

<p>clipbrowse – Load a URL from the clipboard into your browser.</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>USAGE</h2>
<p># ...copy something # (You might want to do a `clipjoin` if the URL text is messy) $ clipbrowse</p>
<p>Remember that many browsers will usefully load things that don't look like URL's. For example Firefox does a Google &quot;I'm feeling lucky&quot; with non-URLs. This means you can have any text in your clipboard and `clipbrowse`.</p> <h2>MOTIVATION</h2>
<p>It saves a couple of seconds every time you run it. Chrome and Firefox, for examples, automatically create a new tab and loads the page when you invoke it from the command line. Already we've saved a Ctrl+T and a Shift+Insert. When you consider the parallelizing (that your browser will be actively loading the page while you're Alt+Tabbing to it), you've squeaked out a little more.</p>
<p>Maybe I'm just a freak, but I like shaving out wasted time like that.</p> <h2>CONFIGURATION</h2>
<p>The environment variable $BROWSER will override the default launching command. If you have a %s in the line, it will be replaced with the url. if not, the url will be appended at the end.</p>
<p>The default is `chromium-browser &quot;%s&quot;` (Debian's Google Chrome) If you still use Firefox, consider: `firefox -remote &quot;openURL(%s,new-tab)&quot;'`.</p> <h2>AUTHOR</h2>
<p>Ryan King &lt;rking@panoptic.com&gt; =head1 COPYRIGHT</p>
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
