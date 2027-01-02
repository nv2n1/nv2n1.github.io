---
title: "Dist::Zilla::Tutorial(3)"
name: "dist-zilla-tutorial"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-tutorial/"
description: "Dist::Zilla::Tutorial – how to use this \"Dist::Zilla\" thing"
---

<p>Dist::Zilla::Tutorial – how to use this &quot;Dist::Zilla&quot; thing</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<p>BEFORE YOU GET STARTED: Maybe you should be looking at the web-based tutorial instead. It's more complete. &lt;https://dzil.org/tutorial/start.html&gt;</p><p>Dist::Zilla builds distributions to be uploaded to the CPAN. That means that the first thing you'll need is some code.</p><p>Once you've got that, you'll need to configure Dist::Zilla. Here's a simple dist.ini:</p><pre><code>  name    = Carbon-Dating
  version = 0.003
  author  = Alan Smithee &lt;asmithee@example.org&gt;
  license = Perl_5
  copyright_holder = Alan Smithee
  [@Basic]
  ; options to @Basic could go here
  [Prereqs]
  App::Cmd          = 0.013
  Number::Nary      = 0
  Sub::Exporter     = 0.981</code></pre><p>It's a plain old INI file &lt;https://en.wikipedia.org/wiki/INI_file&gt;, following the grammar in Config::INI &lt;https://metacpan.org/pod/Config::INI#GRAMMAR&gt;.</p><p>The topmost section configures Dist::Zilla itself. Here are some of the entries it expects:</p><pre><code>  name     - (required) the name of the dist being built
  version  - (required) the version of the dist
  abstract - (required) a short description of the dist
  author   - (optional) the dist author (you may have multiple entries for this)
  license  - (required) the dist license; must be a Software::License::* name
  copyright_holder - (required) the entity holding copyright on the dist</code></pre><p>Some of the required values above may actually be provided by means other than the top-level section of the config. For example, VersionProvider plugins can set the version, and a line like this in the "main module" of the dist will set the abstract:</p><pre><code>  # ABSTRACT: a totally cool way to do totally great stuff</code></pre><p>The main modules is the module that shares the same name as the dist, in general.</p><p>Named sections load plugins, with the following rules:</p><p>If a section name begins with an equals sign ("="), the rest of the section name is left intact and not expanded. If the section name begins with an at sign ("@"), it is prepended with "Dist::Zilla::PluginBundle::". Otherwise, it is prepended with "Dist::Zilla::Plugin::".</p><p>The values inside a section are given as configuration to the plugin. Consult each plugin's documentation for more information.</p><p>The "Basic" bundle, seen above, builds a fairly normal distribution. It rewrites tests from ./xt, adds some information to POD, and builds a Makefile.PL. For more information, you can look at the docs for @Basic and see the plugins it includes.</p><h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>BUILDING YOUR DIST</h2>
<p>Maybe we're getting ahead of ourselves, here. Configuring a bunch of plugins won't do you a lot of good unless you know how to use them to build your dist.</p>
<p>Dist::Zilla ships with a command called <i>dzil</i> that will get installed by default. While it can be extended to offer more commands, there are two really useful ones:</p>

<pre>  $ dzil build
</pre>
<p>The &quot;build&quot; command will build the distribution. Say you're using the configuration in the SYNOPSIS above. You'll end up with a file called <i>Carbon-Dating-0.004.tar.gz</i>. As long as you've done everything right, it will be suitable for uploading to the CPAN.</p>
<p>Of course, you should really test it out first. You can test the dist you'd be building by running another <i>dzil</i> command:</p>

<pre>  $ dzil test
</pre>
<p>This will build a new copy of your distribution and run its tests, so you'll know whether the dist that &quot;build&quot; would build is worth releasing!</p> <h2>HOW BUILDS GET BUILT</h2>
<p>This is really more of a sketchy overview than a spec.</p>
<p>First, all the plugins that perform the BeforeBuild perform their &quot;before_build&quot; tasks.</p>
<p>The build root (where the dist is being built) is made.</p>
<p>The FileGatherers gather and inject files into the distribution, then the FilePruners remove some of them.</p>
<p>All the FileMungers get a chance to muck about with each file, possibly changing its name, content, or installability.</p>
<p>Now that the distribution is basically set up, it needs an install tool, like a <i>Makefile.PL</i>. All the InstallTool-performing plugins are used to do whatever is needed to make the dist installable.</p>
<p>Everything is just about done. The files are all written out to disk and the AfterBuild plugins do their thing.</p> <h2>RELEASING YOUR DIST</h2>
<p>By running &quot;dzil release&quot;, you'll test your distribution, build a tarball of it, and upload it to the CPAN. Plugins are able to do things like check your version control system to make sure you're releasing a new version and that you tag the version you've just uploaded. It can also update your Changelog file, too, making sure that you don't need to know what your next version number will be before releasing.</p>
<p>The final CPAN release process is implemented by the UploadToCPAN plugin. However you can replace it by your own to match your own (company?) process.</p> <h2>SEE ALSO</h2>
<p>dzil</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
