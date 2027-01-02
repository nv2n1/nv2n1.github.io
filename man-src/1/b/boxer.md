---
title: "boxer(1)"
name: "boxer"
section: "1"
letter: "b"
url: "/docs/linux/man/1-boxer/"
description: "boxer – boxer command line utils"
---

<p>boxer – boxer command line utils</p> <h2>VERSION</h2>
<p>Version v1.4.3</p> <h2>SYNOPSIS</h2>
<pre><code>    $ boxer compose parl-greens
    Done: composed preseed.cfg and script.sh for a DebianParl system
    $ boxer bootstrap lxp5
    Done: created rootfs for lxp5 node
    # TODO: below command are not yet implemented
    $ boxer install
    [...]
    Done: Installed "Debian GNU/Linux 11 (bullseye)" to /media/boxer
    $ boxer install --arch armhf --classes swedish kde webdesign
    [...]
    Done: Installed "Debian GNU/Linux 11 (bullseye)" to /media/boxer
    $ boxer detect
    Analyzing current system...
    Report and custom class saved below directory /tmp/boxer.wcJxHnql6f
    $ boxer refresh --script ~/refresh.sh
    Shell script (to be executed by root) saved as ~/refresh.sh</code></pre><h2>DESCRIPTION</h2>
<p>boxer is a single front-end to various &quot;boxing&quot; tasks - i.e. structured system-wide tasks commonly applied in batch to larger deployments.</p>
<p>Unlike tools like Puppet, CFEngine and Chef which operates on top of an installed system, boxer preferrably interacts with the packaging system of the system. Boxer is inspired by Fully Automated Installer (FAI) and the classes are modelled after that tool, but goal of boxer is to become obsolete: boxer can include custom tweaks but encourages avoiding them and instead pass upstream to distro designers the needed customizations.</p>
<p>The core distribution includes commands to analyze, initialize and refresh a Debian(-based) operating system.</p>
<p>However, boxer is pluggable and it is anticipated that plugins on CPAN will cover other related tasks.</p> <h2>COMMANDS</h2>
<p>This section describes the commands included with the core Boxer::CLI distribution. Others are available as plugins. Run &quot;boxer commands&quot; to see a list of locally installed commands.</p> <h3>Meta Commands</h3>
<p><i>&quot;boxer about&quot;</i><i></i></p>
<p>Shows the version numbers of all installed boxer commands, plus the CPAN ID of each command's author.</p>
<p><i>&quot;boxer aliases&quot;</i><i></i></p>
<p>Many commands have aliases or shortcuts. For example, the following two are equivalent:</p>

<pre>   $ boxer install --arch armhf --classes swedish
   $ boxer deploy --arch armhf --classes swedish
</pre>
<p>&quot;boxer aliases&quot; shows a list of available aliases.</p>
<p><i>&quot;boxer commands&quot;</i><i></i></p>
<p>Shows a list of installed boxer commands, along with a brief extract.</p>
<p><i>&quot;boxer help&quot;</i><i></i></p>
<p>Running the &quot;boxer help&quot; command on its own shows a list of commands with their abstracts. Detailed help for a particular command can be shown by providing that as an argument. For example, for help on the &quot;boxer detect&quot; command, run:</p>

<pre>   $ boxer help detect
</pre> <h3>System creation/manipulation</h3>
<p><i>&quot;boxer install&quot;</i><i></i></p>
<p><i>&quot;boxer update&quot;</i><i></i></p> <h3>Class handling</h3>
<p><i>&quot;boxer enable&quot;</i><i></i></p>
<p><i>&quot;boxer disable&quot;</i><i></i></p>
<p><i>&quot;boxer analyze&quot;</i><i></i></p> <h3>Class exchange</h3>
<p><i>&quot;boxer pull&quot;</i><i></i></p>
<p><i>&quot;boxer push&quot;</i><i></i></p>
<p><i>&quot;boxer publish&quot;</i><i></i></p> <h2>SEE ALSO</h2>
<p>Find Boxer::CLI plugins on MetaCPAN: &lt;https://metacpan.org/search?q=Boxer::CLI::Command&gt;.</p> <h2>AUTHOR</h2>
<p>Jonas Smedegaard &quot;&lt;dr@jones.dk&gt;&quot;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright © 2013-2016 Jonas Smedegaard</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
