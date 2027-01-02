---
title: "notmuch-git(1)"
name: "notmuch-git"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-git/"
description: "notmuch-git – manage notmuch tags with git"
---

<p>notmuch-git – manage notmuch tags with git</p> <h2>SYNOPSIS</h2>
<p>notmuch git [-h] [-N] [-C repo] [-p prefix] [-v] [-l log level] subcommand</p><p>nmbug [-h] [-C repo] [-p prefix] [-v] [-l log level] subcommand</p><h2>DESCRIPTION</h2>
<p>Manage notmuch tags with Git.</p> <h3>OPTIONS</h3>
<p>Supported options for <i>notmuch git</i> include</p> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>show help message and exit</dd>
</dl><dl> 
<dt><b>-N, --nmbug</b></dt> 
<dd>Set defaults for <b>--tag-prefix</b> and <b>--git-dir</b> suitable for the notmuch bug tracker</dd>
</dl><dl> 
<dt><b>-C &lt;repo&gt;, --git-dir &lt;repo&gt;</b></dt> 
<dd>Operate on git repository <i>repo</i>. See REPOSITORY LOCATION for defaults.</dd>
</dl><dl> 
<dt><b>-p &lt;prefix&gt;, --tag-prefix &lt;prefix&gt;</b></dt> 
<dd>Operate only on tags with prefix <i>prefix</i>. See PREFIX VALUE for defaults.</dd>
</dl><dl> 
<dt><b>-v, --version</b></dt> 
<dd>show notmuch-git's version number and exit</dd>
</dl><dl> 
<dt><b>-l &lt;level&gt;, --log-level &lt;level&gt;</b></dt> 
<dd>Log verbosity, one of: <i>critical</i>, <i>error</i>, <i>warning</i>, <i>info</i>, <i>debug</i>. Defaults to <i>warning</i>.</dd>
</dl><h3>SUBCOMMANDS</h3>
<p>For help on a particular subcommand, run: 'notmuch-git ... &lt;command&gt; --help'.</p> <dl> 
<dt><b>archive [tree-ish] [arg ...]</b></dt> 

</dl><p>Dump a tar archive of a committed tag set using 'git archive'. See REPOSITORY CONTENTS for details of the archive contents.</p> <dl> 
<dt><b>tree-ish</b></dt> 

</dl>
<p>The tree or commit to produce an archive for. Defaults to 'HEAD'.</p> <dl> 
<dt><b>arg</b></dt> 

</dl>
<p>If present, any optional arguments are passed through to <b><a href="/docs/linux/man/1-git-archive/">git-archive</a>(1) &lt;https://manpages.debian.org/git-archive.1.html&gt;</b>. Arguments to <i>git-archive</i> are reordered so that <i>tree-ish</i> comes last.</p>
<dl> 
<dt><b>checkout [-f|--force]</b></dt> 

</dl><p>Update the notmuch database from git.</p>
<p>This is mainly useful to discard your changes in notmuch relative to git.</p> <dl> 
<dt><b>[-f|--force]</b></dt> 

</dl>
<p>Override checks that prevent modifying tags for large fractions of messages in the database. See also git.safe_fraction.</p>
<dl> 
<dt><b>clone &lt;repository&gt;</b></dt> 

</dl><p>Create a local <i>notmuch git</i> repository from a remote source.</p>
<p>This wraps 'git clone', adding some options to avoid creating a working tree while preserving remote-tracking branches and upstreams.</p> <dl> 
<dt><b>repository</b></dt> 

</dl>
<p>The (possibly remote) repository to clone from. See the URLS section of <b><a href="/docs/linux/man/1-git-clone/">git-clone</a>(1) &lt;https://manpages.debian.org/git-clone.1.html&gt;</b> for more information on specifying repositories.</p>
<dl> 
<dt><b>commit [-f|--force] [message]</b></dt> 

</dl><p>Commit prefix-matching tags from the notmuch database to git.</p> <dl> 
<dt><b>message</b></dt> 

</dl>
<p>Optional text for the commit message.</p> <dl> 
<dt><b>-f|--force</b></dt> 

</dl>
<p>Override checks that prevent modifying tags for large fractions of messages in the database. See also git.safe_fraction.</p>
<dl> 
<dt><b>fetch [remote]</b></dt> 

</dl><p>Fetch changes from the remote repository.</p> <dl> 
<dt><b>remote</b></dt> 

</dl>
<p>Override the default configured in <i>branch.&lt;name&gt;.remote</i> to fetch from a particular remote repository (e.g. <i>origin</i>).</p>
<dl> 
<dt><b>help</b></dt> 

</dl><p>Show brief help for an <i>notmuch git</i> command.</p> <dl> 
<dt><b>init [--format-version=N]</b></dt> 

</dl><p>Create an empty <i>notmuch git</i> repository.</p>
<p>This wraps 'git init' with a few extra steps to support subsequent status and commit commands.</p> <dl> 
<dt><b>--format-version=N</b></dt> 

</dl>
<p>Create a repo in format version N. By default notmuch-git uses the highest supported version, which is the best choice for most use-cases.</p>
<dl> 
<dt><b>log [arg ...]</b></dt> 

</dl><p>A wrapper for 'git log'.</p> <dl> 
<dt><b>arg</b></dt> 

</dl>
<p>Additional arguments are passed through to 'git log'.</p>
<p>After running <i>notmuch git fetch</i>, you can inspect the changes with</p> 
<pre>$ notmuch git log HEAD..@{upstream}
</pre>
<dl> 
<dt><b>merge [reference]</b></dt> 

</dl><p>Merge changes from 'reference' into HEAD and load the result into notmuch.</p> <dl> 
<dt><b>reference</b></dt> 

</dl>
<p>Reference, usually other branch heads, to merge into our branch. Defaults to <i>@{upstream}</i>.</p>
<dl> 
<dt><b>pull [repository] [refspec ...]</b></dt> 

</dl><p>Pull (merge) remote repository changes to notmuch.</p>
<p><b>pull</b> is equivalent to <b>fetch</b> followed by <b>merge</b>. We use the git-configured repository for your current branch (<i>branch.&lt;name&gt;.repository</i>, likely <i>origin</i>, and <i>branch.&lt;name&gt;.merge</i>, likely <i>master</i> or <i>main</i>).</p> <dl> 
<dt><b>repository</b></dt> 

</dl>
<p>The &quot;remote&quot; repository that is the source of the pull. This parameter can be either a URL (see the section GIT URLS in <b><a href="/docs/linux/man/1-git-pull/">git-pull</a>(1) &lt;https://manpages.debian.org/git-pull.1.html&gt;</b>) or the name of a remote (see the section REMOTES in <b><a href="/docs/linux/man/1-git-pull/">git-pull</a>(1) &lt;https://manpages.debian.org/git-pull.1.html&gt;</b>).</p> <dl> 
<dt><b>refspec</b></dt> 

</dl>
<p>Refspec (usually a branch name) to fetch and merge. See the <i>refspec</i> entry in the OPTIONS section of <b>git-pull(1 &lt;https://manpages.debian.org/git-pull.1.html&gt;</b>) for other possibilities.</p>
<dl> 
<dt><b>push [repository] [refspec]</b></dt> 

</dl><p>Push the local <i>notmuch git</i> git state to a remote repository.</p> <dl> 
<dt><b>repository</b></dt> 

</dl>
<p>The &quot;remote&quot; repository that is the destination of the push. This parameter can be either a URL (see the section GIT URLS in <b><a href="/docs/linux/man/1-git-push/">git-push</a>(1) &lt;https://manpages.debian.org/git-push.1.html&gt;</b>) or the name of a remote (see the section REMOTES in <b><a href="/docs/linux/man/1-git-push/">git-push</a>(1) &lt;https://manpages.debian.org/git-push.1.html&gt;</b>).</p> <dl> 
<dt><b>refspec</b></dt> 

</dl>
<p>Refspec (usually a branch name) to push. See the <i>refspec</i> entry in the OPTIONS section of <b><a href="/docs/linux/man/1-git-push/">git-push</a>(1) &lt;https://manpages.debian.org/git-push.1.html&gt;</b> for other possibilities.</p>
<dl> 
<dt><b>status</b></dt> 

</dl><p>Show pending updates in notmuch or git repo.</p>
<p>Prints lines of the form</p>
<pre>ng Message-Id tag</pre>

<p>where n is a single character representing notmuch database status</p> <dl> 
<dt><b>A</b></dt> 

</dl>
<p>Tag is present in notmuch database, but not committed to git (equivalently, tag has been deleted in git repo, e.g. by a pull, but not restored to notmuch database).</p> <dl> 
<dt><b>D</b></dt> 

</dl>
<p>Tag is present in git repo, but not restored to notmuch database (equivalently, tag has been deleted in notmuch).</p> <dl> 
<dt><b>U</b></dt> 

</dl>
<p>Message is unknown (missing from local notmuch database).</p>
<p>The second character <i>g</i> (if present) represents a difference between local and upstream branches. Typically <i>notmuch git fetch</i> needs to be run to update this.</p> <dl> 
<dt><b>a</b></dt> 

</dl>
<p>Tag is present in upstream, but not in the local git branch.</p> <dl> 
<dt><b>d</b></dt> 

</dl>
<p>Tag is present in local git branch, but not upstream.</p>
<h2>REPOSITORY CONTENTS</h2>
<p>The tags are stored in the git repo (and exported) as a set of empty files. These empty files are contained within a directory named after the message-id.</p>
<p>In what follows <i>encode()</i> represents a POSIX filesystem safe encoding. The encoding preserves alphanumerics, and the characters <i>+-_@=.,:</i>. All other octets are replaced with <i>%</i> followed by a two digit hex number.</p>
<p>Currently notmuch-git can read any format version, but can only create (via <b>init</b>) version 1 repositories.</p> <h3>Version 0</h3>
<p>This is the legacy format created by the <i>nmbug</i> tool prior to release 0.37. For a message with Message-Id <i>id</i>, for each tag <i>tag</i>, there is an empty file with path</p> <p>tags/ <i>encode</i> (<i>id</i>) / <i>encode</i> (<i>tag</i>)</p><h3>Version 1</h3>
<p>In format version 1 and later, the format version is contained in a top level file called FORMAT.</p>
<p>For a message with Message-Id <i>id</i>, for each tag <i>tag</i>, there is an empty file with path</p> <p>tags/ <i>hash1</i> (<i>id</i>) / <i>hash2</i> (<i>id</i>) <i>encode</i> (<i>id</i>) / <i>encode</i> (<i>tag</i>)</p><p>The hash functions each represent one byte of the <i>blake2b</i> hex digest.</p>
<p>Compared to version 0, this reduces the number of subdirectories within each directory.</p> <h2>REPOSITORY LOCATION</h2>
<p>notmuch-git uses the first of the following with a non-empty value to locate the git repository.</p> <ul> <li>Option <b>--git-dir</b>.</li> <li>Environment variable <b>NOTMUCH_GIT_DIR</b>.</li> <li>Configuration item git.path</li> <li>If invoked as <i>nmbug</i> or with the <b>--nmbug</b> option, <b>$HOME/.nmbug</b>; otherwise <b>$XDG_DATA_HOME/notmuch/$NOTMUCH_PROFILE/git</b>.</li>
</ul><h2>PREFIX VALUE</h2>
<p>notmuch-git uses the first of the following with a non-null value to define the tag prefix.</p> <ul> <li>Option <b>--tag-prefix</b>.</li> <li>Environment variable <b>NOTMUCH_GIT_PREFIX</b>.</li> <li>Configuration item git.tag_prefix.</li> <li>If invoked as <i>nmbug</i> or with the <b>--nmbug</b> option, <b>notmuch::</b>, otherwise the empty string.</li>
</ul><h2>ENVIRONMENT</h2>
<p>Variable <b>NOTMUCH_PROFILE</b> influences REPOSITORY LOCATION. If it is unset, 'default' is assumed.</p> <dl> 
<dt><b>NOTMUCH_GIT_DIR</b></dt> 
<dd>Default location of git repository. Overridden by <b>--git-dir</b>.</dd>
</dl><dl> 
<dt><b>NOTMUCH_GIT_PREFIX</b></dt> 
<dd>Default tag prefix (filter). Overridden by <b>--tag-prefix</b>.</dd>
</dl><h2>SEE ALSO</h2>
<p>notmuch, notmuch-dump, notmuch-restore, notmuch-tag</p> <h2>Author</h2>
<p>Carl Worth and many others</p> <h2>Copyright</h2>
<p>2009-2026, Carl Worth and many others</p>
