---
title: "Code::TidyAll::Plugin::PHPCodeSniffer(3)"
name: "code-tidyall-plugin-phpcodesniffer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin-phpcodesniffer/"
description: "Code::TidyAll::Plugin::PHPCodeSniffer – Use phpcs with tidyall"
---

<p>Code::TidyAll::Plugin::PHPCodeSniffer – Use phpcs with tidyall</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>   In configuration:
   [PHPCodeSniffer]
   select = htdocs/**/*.{php,js,css}
   cmd = /usr/local/pear/bin/phpcs
   argv = --severity 4</code></pre><h2>DESCRIPTION</h2>
<p>Runs phpcs &lt;http://pear.php.net/package/PHP_CodeSniffer&gt; which analyzes PHP, JavaScript and CSS files and detects violations of a defined set of coding standards.</p> <h2>INSTALLATION</h2>
<p>Install PEAR &lt;http://pear.php.net/&gt;, then install &quot;phpcs&quot; from PEAR:</p>

<pre>    pear install PHP_CodeSniffer
</pre> <h2>CONFIGURATION</h2>
<p>This plugin accepts the following configuration options:</p> <h3>argv</h3>
<p>Arguments to pass to &quot;phpcs&quot;.</p> <h3>cmd</h3>
<p>The path for the &quot;phpcs&quot; command. By default this is just &quot;phpcs&quot;, meaning that the user's &quot;PATH&quot; will be searched for the command.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
