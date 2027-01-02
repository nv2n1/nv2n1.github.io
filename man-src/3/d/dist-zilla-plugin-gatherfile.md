---
title: "Dist::Zilla::Plugin::GatherFile(3)"
name: "dist-zilla-plugin-gatherfile"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-gatherfile/"
description: "Dist::Zilla::Plugin::GatherFile – gather individual file(s)"
---

<p>Dist::Zilla::Plugin::GatherFile – gather individual file(s)</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>SYNOPSIS</h2>
<pre><code>  [GatherFile]
  filename = examples/file.txt</code></pre><h2>DESCRIPTION</h2>
<p>This is a very, very simple FileGatherer plugin. It adds all the files referenced by the &quot;filename&quot; option that are found in the directory named in the &quot;root&quot; attribute. If the root begins with a tilde, the tilde is passed through glob() first.</p>
<p>Since normally every distribution will use a GatherDir plugin, you would only need to use the GatherFile plugin if the file was already being excluded (e.g. from an &quot;exclude_match&quot; configuration).</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>root</h3>
<p>This is the directory in which to look for files. If not given, it defaults to the dist root -- generally, the place where your <i>dist.ini</i> or other configuration file is located.</p> <h3>prefix</h3>
<p>This parameter can be set to place the gathered files under a particular directory. See the description above for an example.</p> <h3>filename</h3>
<p>The name of the file to gather, relative to the &quot;root&quot;. Can be used more than once.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
