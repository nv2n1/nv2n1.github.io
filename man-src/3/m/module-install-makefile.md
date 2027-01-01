---
title: "Module::Install::Makefile(3)"
name: "module-install-makefile"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-makefile/"
description: "Module::Install::MakeMaker – Extension Rules for ExtUtils::MakeMaker"
---

<p>Module::Install::MakeMaker – Extension Rules for ExtUtils::MakeMaker</p> <h2>SYNOPSIS</h2>
<p>In your Makefile.PL:</p><pre><code>    use inc::Module::Install;
    WriteMakefile();</code></pre><h2>DESCRIPTION</h2>
<p>This module is a wrapper around <b>ExtUtils::MakeMaker</b>. It exports two functions: &quot;prompt&quot; (an alias for &quot;ExtUtils::MakeMaker::prompt&quot;) and &quot;WriteMakefile&quot;.</p>
<p>The &quot;WriteMakefile&quot; function will pass on keyword/value pair functions to &quot;ExtUtils::MakeMaker::WriteMakefile&quot;. The required parameters &quot;NAME&quot; and &quot;VERSION&quot; (or &quot;VERSION_FROM&quot;) are not necessary if it can find them unambiguously in your code.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>This module also adds some Configuration parameters of its own:</p> <h3>NAME</h3>
<p>The NAME parameter is required by <b>ExtUtils::MakeMaker</b>. If you have a single module in your distribution, or if the module name indicated by the current directory exists under <i>lib/</i>, this module will use the guessed package name as the default.</p>
<p>If this module can't find a default for &quot;NAME&quot; it will ask you to specify it manually.</p> <h3>VERSION</h3>
<p><b>ExtUtils::MakeMaker</b> requires either the &quot;VERSION&quot; or &quot;VERSION_FROM&quot; parameter. If this module can guess the package's &quot;NAME&quot;, it will attempt to parse the &quot;VERSION&quot; from it.</p>
<p>If this module can't find a default for &quot;VERSION&quot; it will ask you to specify it manually.</p> <h2>MAKE TARGETS</h2>
<p><b>ExtUtils::MakeMaker</b> provides you with many useful &quot;make&quot; targets. A &quot;make&quot; <b>target</b> is the word you specify after &quot;make&quot;, like &quot;test&quot; for &quot;make test&quot;. Some of the more useful targets are:</p>
<ul> <li>all <p>This is the default target. When you type &quot;make&quot; it is the same as entering &quot;make all&quot;. This target builds all of your code and stages it in the &quot;blib&quot; directory.</p> </li> <li>test <p>Run your distribution's test suite.</p> </li> <li>install <p>Copy the contents of the &quot;blib&quot; directory into the appropriate directories in your Perl installation.</p> </li> <li>dist <p>Create a distribution tarball, ready for uploading to CPAN or sharing with a friend.</p> </li> <li>clean distclean purge <p>Remove the files created by &quot;perl Makefile.PL&quot; and &quot;make&quot;.</p> </li> <li>help <p>Same as typing &quot;perldoc ExtUtils::MakeMaker&quot;.</p> </li>
</ul>
<p>This module modifies the behaviour of some of these targets, depending on your requirements, and also adds the following targets to your Makefile:</p>
<ul> <li>cpurge <p>Just like purge, except that it also deletes the files originally added by this module itself.</p> </li> <li>chelp <p>Short cut for typing &quot;perldoc Module::Install&quot;.</p> </li> <li>distsign <p>Short cut for typing &quot;cpansign -s&quot;, for <b>Module::Signature</b> users to sign the distribution before release.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Module::Install, CPAN::MakeMaker, CPAN::MakeMaker::Philosophy</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p>
<p>Brian Ingerson &lt;INGY@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Some parts copyright 2008 - 2012 Adam Kennedy.</p>
<p>Copyright 2002, 2003, 2004 Audrey Tang and Brian Ingerson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
