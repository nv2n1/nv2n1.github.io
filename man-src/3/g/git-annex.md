---
title: "Git::Annex(3)"
name: "git-annex"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-annex/"
description: "Git::Annex – Perl interface to git-annex repositories"
---

<p>Git::Annex – Perl interface to git-annex repositories</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>SYNOPSIS</h2>
<pre><code>  my $annex = Git::Annex-&gt;new("/home/spwhitton/annex");
  # run `git annex unused` and then `git log` to get information about
  # unused git annex keys
  my $unused_files
    = $self-&gt;unused(used_refspec =&gt; "+refs/heads/master", log =&gt; 1);
  for my $unused_file (@$unused_files) {
      say "unused file " . $unused_file-&gt;{key} . ":";
      say "";
      say "  $_" for $unused_file-&gt;{log_lines};
      say "";
      say "you can drop it with: `git annex dropunused "
        . $unused_file-&gt;{number} . "`";
      say "";
  }
  # embedded Git::Wrapper instance with shortcut to access annex subcommands
  say for $annex-&gt;annex-&gt;find(qw(--not --in here));
  $annex-&gt;annex-&gt;copy(qw(-t cloud --in here --and --lackingcopies=1));</code></pre><h2>DESCRIPTION</h2>
<p>An instance of the Git::Annex class represents a git repository in which &quot;git annex init&quot; has been run. This module provides some useful methods for working with such repositories from Perl. See &lt;https://git-annex.branchable.com/&gt; for more information on git-annex.</p> <h2>ATTRIBUTES</h2> <h3>toplevel</h3>
<p>The root of the repository.</p> <h3>git</h3>
<p>An instance of Git::Wrapper initialised in the repository.</p> <h3>annex</h3>
<p>Gives access to git-annex subcommands in the same way that Git::Annex::git gives access to git subcommands. So</p>

<pre>    $self-&gt;git-&gt;annex(&quot;contentlocation&quot;, $key);
</pre>
<p>may be written</p>

<pre>    $self-&gt;annex-&gt;contentlocation($key);
</pre> <h2>METHODS</h2> <h3>new($dir)</h3>
<p>Instantiate an object representing a git-annex located in $dir.</p> <h3>unused(%opts)</h3>
<p>Runs &quot;git annex unused&quot; and returns a hashref containing information on unused files.</p>
<p>The information is cached inside the &quot;.git/annex&quot; directory. This means that a user can keep running your script without repeatedly executing expensive &quot;git annex&quot; and &quot;git log&quot; commands.</p>
<p>Optional arguments:</p>
<dl> 
<dt>log</dt> 
<dd>If true, run &quot;git log --stat -S&quot; on each unused file, to see what filenames the unused data had if and when it was used data in the annex. <p>Defaults to false, but if there is log data in the cache it will always be returned.</p> </dd> 
<dt>from</dt> 
<dd>Corresponds to the &quot;--from&quot; option to &quot;git annex unused&quot;.</dd> 
<dt>used_refspec</dt> 
<dd>Corresponds to the &quot;--used-refspec&quot; option to &quot;git annex unused&quot;. <p>Defaults to the &quot;annex.used-refspec&quot; git config key if set, or &quot;+refs/heads/*:-refs/heads/synced/*&quot;.</p> </dd>
</dl> <h3>abs_contentlocation($key)</h3>
<p>Returns an absolute path to the content for git-annex key $key.</p> <h3>batch($cmd, @args)</h3>
<p>Instantiate a &quot;Git::Annex::BatchCommand&quot; object by starting up a git-annex &quot;--batch&quot; command.</p>

<pre>  my $batch = $annex-&gt;batch(&quot;find&quot;, &quot;--in=here&quot;);
  say &quot;foo/bar annexed content is present in this repo&quot;
    if $batch-&gt;say(&quot;foo/bar&quot;);
  # kill the batch process:
  undef $batch;
</pre> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019-2021 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
