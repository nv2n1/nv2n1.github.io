---
title: "bup-get(1)"
name: "bup-get"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bup-get/"
description: "bup-get – copy repository items (CAUTION: EXPERIMENTAL)"
---

<p>bup-get – copy repository items (CAUTION: EXPERIMENTAL)</p> <h2>SYNOPSIS</h2>
<pre><code>bup get [-s source-path] [-r host:path] OPTIONS &lt;(METHOD ref [dest])&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>bup get copies the indicated <i>ref</i>s from the source repository to the destination repository (respecting --bup-dir and BUP_DIR), according to the specified METHOD, which may be one of --ff, --ff:, --append, --append:, --pick, --pick:, --force-pick, --force-pick:, --new-tag, --new-tag:, --replace, --replace:, or --unnamed. See the EXAMPLES below for a quick introduction.</p>
<p>The <i>ref</i> is the source repository reference of the object to be fetched, and the <i>dest</i> is the optional destination reference. A <i>dest</i> may only be specified for a METHOD whose name ends in a colon. For example:</p>
<dl> 
 
<dd> <pre>bup get -s /source/repo --ff foo
bup get -s /source/repo --ff: foo/latest bar
bup get -s /source/repo --pick: foo/2010-10-10-101010 .tag/bar
    </pre> </dd>
</dl>
<p>As a special case, if <i>ref</i> names the “latest” save symlink, then bup will act exactly as if the save that “latest” points to had been specified, rather than the “latest” symlink itself, so bup get foo/latest will actually be interpreted as something like bup get foo/2013-01-01-030405.</p>
<p>In some situations bup get will evaluate a branch operation according to whether or not it will be a “fast-forward” (which requires that any existing destination branch be an ancestor of the source).</p>
<p>An existing destination tag can only be overwritten by a --replace or --force-pick.</p>
<p>When a new commit is created (i.e. via --append, --pick, etc.), it will have the same author, author date, and message as the original, but a committer and committer date corresponding to the current user and time.</p>
<p>If requested by the appropriate options, bup will print the commit, tree, or tag hash for each destination reference updated. When relevant, the tree hash will be printed before the commit hash.</p>
<p>Local <i>ref</i>s can be pushed to a remote repository with the --remote option, and remote <i>ref</i>s can be pulled into a local repository via “bup on HOST get ...”. See bup-on(1) and the EXAMPLES below for further information.</p>
<p>WARNING: This is one of the few bup commands that can modify your archives in intentionally destructive ways. Though if an attempt to join or restore the data you still care about succeeds after you’ve run this command, then that’s a fairly encouraging sign that it worked correctly. (The dev/compare-trees command in the source tree can be used to help test before/after results.)</p> <h2>METHODS</h2>
<dl> 
<dt>--ff <i>ref</i>, --ff: <i>ref</i> <i>dest</i></dt> 
<dd>fast-forward <i>dest</i> to match <i>ref</i>. If <i>dest</i> is not specified and <i>ref</i> names a save, set <i>dest</i> to the save’s branch. If <i>dest</i> is not specified and <i>ref</i> names a branch or a tag, use the same name for <i>dest</i>.</dd> 
<dt>--append <i>ref</i>, --append: <i>ref</i> <i>dest</i></dt> 
<dd>append all of the commits represented by <i>ref</i> to <i>dest</i> as new commits. If <i>ref</i> names a directory/tree, append a new commit for that tree. If <i>dest</i> is not specified and <i>ref</i> names a save or branch, set <i>dest</i> to the <i>ref</i> branch name. If <i>dest</i> is not specified and <i>ref</i> names a tag, use the same name for <i>dest</i>.</dd> 
<dt>--pick <i>ref</i>, --pick: <i>ref</i> <i>dest</i></dt> 
<dd>append the single commit named by <i>ref</i> to <i>dest</i> as a new commit. If <i>dest</i> is not specified and <i>ref</i> names a save, set <i>dest</i> to the <i>ref</i> branch name. If <i>dest</i> is not specified and <i>ref</i> names a tag, use the same name for <i>dest</i>.</dd> 
<dt>--force-pick <i>ref</i>, --force-pick: <i>ref</i> <i>dest</i></dt> 
<dd>do the same thing as --pick, but don’t refuse to overwrite an existing tag, and if the tag refers to a commit, make it the parent of <i>ref</i>.</dd> 
<dt>--new-tag <i>ref</i>, --new-tag: <i>ref</i> <i>dest</i></dt> 
<dd>create a <i>dest</i> tag for <i>ref</i>, but refuse to overwrite an existing tag. If <i>dest</i> is not specified and <i>ref</i> names a tag, use the same name for <i>dest</i>.</dd> 
<dt>--replace <i>ref</i>, --replace: <i>ref</i> <i>dest</i></dt> 
<dd>clobber <i>dest</i> with <i>ref</i>, overwriting any existing tag, or replacing any existing branch. If <i>dest</i> is not specified and <i>ref</i> names a branch or tag, use the same name for <i>dest</i>.</dd> 
<dt>--unnamed <i>ref</i></dt> 
<dd>copy <i>ref</i> into the destination repository, without any name, leaving a potentially dangling reference until/unless the object named by <i>ref</i> is referred to some other way (cf. bup tag).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-s, --source=<i>path</i></dt> 
<dd>use <i>path</i> as the source repository, instead of the default.</dd> 
<dt>-r, --remote=<i>host</i>:<i>path</i></dt> 
<dd>store the indicated items on the given remote server. If <i>path</i> is omitted, uses the default path on the remote server (you still need to include the `:'). The connection to the remote server is made with SSH. If you’d like to specify which port, user or private key to use for the SSH connection, we recommend you use the ~/.ssh/config file.</dd> 
<dt>-c, --print-commits</dt> 
<dd>for each updated branch, print the new git commit id.</dd> 
<dt>-t, --print-trees</dt> 
<dd>for each updated branch, print the new git tree id of the filesystem root.</dd> 
<dt>--print-tags</dt> 
<dd>for each updated tag, print the new git id.</dd> 
<dt>-v, --verbose</dt> 
<dd>increase verbosity (can be used more than once). With -v, print the name of every item fetched, with -vv add directory names, and with -vvv add every filename.</dd> 
<dt>--bwlimit=<i>bytes/sec</i></dt> 
<dd>don’t transmit more than <i>bytes/sec</i> bytes per second to the server. This can help avoid sucking up all your network bandwidth. Use a suffix like k, M, or G to specify multiples of 1024, 1024*1024, 1024*1024*1024 respectively.</dd> 
<dt>-<i>#</i>, --compress=<i>#</i></dt> 
<dd>set the compression level to # (a value from 0-9, where 9 is the highest and 0 is no compression). The default is 1 (fast, loose compression)</dd> 
<dt>--ignore-missing</dt> 
<dd>ignore missing objects encountered during a transfer. Currently only supported by --unnamed, and potentially <i>dangerous</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre># Update or copy the archives branch in src-repo to the local repository.
$ bup get -s src-repo --ff archives
# Append a particular archives save to the pruned-archives branch.
$ bup get -s src-repo --pick: archives/2013-01-01-030405 pruned-archives
# Update or copy the archives branch on remotehost to the local
# repository.
$ bup on remotehost get --ff archives
# Update or copy the local branch archives to remotehost.
$ bup get -r remotehost: --ff archives
# Update or copy the archives branch in src-repo to remotehost.
$ bup get -s src-repo -r remotehost: --ff archives
# Update the archives-2 branch on remotehost to match archives.
# If archives-2 exists and is not an ancestor of archives, bup
# will refuse.
$ bup get -r remotehost: --ff: archives archives-2
# Replace the contents of branch y with those of x.
$ bup get --replace: x y
# Copy the latest local save from the archives branch to the
# remote tag foo.
$ bup get -r remotehost: --pick: archives/latest .tag/foo
# Or if foo already exists:
$ bup get -r remotehost: --force-pick: archives/latest .tag/foo
# Append foo (from above) to the local other-archives branch.
$ bup on remotehost get --append: .tag/foo other-archives
# Append only the /home directory from archives/latest to only-home.
$ bup get -s &quot;$BUP_DIR&quot; --append: archives/latest/home only-home
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>bup-on(1), bup-tag(1), <a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)</p> <h2>BUP</h2>
<p>Part of the bup(1) suite.</p> <h2>AUTHORS</h2>
<p>Rob Browning <a href="mailto:rlb@defaultvalue.org">rlb@defaultvalue.org</a>.</p>
