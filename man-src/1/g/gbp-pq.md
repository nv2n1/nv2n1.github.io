---
title: "gbp-pq(1)"
name: "gbp-pq"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-pq/"
description: "gbp-pq – Manage debian/patches in Git without any need for GNU Quilt"
---

<p>gbp-pq – Manage debian/patches in Git without any need for GNU Quilt</p> <h2>SYNOPSIS</h2>
<pre><code>gbp pq
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--[no-]patch-numbers] [--patch-num-format= format] [--[no-]renumber] [--[no-]find-copies] [--topic= topic] [--time-machine= num] [--[no-]drop] [--abbrev= num] [--force] [--commit] [--meta-closes=bug-close-tags] [--meta-closes-bugnum=bug-number-format] [--pq-from= [DEBIAN|TAG]] [--upstream-tag= tag-format] [--[no-]ignore-new] drop | export | import | rebase | switch</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp pq</b> helps one to manage quilt patches in Debian packages that are maintained with <b>gbp</b>. This is especially useful with packages using the 3.0 (quilt) source format. With <b>gbp pq</b>, you can maintain the quilt patches that should be applied to a package on a separate branch called patch-queue branch. So if your Debian package lives on <i>master</i>, the associated patch-queue branch will be called <i>patch-queue/master</i>.</p>
<p>See <br/> ⟨https://honk.sigxcpu.org/projects/git-buildpackage/manual-html/gbp.patches.html⟩ for example workflows.</p> <h2>ACTIONS</h2>
<dl> 
<dt><b>import</b></dt> 
<dd>Create a patch queue branch from quilt patches in debian/patches/ that are listed in debian/patches/series. The patches must apply without fuzz.</dd> 
<dt><b>export</b></dt> 
<dd>Export the patches on the patch-queue branch associated to the current branch into a quilt patch series in debian/patches/ and update the series file.</dd> 
<dt><b>rebase</b></dt> 
<dd>Switch to the patch-queue branch associated to the current branch and rebase it against the current branch.</dd> 
<dt><b>drop</b></dt> 
<dd>Drop (delete) the patch queue associated to the current branch. So if you're on branch <i>foo</i>, this would drop branch <i>patch-queue/foo</i>.</dd> 
<dt><b>apply</b></dt> 
<dd>Add a single patch to the patch-queue similar to using <b>git-am</b>. Use <b>--topic</b> if you want the patch to appear in a separate subdir when exporting the patch queue using <b>export</b>. This can be used to separate upstream patches from Debian specific patches.</dd> 
<dt><b>switch</b></dt> 
<dd>Switch to the patch-queue branch if on the base branch and switch to base branch if on patch-queue branch.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version of the program, i.e. version of the git-buildpackage suite</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose execution</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--color=</b>[auto|on|off]</dt> 
<dd>Whether to use colored output.</dd> 
<dt><b>--color-scheme=</b><i>COLOR_SCHEME</i></dt> 
<dd>Colors to use in output (when color is enabled). The format for COLOR_SCHEME is '&lt;debug&gt;:&lt;info&gt;:&lt;warning&gt;:&lt;error&gt;'. Numerical values and color names are accepted, empty fields imply the default color. For example, <b>--git-color-scheme=</b>'cyan:34::' would show debug messages in cyan, info messages in blue and other messages in default (i.e. warning and error messages in red).</dd> 
<dt><b>--[no-]patch-numbers</b></dt> 
<dd>Whether or not the patch files should be prefixed with a number. The default is to export patches with patch numbers. Note, however, that this normally affects patches whose names are automatically generated, and has no effect on exporting patches which have a <b>Gbp-Pq: Name</b> tag, since the name specified is preserved unless the <b>--renumber</b> option is used.</dd> 
<dt><b>--patch-num-format=</b><i>format</i></dt> 
<dd>The format specifier for patch number prefixes. The default format is '%04d-'.</dd> 
<dt><b>--[no-]renumber</b></dt> 
<dd>Whether or not to renumber patches exported from the patch queue, instead of preserving numbers specified in <b>Gbp-Pq: Name</b> tags. The default is not to renumber patches. Useful when patches need to be renamed for the sake of uniformity. For example, using <b>--renumber</b> with <b>--no-patch-num</b> will strip all numeric prefixes from exported patches.</dd> 
<dt><b>--[no-]find-copies</b></dt> 
<dd>Whether to use copy detection when generating patches.</dd> 
<dt><b>--topic=</b><i>topic</i></dt> 
<dd>Topic to use when importing a single patch</dd> 
<dt><b>--time-machine=</b><i>NUM</i></dt> 
<dd>When importing a patch queue fails, go back commit-by-commit on the current branch to check if the patch-queue applies there. Do this at most <i>NUM</i> times. This can be useful if the patch-queue doesn't apply to the current branch HEAD anymore, e.g. after importing a new upstream version.</dd> 
<dt><b>--[no-]drop</b></dt> 
<dd>Whether to automatically drop (delete) the patch queue branch after a successful export</dd> 
<dt><b>--abbrev=</b><i>NUM</i></dt> 
<dd>When exporting a patch queue abbreviate commit, instead of showing the full 40-byte hexadecimal object name in header lines, show only a partial prefix of length <i>NUM</i>. This is useful when existing patches were not generated by <b>gbp pq</b>.</dd> 
<dt><b>--force</b></dt> 
<dd>In case of <b>import</b>, import even if the patch-queue branch already exists and overwrite its content with <i>debian/patches</i>.</dd> 
<dt><b>--commit</b></dt> 
<dd>In case of <b>export</b>, commit <i>debian/patches</i>the changes to Git after exporting the patches.</dd> 
<dt><b>--meta-closes=</b><i>bug-close-tags</i></dt> 
<dd>What meta tags to look for to generate a commit message when using <b>export</b> <b>--commit</b>. The default is 'Closes|LP' to support Debian and Launchpad.</dd> 
<dt><b>--meta-closes-bugnum=</b><i>bug-number-format</i></dt> 
<dd>What regular expression should be used to parse out the bug number when using <b>export</b> <b>--commit</b>. The default is '(?:bug|issue)?\#?\s?\d+'. See <b>gbp-dch</b>(1) for details.</dd> 
<dt><b>--pq-from=</b><i>[DEBIAN|TAG]</i></dt> 
<dd>How to find the starting point for the patch queue base. The options are DEBIAN, that will use the Debian branch as the base for the patch queue branch, and TAG, that will use the corresponding upstream tag as a base for the patch queue branch. <p>This is only needed if your upstream branch is not merged in the Debian branch. The default is <i>DEBIAN</i>.</p> </dd> 
<dt><b>--upstream-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when looking for tags of upstream versions, default is <i>upstream/%(version)s</i>.</dd> 
<dt><b>--[no-]ignore-new</b></dt> 
<dd>Don't abort if there are uncommitted changes in the source tree or the current branch doesn't match the <i>DEBIAN-BRANCH</i>.</dd>
</dl> <h2>TAGS</h2>
<p>When exporting patches from a patch-queue branch, <b>gbp pq</b> will look at the patch header for special tags it recognizes. All tags need to start at the first column and require at least one whitespace after the colon.</p>
<dl> 
<dt><b>Gbp-Pq: Ignore</b></dt> 
<dd>Ignores the commit, no patch is generated out of it.</dd> 
<dt><b>Gbp-Pq: Name</b> <i>name</i></dt> 
<dd>The name to use for the patch when running  <pre><b>gbp pq</b> export</pre> <p>If unset, it will be formatted like <b>git am</b> would format it.</p> </dd> 
<dt><b>Gbp-Pq: Topic</b> <i>topic</i></dt> 
<dd>Moves the patch into a subdir called <i>topic</i> when running  <pre><b>gbp pq</b> export</pre> <p>This allows for some structure below <i>debian/patches</i>.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a temporary branches-applied branch from files currently in <i>debian/patches/*</i>, and switch to it so that one can easily modify the files directly and manage the metadata as git commits modify the files with git commands (thus avoiding quilt) and manage the metadata as git commits:</p>

<pre>      gbp pq switch --force</pre>
<p>Re-create the contents of <i>debian/patches/*</i> using the commits on the patches-applied branch, commit it on the actual Debian packaging branch, and delete the temporary patches-applied branch::</p>

<pre>      gbp pq export --drop --commit</pre> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b><a href="/docs/linux/man/1-dpkg-source/">dpkg-source</a></b>(1), <b><a href="/docs/linux/man/1-quilt/">quilt</a></b>(1), <b>gbp.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
