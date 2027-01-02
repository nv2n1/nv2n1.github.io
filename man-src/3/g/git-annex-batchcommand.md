---
title: "Git::Annex::BatchCommand(3)"
name: "git-annex-batchcommand"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-annex-batchcommand/"
description: "Git::Annex::BatchCommand – Perl interface to git-annex --batch commands"
---

<p>Git::Annex::BatchCommand – Perl interface to git-annex --batch commands</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>SYNOPSIS</h2>
<pre><code>  # you should not instantiate this class yourself; use Git::Annex::batch
  my $annex = Git::Annex-&gt;new("/home/spwhitton/annex");
  my $batch = $annex-&gt;batch("find", "--not", "--in=here");
  # see git-annex-find(1) -- `git annex find --batch --not --in here`
  # prints an empty string for each file which is not present
  say "foo/bar is not present in this repo" unless $batch-&gt;ask("foo/bar");</code></pre><h2>DESCRIPTION</h2>
<p>This class can be used to run git-annex commands which take the &quot;--batch&quot; option. You can feed the command lines of input and you will get back git-annex's responses.</p>
<p>The main point of using &quot;--batch&quot; commands from Perl is to keep git-annex running rather than repeatedly executing new git-annex processes to perform queries or request changes.</p> <h2>METHODS</h2> <h3>new($annex, $cmd, @args)</h3>
<p>Initialise a batch process in Git::Annex $annex, running git-annex subcommand $cmd (e.g. &quot;setpresentkey&quot;) with arguments @args.</p>
<p>You should use Git::Annex::batch in preference to this method.</p> <h3>say($input, ...)</h3>
<p>Say a line or lines of input to the batch command's standard input. Trailing line breaks in $input are optional.</p>
<p>In list context, returns a list of git-annex's responses to the items of input, chomped. In scalar context, returns the last of git-annex's responses, chomped.</p> <h3>ask($input, ...)</h3>
<p>Synonym for &quot;say&quot; method.</p> <h3>restart</h3>
<p>Kill and restart the &quot;--batch&quot; command.</p>
<p>This is sometimes needed to ensure the &quot;--batch&quot; command picks up changes made to the git-annex branch.</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2019-2021 by Sean Whitton &lt;spwhitton@spwhitton.name&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
