---
title: "Dist::Zilla::Plugin::GatherDir(3)"
name: "dist-zilla-plugin-gatherdir"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-gatherdir/"
description: "Dist::Zilla::Plugin::GatherDir – gather all the files in a directory"
---

<p>Dist::Zilla::Plugin::GatherDir – gather all the files in a directory</p> <h2>VERSION</h2>
<p>version 6.037</p> <h2>DESCRIPTION</h2>
<p>This is a very, very simple FileGatherer plugin. It looks in the directory named in the &quot;root&quot; attribute and adds all the files it finds there. If the root begins with a tilde, the tilde is passed through glob() first.</p>
<p>Almost every dist will be built with one GatherDir plugin, since it's the easiest way to get files from disk into your dist. Most users just need:</p>

<pre>  [GatherDir]
  [PruneCruft]
</pre>
<p>...and this will pick up all the files from the current directory into the dist. (PruneCruft is needed, here, to drop files that might present as build artifacts, but should not be shipped.) You can use it multiple times, as you can any other plugin, by providing a plugin name. For example, if you want to include external specification files into a subdir of your dist, you might write:</p>

<pre>  [GatherDir]
  ; this plugin needs no config and gathers most of your files
  [GatherDir / SpecFiles]
  ; this plugin gets all the files in the root dir and adds them under ./spec
  root   = ~/projects/my-project/spec
  prefix = spec
</pre> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>root</h3>
<p>This is the directory in which to look for files. If not given, it defaults to the dist root -- generally, the place where your <i>dist.ini</i> or other configuration file is located. It may begin with &quot;~&quot; (or &quot;~user&quot;) to mean your (or some other user's) home directory. If a relative path, it is relative to the dist root.</p> <h3>prefix</h3>
<p>This parameter can be set to place the gathered files under a particular directory. See the description above for an example.</p> <h3>include_dotfiles</h3>
<p>By default, files will not be included if they begin with a dot. This goes both for files and for directories relative to the &quot;root&quot;.</p>
<p>In almost all cases, the default value (false) is correct.</p> <h3>follow_symlinks</h3>
<p>By default, symlinks pointing to directories will not be followed; set &quot;follow_symlinks = 1&quot; to traverse these links as if they were normal directories.</p>
<p>In all followed directories, files which are symlinks are <b>always</b> gathered, with the link turning into a normal file.</p> <h3>exclude_filename</h3>
<p>To exclude certain files from being gathered, use the &quot;exclude_filename&quot; option. The filename is matched exactly, relative to &quot;root&quot;. This may be used multiple times to specify multiple files to exclude.</p> <h3>exclude_match</h3>
<p>This is just like &quot;exclude_filename&quot; but provides a regular expression pattern. Filenames matching the pattern (relative to &quot;root&quot;) are not gathered. This may be used multiple times to specify multiple patterns to exclude.</p> <h3>prune_directory</h3>
<p>While traversing, any directory matching the regular expression pattern will not be traversed further. This may be used multiple times to specify multiple directories to skip.</p> <h2>AUTHOR</h2>
<p>Ricardo SIGNES 😏 &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Ricardo SIGNES.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
