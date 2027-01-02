---
title: "gbp-tag(1)"
name: "gbp-tag"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gbp-tag/"
description: "gbp-tag – Tag a Debian release in a Git repository"
---

<p>gbp-tag – Tag a Debian release in a Git repository</p> <h2>SYNOPSIS</h2>
<pre><code>gbp tag
[--version] [--help] [--verbose] [--color=[auto|on|off]] [--color-scheme= COLOR_SCHEME] [--ignore-branch] [--[no-]ignore-new] [--[no-]sign-tags] [--keyid= GPG-KEYID] [--debian-branch= BRANCH_NAME] [--debian-tag= tag-format] [--debian-tag-msg= tag-msg-format] [--posttag= COMMAND] [--retag]</code></pre><h2>DESCRIPTION</h2>
<p><b>gbp tag</b> tags the current head commit appropriately. It will in order:</p>
<dl> 
<dt>•</dt> 
<dd>Verify that it is being executed from the Debian branch.</dd> 
<dt>•</dt> 
<dd>Verify that the repository doesn't contain any uncommitted source changes.</dd> 
<dt>•</dt> 
<dd>Create a git tag using the information from <i>debian/changelog</i>.</dd> 
<dt>•</dt> 
<dd>(Optionally) call a post tag hook.</dd>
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
<dt><b>--posttag=</b><i>COMMAND</i></dt> 
<dd>Execute <i>COMMAND</i> after creating the tag. <p>Exported environment variables are: <b>GBP_TAG</b> (the name of the generated tag), <b>GBP_BRANCH</b> (the branch the package was built from) and <b>GBP_SHA1</b> (the sha1 of the commit the tag was created at).</p> </dd> 
<dt><b>--[no-]sign-tags</b></dt> 
<dd>GPG sign all created tags.</dd> 
<dt><b>--keyid=</b><i>GPG-KEYID</i></dt> 
<dd>Use this keyid for gpg signing tags.</dd> 
<dt><b>--debian-tag=</b><i>TAG-FORMAT</i></dt> 
<dd>Use this tag format when tagging Debian versions, default is <i>debian/%(version)s</i>.</dd> 
<dt><b>--debian-tag-msg=</b><i>tag-msg-format</i></dt> 
<dd>Use this tag message format when signing Debian versions, default is <i>%(pkg)s Debian release %(version)s</i></dd> 
<dt><b>--retag</b></dt> 
<dd>Don't fail tag operations if a tag with the same version already exists. This is a command line only option that cannot be specified via <i>gbp.conf</i>.</dd> 
<dt><b>--debian-branch</b>=<i>BRANCH_NAME</i></dt> 
<dd>If you're not on this branch when invoking <b>gbp tag</b> it will fail. Default is <i>master</i>. This is done to make sure you don't accidentally tag on the wrong branch. Not being on this branch will be ignored when using <b>--ignore-branch</b>.</dd> 
<dt><b>--ignore-branch</b></dt> 
<dd>Don't check if the current branch matches <i>DEBIAN-BRANCH</i>.</dd> 
<dt><b>--[no-]ignore-new</b></dt> 
<dd>Don't abort if there are uncommitted changes in the source tree or the current branch doesn't match the <i>DEBIAN-BRANCH</i>.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Create a tag with the current defaults</p>

<pre>      <b>gbp tag</b>
    </pre>
<p>Create using a more upstreamish tag format:</p>

<pre>      <b>gbp tag</b> --debian-tag='v%(version)s'
    </pre> <h2>CONFIGURATION FILES</h2>
<p>Several <i>gbp.conf</i> files are parsed to set defaults for the above command-line arguments. See the <b>gbp.conf</b>(5) manpage for details.</p> <h2>SEE ALSO</h2>
<p><b>gbp-buildpackage</b>(1), <b>gbp-push</b>(1), <b>gbp.conf</b>(5),</p> <h2>AUTHOR</h2>
<p>Guido Günther &lt;agx@sigxcpu.org&gt;</p>
