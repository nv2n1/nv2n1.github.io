---
title: "gcli-releases(1)"
name: "gcli-releases"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gcli-releases/"
description: "gcli releases – manage releases on git forges"
---

<p><code>gcli releases</code> – manage releases on git forges</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gcli releases</code></td> <td>[<var>forge-path</var>] [<code>-sl</code>] [<code>-n</code> <var>n</var>] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>]</td> </tr>
</table><table> <tr> <td><code>gcli releases</code></td> <td>[<var>forge-path</var>] <code>create</code> <code>-t</code> <var>tagname</var> [<code>-n</code> <var>name</var>] [<code>-c</code> <var>commitish</var>] [<code>-a</code> asset] [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<code>-d</code>] [<code>-p</code>] [<code>-T</code> template-file.md]</td> </tr>
</table><table> <tr> <td><code>gcli releases</code></td> <td>[<var>forge-path</var>] <code>delete</code> [<code>-o</code> <var>owner</var> <code>-r</code> <var>repo</var>] [<code>-y</code>] <var>release-id</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Use <code>gcli releases</code> to list, create or delete releases for repositories on <a href="/docs/linux/man/1-git/">git</a>(1) forges such as GitLab, Gitea or GitHub. Without a subcommand specified, <code>gcli releases</code> will list releases in the given or auto-detected repository. If you are the owner of that repo, you will also see draft releases. You will not see those if you are not the owner of that particular repository.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-s</code>, <code>--sorted</code></dt> 
<dd>Reverse the output such that most recent items appear at the bottom.</dd> 
<dt><code>-l</code>, <code>--long</code></dt> 
<dd>Print a long list instead of a short table.</dd> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>List releases in the repo of the given owner. This option can only be used in combination with <code>-r</code>.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>List releases in the given repo. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-n</code>, <code>--count</code> <var>n</var></dt> 
<dd>Fetch at least <var>n</var> releases. Setting <var>n</var> to -1 will fetch all releases. Default: 30. Note that on repositories with many releases fetching all releases can take a considerable amount of time and may result in rate limiting by the GitHub API.</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt><code>create</code></dt> 
<dd>Create a new release on the given or auto-detected repository. The editor will come up and ask you to enter a message for the release. <p>The following flags can be specified:</p> <dl> 
<dt><code>-t</code>, <code>--tag</code> <var>tagname</var></dt> 
<dd>Specify a tag to be used or to be created for the release. This option is mandatory. See <code>-c</code> for how to specify from what the tag should be created.</dd> 
<dt><code>-n</code>, <code>--name</code> <var>name</var></dt> 
<dd>Name of the release.</dd> 
<dt><code>-c</code>, <code>--commitish</code> <var>commitish</var></dt> 
<dd>When a new tag is to be created, this specifies what the tag is based on. It can be either a branch or a commit hash. Unused if the tag already exists. Otherwise this defaults to the default branch from <a href="/docs/linux/man/1-git/">git</a>(1).</dd> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Operate on the repository of the specified owner. This option can only be used in combination with <code>-r</code>. Use this if you want to e.g. create the release in an organisation and not your own account.</dd> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Create the release in the given repository. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-a</code>, <code>--asset</code> asset</dt> 
<dd>Attach the given asset to the release. It will be uploaded to GitHub and be made available for download. You can specify this option multiple times to attach more than one asset to the release.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation before creating the release. Assume yes.</dd> 
<dt><code>-d</code>, <code>--draft</code></dt> 
<dd>Mark this release as a draft.</dd> 
<dt><code>-p</code>, <code>--prerelease</code></dt> 
<dd>Mark this release as a prerelease.</dd> 
<dt><code>-T</code>, <code>--template</code> template-file.md</dt> 
<dd>Use the provided template-file.md as a template for the release message. Unless <code>-y</code> has been specified, an editor will be opened to edit a copy of this file. Using this option together with <code>-y</code> allows for completely automated creation of releases.</dd> </dl> </dd> 
<dt><code>delete</code></dt> 
<dd>Delete a release. <p>The following options can be specified:</p> <dl> 
<dt><code>-r</code>, <code>--repo</code> <var>repo</var></dt> 
<dd>Delete the release in the given repository. This option can only be used in combination with <code>-o</code>.</dd> 
<dt><code>-o</code>, <code>--owner</code> <var>owner</var></dt> 
<dd>Delete the release in the repository of the given owner. This option can only be used in combination with <code>-r</code>. Use this if you want to delete a release in a given organisation and not your own account.</dd> 
<dt><code>-y</code>, <code>--yes</code></dt> 
<dd>Do not ask for confirmation before deleting the repository. Assume yes.</dd> </dl> </dd>
</dl> <h2>EXAMPLES</h2>
<p>Delete release with ID 54656866 in herrhotzenplotz/gcli-playground without asking for confirmation:</p> <pre>$ gcli releases delete --owner herrhotzenplotz \
  --repo gcli-playground --yes 54656866</pre> <p>Create a new release named Foobar in herrhotzenplotz/gcli-playground. Create a new tag called banana based on the commit with the hash 0fed3c9 and upload foobar.tar.xz, barfoo.tar.gz and CHANGELOG as assets to the release.</p> <pre>$ gcli releases create --owner herrhotzenplotz \
  --repo gcli-playground --tag banana --name Foobar \
  --commitish 0fed3c9 --asset foobar.tar.xz \
  --asset barfoo.tar.gz --asset CHANGELOG</pre> <p>Create a release called “v2.8.0” from a pre-existing tag. Read the release notes from the file relnotes.md and do not ask for confirmation.</p> <pre>$ gcli releases create --tag v2.8.0 --name 'Version 2.8.0' \
  --commitish v2.8.0 --template relnotes.md --yes</pre> <p>List releases in herrhotzenplotz/gcli on GitHub using the forge path shorthand:</p> <pre>$ gcli releases gh:herrhotzenplotz/gcli</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git/">git</a>(1), gcli(1)</p> <h2>AUTHORS</h2>
<p>Nico Sonack aka. herrhotzenplotz &lt;<a href="mailto:nsonack@herrhotzenplotz.de">nsonack@herrhotzenplotz.de</a>&gt; and contributors.</p> <h2>BUGS</h2>
<p>Currently uploading release assets to GitLab doesn't work. Prereleases and draft releases are unsupported by GitLab. Using those flags in a GitLab forge type remote will produce warnings but still create the release.</p>
<p>Please report bugs via E-Mail to <a href="mailto:https://lists.sr.ht/~herrhotzenplotz/gcli-discuss">https://lists.sr.ht/~herrhotzenplotz/gcli-discuss</a>.</p>
<p>Alternatively you can report them on any of the forges linked at <a href="https://sr.ht/~herrhotzenplotz/gcli">https://sr.ht/~herrhotzenplotz/gcli</a>. However, the preferred and quickest method is to use the mailing list.</p>
