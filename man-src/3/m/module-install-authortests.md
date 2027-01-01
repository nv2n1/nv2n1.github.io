---
title: "Module::Install::AuthorTests(3)"
name: "module-install-authortests"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-authortests/"
description: "Module::Install::AuthorTests – designate tests only run by module authors"
---

<p>Module::Install::AuthorTests – designate tests only run by module authors</p> <h2>VERSION</h2>
<p>0.002</p> <h2>COMMANDS</h2>
<p>This plugin adds the following Module::Install commands:</p> <h3>author_tests</h3>
<pre>  author_tests('xt');
</pre>
<p>This declares that the test files found in the directory <i>./xt</i> should be run only if the module is being built by an author. For an explanation, see below.</p>
<p>You may declare multiple test directories by passing a list of tests. Since tests are not recursive by default, it should be safe to use a subdirectory of <i>./t</i> for author tests, like:</p>

<pre>  author_tests('t/author');
</pre> <h3>recursive_author_tests</h3>
<pre>  recursive_author_tests('xt');
</pre>
<p>This acts like &quot;author_tests&quot;, but will look for tests in directories below <i>./xt</i> as well as in the directory itself.</p> <h2>HOW IT WORKS</h2>
<p>&quot;Is this being run by an author?&quot; is determined internally by Module::Install, but at the time of the writing of this version it's determined by the existence of a directory called <i>.author</i> in <i>./inc</i>. (On VMS, it's <i>_author</i>.) This directory is created when Module::Install's <i>Makefile.PL</i> is run in a directory where no <i>./inc</i> directory exists.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008, Ricardo SIGNES. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
