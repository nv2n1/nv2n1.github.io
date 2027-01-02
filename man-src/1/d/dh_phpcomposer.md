---
title: "dh_phpcomposer(1)"
name: "dh_phpcomposer"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_phpcomposer/"
description: "dh_phpcomposer – calculates PHP Composer substvars"
---

<p>dh_phpcomposer – calculates PHP Composer substvars</p> <h2>SYNOPSIS</h2>
<pre><code>dh_phpcomposer [debhelper options] [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_phpcomposer</b> is a debhelper program that is responsible for generating the <b>${phpcomposer:*}</b> substitutions and adding them to substvars files.</p>
<p>The program will look for <i>composer.json</i> file in the package root, and will use this information to generate:</p>
<ul> <li><b>${phpcomposer:name}</b> and <b>${phpcomposer:description}</b></li> <li><b>${phpcomposer:Debian-require}</b>, <b>${phpcomposer:Debian-require-dev}</b>, <b>${phpcomposer:Debian-conflict}</b>, <b>${phpcomposer:Debian-replace}</b>, <b>${phpcomposer:Debian-provide}</b>, <b>${phpcomposer:Debian-suggest}</b> and <b>${phpcomposer:Debian-recommend}</b></li>
</ul>
<p>Those variables will be substituted into the package's <i>control</i> file wherever the token <b>${phpcomposer:*}</b> are placed.</p>
<p>This feature requires pkg-php-tools (&gt;= 1.7~).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--sourcedirectory=</b><i>directory</i></dt> 
<dd>Assume that the original package source tree is at the specified directory rather than the top level directory of the Debian source package tree. <p>This feature requires pkg-php-tools (&gt;= 1.14~).</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>debian/pkg-php-tools-overrides</i></dt> 
<dd>Package that don't want to follow automatic Composer package name to Debian package name conversion can override the conversion by creating this file. <p>More information is available in <b>dh_phppear</b>(1).</p> </dd>
</dl> <h2>CONFORMING TO</h2>
<p>Debian policy, version 3.9.6.</p>
<p>PHP PEAR policy, version yet-to-be-written.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b>pkg-php-tools</b>(7), <i>/usr/share/doc/pkg-php-tools/README.Composer</i></p> <h2>AUTHOR</h2>
<p>Mathieu Parent &lt;sathieu@debian.org&gt;</p>
