---
title: "Config::GitLike::Git(3)"
name: "config-gitlike-git"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-gitlike-git/"
description: "Config::GitLike::Git – load Git configuration files"
---

<p>Config::GitLike::Git – load Git configuration files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Config::GitLike::Git;
    my $config = Config::GitLike::Git-&gt;new;
    $config-&gt;load("/path/to/repo");</code></pre><h2>DESCRIPTION</h2>
<p>This is a modification of Config::GitLike to look at the same locations that Git writes to. Unlike with Config::GitLike, you do not need to pass a confname to its constructor. This module also enables the Config::GitLike option to maintain git compatibility when reading and writing variables.</p>
<p>&quot;load&quot; in Config::GitLike should be passed path to the top level of a git repository -- this defaults to the current directory. It will append &quot;.git&quot; as necessary. It supports both bare and non-bare repositories.</p> <h2>METHODS</h2>
<p>This module overrides these methods from &quot;Config::GitLike&quot;:</p> <h3>dir_file</h3>
<p>The per-directory configuration file is <i>.git/config</i>. With an optional directory argument, will return a fully-qualified path to the configuration file, as git would edit with &quot;git config --local -C path&quot;.</p> <h3>user_file</h3>
<p>The per-user configuration file is <i>~/.gitconfig</i></p> <h3>global_file</h3>
<p>The per-host configuration file is <i>/etc/gitconfig</i></p> <h3>is_git_dir</h3>
<p>Returns true if a file contains the necessary files (as git would reckon it) for the path to be a git repository.</p> <h3>load_dirs</h3>
<p>Loads the relevant .git/config file.</p> <h2>SEE ALSO</h2>
<p>Config::GitLike</p> <h2>LICENSE</h2>
<p>You may modify and/or redistribute this software under the same terms as Perl 5.8.8.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 Best Practical Solutions, LLC</p> <h2>AUTHORS</h2>
<p>Alex Vandiver &lt;alexmv@bestpractical.com&gt;, Christine Spang &lt;spang@bestpractical.com&gt;</p>
