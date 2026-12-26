---

title: "git-release(1)"
name: "git-release"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-release/"
description: "git-release – Commit, tag and push changes to the repository"
---

<p><b>git-release</b> - Commit, tag and push changes to the repository</p>  <h2>DESCRIPTION</h2>
<p>Commits changes with message &quot;Release &lt;tagname&gt;&quot; or custom commit information, tags with the given &lt;tagname&gt; and pushes the branch / tags.</p>
<p>This command always creates a release commit, which could be empty if nothing changed. It works like <b>git merge --no-ff</b>. If you don't like the behavior, you could add <b>--no-empty-commit</b> to skip it.</p>
<p>Optionally it generates a changelog (see git-changelog) and a remote can be defined. The order of first -c or -r does not matter.</p>
<p>If <b>.git/hooks/pre-release</b> or <b>.git/hooks/post-release</b> exist, they will be triggered with <b>tagname</b> and extra hook arguments before/after the release.</p> <h2>OPTIONS</h2>
<p>--semver &lt;name&gt;</p>
<p>If the latest tag in your repo matches the semver format requirement, you could increase part of it as the new release tag with this option. The name must be one of the <b>major</b>, <b>minor</b>, <b>patch</b>. For example, assumed the latest tag is <b>4.4.0</b>, with <b>git release --semver minor</b> you will make a new release with tag <b>4.5.0</b>. Use <b>--prefix</b> if tag has a character before semver.</p>
<p>&lt;tagname&gt;</p>
<p>The name of the newly created tag. Also used in tag comment.</p>
<p>--prefix &lt;tag prefix&gt;</p>
<p>Use a prefix with a semver tag. <b>git release --semver minor --prefix r</b> would increment the latest tag r4.4.0 to r4.5.0. This prefix can be any length, without spaces.</p>
<p>-r &lt;remote&gt;</p>
<p>The &quot;remote&quot; repository that is destination of a push operation: it is passed to git push.</p>
<p>-m &lt;commit info&gt;</p>
<p>use the custom commit information instead of the default message &quot;Release &lt;tagname&gt;&quot; .</p>
<p>--no-empty-commit</p>
<p>Avoid creating empty commit if nothing could be committed.</p>
<p>-c</p>
<p>Generates or populates the changelog with all commit message since the last tag. For more info see git-changelog..</p>
<p>-s</p>
<p>Create a signed and annotated tag.</p>
<p>-u &lt;key-id&gt;</p>
<p>Create a tag, annotated and signed with the given key.</p>
<p>[--] hook arguments...</p>
<p>The arguments listed after &quot;--&quot; separator will be passed to pre/post-release hook following the <b>tagname</b>.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>•</dt> 
<dd>Release commit with the given &lt;tagname&gt;.</dd>
<dd>$ git release 0.1.0</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Release commit with the given &lt;tagname&gt; and custom commit message.</dd>
<dd>$ git release 0.1.0 -m &quot;+ powerful feature added.&quot;</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Release commit with the given &lt;tagname&gt; and push to specific remote.</dd>
<dd>$ git release 0.1.0 -r github</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Release commit with the given &lt;tagname&gt; and populate changelog.</dd>
<dd>$ git release 0.1.0 -c</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Release commit with the given &lt;tagname&gt;, populate changelog, and push to specific remote.</dd>
<dd>$ git release 0.1.0 -r github -c</dd></dl>
<dl> 
<dt>•</dt> 
<dd>Release commit with the given &lt;tagname&gt;, pass &lt;tagname&gt; and extra argument to release hook, populate changelog, and push to specific remote.</dd>
<dd>$ git release 0.1.0 -r github -c -- --signature-required</dd></dl> <h2>AUTHOR</h2>
<p>Written by Tj Holowaychuk &lt;<i>tj@vision-media.ca</i>&gt; Extended by David Hartmann &lt;<i>dh@tsl.io</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
