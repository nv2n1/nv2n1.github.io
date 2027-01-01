---
title: "hub-release(1)"
name: "hub-release"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-release/"
description: "hub-release – Manage GitHub Releases for the current repository."
---

<p>hub-release – Manage GitHub Releases for the current repository.</p> <h2>SYNOPSIS</h2>
<pre><code>hub release [--include-drafts] [--exclude-prereleases] [-L LIMIT] [-f FORMAT]
hub release show [-f FORMAT] TAG
hub release create [-dpoc] [-a FILE] [-m MESSAGE|-F FILE] [-t TARGET] TAG
hub release edit [options] TAG
hub release download TAG [-i PATTERN]
hub release delete TAG</code></pre><h2>COMMANDS</h2>
<p>With no arguments, shows a list of existing releases.</p>
<p><i>show</i></p>
<p>Show GitHub release notes for <i>TAG</i>.</p><p>With <b>--show-downloads</b>, include the &quot;Downloads&quot; section.</p> <p><i>create</i></p>
<p>Create a GitHub release for the specified <i>TAG</i> name. If git tag <i>TAG</i> does not exist, it will be created at <i>TARGET</i> (default: current branch).</p>
<p><i>edit</i></p>
<p>Edit the GitHub release for the specified <i>TAG</i> name. Accepts the same options as <i>create</i> command. Publish a draft with <b>--draft=false</b>.</p><p>Without <b>--message</b> or <b>--file</b>, a text editor will open pre-populated with the current release title and body. To re-use existing title and body unchanged, pass <b>-m &quot;&quot;</b>.</p> <p><i>download</i></p>
<p>Download the assets attached to release for the specified <i>TAG</i>.</p>
<p><i>delete</i></p>
<p>Delete the release and associated assets for the specified <i>TAG</i>. Note that this does <b>not</b> remove the git tag <i>TAG</i>.</p> <h2>OPTIONS</h2>
<p>-d, --include-drafts</p>
<p>List drafts together with published releases.</p>
<p>-p, --exclude-prereleases</p>
<p>Exclude prereleases from the list.</p>
<p>-L, --limit</p>
<p>Display only the first <i>LIMIT</i> releases.</p>
<p>-d, --draft</p>
<p>Create a draft release.</p>
<p>-p, --prerelease</p>
<p>Create a pre-release.</p>
<p>-a, --attach <i>FILE</i></p>
<p>Attach a file as an asset for this release.</p><p>If <i>FILE</i> is in the &quot;<i>filename</i>#<i>text</i>&quot; format, the text after the &quot;#&quot; character is taken as asset label.</p> <p>-m, --message <i>MESSAGE</i></p>
<p>The text up to the first blank line in <i>MESSAGE</i> is treated as the release title, and the rest is used as release description in Markdown format.</p><p>When multiple <b>--message</b> are passed, their values are concatenated with a blank line in-between.</p>
<p>When neither <b>--message</b> nor <b>--file</b> were supplied to <b>release create</b>, a text editor will open to author the title and description in.</p> <p>-F, --file <i>FILE</i></p>
<p>Read the release title and description from <i>FILE</i>. Pass &quot;-&quot; to read from standard input instead. See <b>--message</b> for the formatting rules.</p>
<p>-e, --edit</p>
<p>Open the release title and description in a text editor before submitting. This can be used in combination with <b>--message</b> or <b>--file</b>.</p>
<p>-o, --browse</p>
<p>Open the new release in a web browser.</p>
<p>-c, --copy</p>
<p>Put the URL of the new release to clipboard instead of printing it.</p>
<p>-t, --commitish <i>TARGET</i></p>
<p>A commit SHA or branch name to attach the release to, only used if <i>TAG</i> does not already exist (default: main branch).</p>
<p>-i, --include <i>PATTERN</i></p>
<p>Filter the files in the release to those that match the glob <i>PATTERN</i>.</p>
<p>-f, --format <i>FORMAT</i></p>
<p>Pretty print releases using <i>FORMAT</i> (default: &quot;%T%n&quot;). See the &quot;PRETTY FORMATS&quot; section of <a href="/docs/linux/man/1-git-log/">git-log</a>(1) for some additional details on how placeholders are used in format. The available placeholders for issues are:</p><p>%U: the URL of this release</p>
<p>%uT: tarball URL</p>
<p>%uZ: zipball URL</p>
<p>%uA: asset upload URL</p>
<p>%S: state (i.e. &quot;draft&quot;, &quot;pre-release&quot;)</p>
<p>%sC: set color to yellow or red, depending on state</p>
<p>%t: release name</p>
<p>%T: release tag</p>
<p>%b: body</p>
<p>%as: the list of assets attached to this release</p>
<p>%cD: created date-only (no time of day)</p>
<p>%cr: created date, relative</p>
<p>%ct: created date, UNIX timestamp</p>
<p>%cI: created date, ISO 8601 format</p>
<p>%pD: published date-only (no time of day)</p>
<p>%pr: published date, relative</p>
<p>%pt: published date, UNIX timestamp</p>
<p>%pI: published date, ISO 8601 format</p>
<p>%n: newline</p>
<p>%%: a literal %</p> <p>--color[=<i>WHEN</i>]</p>
<p>Enable colored output even if stdout is not a terminal. <i>WHEN</i> can be one of &quot;always&quot; (default for <b>--color</b>), &quot;never&quot;, or &quot;auto&quot; (default).</p>
<p><i>TAG</i></p>
<p>The git tag name for this release.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-hub/">hub</a>(1), <a href="/docs/linux/man/1-git-tag/">git-tag</a>(1)</p>
