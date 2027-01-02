---
title: "CLI::Simple::Modulino(3)"
name: "cli-simple-modulino"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cli-simple-modulino/"
description: "CLI::Simple::Modulino – Create CLI wrapper around a modulino"
---

<p>CLI::Simple::Modulino – Create CLI wrapper around a modulino</p> <h2>SYNOPSIS</h2>
<pre><code> # create $RealBin/my-app
 create-modulino -m My::App
 # create /usr/local/bin/my-app
 create-modulino -i /usr/local/bin -m My::App
 # create /usr/local/bin app
 create-modulino -a app -i /usr/local/bin -m My::App</code></pre><h3>Options</h3><pre><code> -h, --help            help
 -a, --alias           name of the modulino (default: lower cased snake cased module name)
 -m, --module          module name - Perl module implementing the modulino
 -i, --installbindir   executable directory</code></pre><p>Example:</p><pre><code> create-modulino -i /usr/local/bin -a find-requires -m Module::ScanDeps::FindRequires</code></pre><h2>DESCRIPTION</h2>
<p>Creates a so called wrapper for a so-called &quot;modulino&quot;. Modulinos are Perl modules that use the pattern:</p>

<pre> caller or exit __PACKAGE__-&gt;main
</pre>
<p>...to flexibly use a Perl module as a script.</p>
<p>See CLI::Simple for more information about modulinos.</p> <h2>AUTHOR</h2>
<p>Rob Lauer - &lt;rlauer@treasurersbriefcase.com&gt;</p> <h2>SEE ALSO</h2>
<p>CLI::Simple</p>
