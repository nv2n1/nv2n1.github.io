---
title: "gh-alias-set(1)"
name: "gh-alias-set"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-alias-set/"
description: "gh-alias-set – Create a shortcut for a gh command"
---

<p>gh-alias-set – Create a shortcut for a gh command</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh alias set &lt;alias&gt; &lt;expansion&gt; [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Define a word that will expand to a full gh command when invoked.</p>

<p>The expansion may specify additional arguments and flags. If the expansion includes positional placeholders such as <b>$1</b>, extra arguments that follow the alias will be inserted appropriately. Otherwise, extra arguments will be appended to the expanded command.</p>

<p>Use <b>-</b> as expansion argument to read the expansion string from standard input. This is useful to avoid quoting issues when defining expansions.</p>

<p>If the expansion starts with <b>!</b> or if <b>--shell</b> was given, the expansion is a shell expression that will be evaluated through the <b>sh</b> interpreter when the alias is invoked. This allows for chaining multiple commands via piping and redirection.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--clobber</b></dt> 
<dd>Overwrite existing aliases of the same name  </dd> 
<dt><b>-s</b>, <b>--shell</b></dt> 
<dd>Declare an alias to be passed through a shell interpreter   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># note: Command Prompt on Windows requires using double quotes for arguments
$ gh alias set pv 'pr view'
$ gh pv -w 123  #=&gt; gh pr view -w 123
$ gh alias set bugs 'issue list --label=bugs'
$ gh bugs
$ gh alias set homework 'issue list --assignee @me'
$ gh homework
$ gh alias set 'issue mine' 'issue list --mention @me'
$ gh issue mine
$ gh alias set epicsBy 'issue list --author=&quot;$1&quot; --label=&quot;epic&quot;'
$ gh epicsBy vilmibm  #=&gt; gh issue list --author=&quot;vilmibm&quot; --label=&quot;epic&quot;
$ gh alias set --shell igrep 'gh issue list --label=&quot;$1&quot; | grep &quot;$2&quot;'
$ gh igrep epic foo  #=&gt; gh issue list --label=&quot;epic&quot; | grep &quot;foo&quot;
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-alias(1)</b></p>
