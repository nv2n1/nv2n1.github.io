---
title: "git-annex-copy(1)"
name: "git-annex-copy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-copy/"
description: "git-annex-copy – copy content of files to/from another repository"
---

<p>git-annex-copy – copy content of files to/from another repository</p> <h2>SYNOPSIS</h2>
<pre><code>git annex copy [path ...] [--from=remote|--to=remote]</code></pre><h2>DESCRIPTION</h2>
<p>Copies the content of files from or to another remote.</p>
<p>With no parameters, operates on all annexed files in the current directory. Paths of files or directories to operate on can be specified.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--from=remote</b></dt> 
 
 
<dd>Copy the content of files from the specified remote to the local repository.</dd> 
 
<dd>Any files that are not available on the remote will be silently skipped.</dd> 
<dt><b>--to=remote</b></dt> 
<dd>Copy the content of files from the local repository to the specified remote.</dd> 
<dt><b>--to=here</b></dt> 
<dd>Copy the content of files from all reachable remotes to the local repository.</dd> 
<dt><b>--from=remote1 --to=remote2</b></dt> 
<dd>Copy the content of files that are in remote1 to remote2.</dd> 
 
<dd>This is implemented by first downloading the content from remote1 to the local repository (if not already present), then sending it to remote2, and then deleting the content from the local repository (if it was not present to start with).</dd> 
<dt><b>--from-anywhere --to=remote</b></dt> 
<dd>Copy to the remote files from the local repository as well as from any reachable remotes.</dd> 
<dt><b>--jobs=N</b> <b>-JN</b></dt> 
<dd>Enables parallel transfers with up to the specified number of jobs running at once. For example: <b>-J10</b></dd> 
 
<dd>Setting this to &quot;cpus&quot; will run one job per CPU core.</dd> 
 
<dd>Note that when using --from with --to, twice this many jobs will run at once, evenly split between the two remotes.</dd> 
<dt><b>--auto</b></dt> 
<dd>Rather than copying all specified files, only copy those that don't yet have the desired number of copies, or that are preferred content of the destination repository. See git-annex-preferred-content(1)</dd> 
<dt><b>--fast</b></dt> 
<dd>When copying content to a remote, avoid a round trip to check if the remote already has content. This can be faster, but might skip copying content to the remote in some cases.</dd> 
<dt><b>--all</b> <b>-A</b></dt> 
<dd>Rather than specifying a filename or path to copy, this option can be used to copy all available versions of all files.</dd> 
 
<dd>This is the default behavior when running git-annex in a bare repository.</dd> 
<dt><b>--branch=ref</b></dt> 
<dd>Operate on files in the specified branch or treeish.</dd> 
<dt><b>--unused</b></dt> 
<dd>Operate on files found by last run of git-annex unused.</dd> 
<dt><b>--failed</b></dt> 
<dd>Operate on files that have recently failed to be transferred.</dd> 
<dt><b>--key=keyname</b></dt> 
<dd>Use this option to copy a specified key.</dd> 
<dt>matching options</dt> 
<dd>The git-annex-matching-options(1) can be used to specify what to copy.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enables batch mode, in which lines containing names of files to copy are read from stdin.</dd> 
 
<dd>As each specified file is processed, the usual progress output is displayed. If a file's content does not need to be copied, or it does not match specified matching options, or it is not an annexed file, a blank line is output in response instead.</dd> 
 
<dd>Since the usual output while copying a file is verbose and not machine-parseable, you may want to use --json in combination with --batch.</dd> 
<dt><b>--batch-keys</b></dt> 
<dd>This is like <b>--batch</b> but the lines read from stdin are parsed as keys.</dd> 
<dt><b>-z</b></dt> 
<dd>Makes batch input be delimited by nulls instead of the usual newlines.</dd> 
<dt><b>--json</b></dt> 
<dd>Enable JSON output. This is intended to be parsed by programs that use git-annex. Each line of output is a JSON object.</dd> 
<dt><b>--json-progress</b></dt> 
<dd>Include progress objects in JSON output.</dd> 
<dt><b>--json-error-messages</b></dt> 
<dd>Messages that would normally be output to standard error are included in the JSON instead.</dd> 
<dt>Also the git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-get(1)</p>
<p>git-annex-move(1)</p>
<p>git-annex-drop(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
