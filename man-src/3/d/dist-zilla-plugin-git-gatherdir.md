---
title: "Dist::Zilla::Plugin::Git::GatherDir(3)"
name: "dist-zilla-plugin-git-gatherdir"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-git-gatherdir/"
description: "Dist::Zilla::Plugin::Git::GatherDir – Gather all tracked files in a Git working directory"
---

<p>Dist::Zilla::Plugin::Git::GatherDir – Gather all tracked files in a Git working directory</p> <h2>VERSION</h2>
<p>version 2.052</p> <h2>SYNOPSIS</h2>
<p>In your dist.ini:</p><pre><code>    [Git::GatherDir]
    root = .                     ; this is the default
    prefix =                     ; this is the default
    include_dotfiles = 0         ; this is the default
    include_untracked = 0        ; this is the default
    exclude_filename = dir/skip  ; there is no default
    exclude_match = ^local_      ; there is no default</code></pre><h2>DESCRIPTION</h2>
<p>This is a trivial variant of the GatherDir plugin. It looks in the directory named in the &quot;root&quot; attribute and adds all the Git tracked files it finds there (as determined by &quot;git ls-files&quot;). If the root begins with a tilde, the tilde portion is passed through glob() first.</p>
<p>Most users just need:</p>

<pre>  [Git::GatherDir]
</pre>
<p>...and this will pick up all tracked files from the current directory into the dist. You can use it multiple times, as you can any other plugin, by providing a plugin name. For example, if you want to include external specification files into a subdir of your dist, you might write:</p>

<pre>  [Git::GatherDir]
  ; this plugin needs no config and gathers most of your files
  [Git::GatherDir / SpecFiles]
  ; this plugin gets all tracked files in the root dir and adds them under ./spec
  root   = ~/projects/my-project/spec
  prefix = spec
</pre> <h2>ATTRIBUTES</h2>
<p>This plugin inherits attributes from Dist::Zilla::Plugin::GatherDir, with the following modifications:</p> <h3>root</h3>
<p>See &quot;root&quot; in Dist::Zilla::Plugin::GatherDir. It does not need to be the root of a Git repository, but it must be inside a repository.</p> <h3>include_untracked</h3>
<p>By default, files not tracked by Git will not be gathered. If this is set to a true value, then untracked files not covered by a Git ignore pattern (i.e. those reported by &quot;git ls-files -o --exclude-standard&quot;) are also gathered (and you'll probably want to use Git::Check to ensure all files are checked in before a release).</p>
<p>&quot;include_untracked&quot; requires at least Git 1.5.4, but you should probably not use it if your Git is older than 1.6.5.2. Versions before that would not list files matched by your <i>.gitignore</i>, even if they were already being tracked by Git (which means they will not be gathered, even though they should be). Whether that is a problem depends on the contents of your exclude files (including the global one, if any).</p> <h3>follow_symlinks</h3>
<p>Git::GatherDir does not honor GatherDir's follow_symlinks option. While the attribute exists (because Git::GatherDir is a subclass), setting it has no effect.</p>
<p>Directories that are symlinks will not be gathered. Instead, you'll get a message saying &quot;WARNING: %s is symlink to directory, skipping it&quot;. To suppress the warning, add that directory to &quot;exclude_filename&quot; or &quot;exclude_match&quot;. To gather the files in the symlinked directory, use a second instance of GatherDir or Git::GatherDir with appropriate &quot;root&quot; and &quot;prefix&quot; options.</p>
<p>Files which are symlinks are always gathered.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Dist-Zilla-Plugin-Git&gt; (or bug-Dist-Zilla-Plugin-Git@rt.cpan.org &lt;mailto:bug-Dist-Zilla-Plugin-Git@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://dzil.org/#mailing-list&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#distzilla&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#distzilla&gt;.</p> <h2>AUTHOR</h2>
<p>Jerome Quelin</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2009 by Jerome Quelin.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
