---
title: "containerignore(5)"
name: "containerignore"
section: "5"
letter: "c"
url: "/docs/linux/man/5-containerignore/"
description: ".containerignore(.dockerignore) – files to ignore buildah or podman build context directory"
---

<p>.containerignore(.dockerignore) – files to ignore buildah or podman build context directory</p>

 <h2>INTRODUCTION</h2>
<p>Before container engines build an image, they look for a file named <b>.containerignore</b> or <b>.dockerignore</b> in the root context directory. If one of these file exists, the CLI modifies the context to exclude files and directories that match patterns specified in the file. This avoids adding them to images using the ADD or COPY instruction.</p>

<p>The CLI interprets the <b>.containerignore</b> or <b>.dockerignore</b> file as a newline-separated list of patterns similar to the file globs of Unix shells. For the purposes of matching, the root of the context is considered to be both the working and the root directory. For example, the patterns <b>/foo/bar</b> and <b>foo/bar</b> both exclude a file or directory named bar in the foo subdirectory of PATH or in the root of the git repository located at URL. Neither excludes anything else.</p>

<p>If a line in <b>.containerignore</b> or <b>.dockerignore</b> file starts with <b>#</b> in column 1, then this line is considered as a comment and is ignored before interpreted by the CLI.</p>

 <h2>EXAMPLES</h2>
<p>Here is an example <b>.containerignore</b> file:</p>

<pre># comment
*/temp*
*/*/temp*
temp?
</pre>

<p>This file causes the following build behavior: Rule 	Behavior</p>

<pre># comment 	Ignored.
*/temp* 	Exclude files and directories whose names start with temp in any immediate subdirectory of the root.
For example, the plain file /somedir/temporary.txt is excluded, as is the directory /somedir/temp.
*/*/temp* 	Exclude files and directories starting with temp from any subdirectory that is two levels below the
root. For example, /somedir/subdir/temporary.txt is excluded.
temp? 	Exclude files and directories in the root directory whose names are a one-character extension of temp. For example, /tempa and /tempb are excluded.
</pre>

<p>Matching is done using the golang <b>path/filepath</b> package.</p>

<p>Match rules: <br/> * A preprocessing step removes leading and trailing whitespace and eliminates <br/> . and .. elements using the golang <b>path/filepath</b> package. <br/> * Lines that are blank after preprocessing are ignored.</p>

<p>Beyond the <b>filepath.Match</b> rules, Docker also supports a special wildcard string <b>**</b> that matches any number of directories (including zero). For example, <b>**/*.go</b> will exclude all files that end with <b>.go</b> that are found in all directories, including the root of the build context.</p>

<p>Lines starting with <b>!</b> (exclamation mark) can be used to make exceptions to exclusions. The following is an example .containerignore file that uses this mechanism:</p>

<pre>*.md
!README.md
</pre>

<p>All markdown files except README.md are excluded from the context.</p>

<p>The placement of <b>!</b> exception rules influences the behavior: the last line of the <b>.containerignore</b> that matches a particular file determines whether it is included or excluded. Consider the following example:</p>

<pre>*.md
!README*.md
README-secret.md
</pre>

<p>No markdown files are included in the context except README files other than README-secret.md.</p>

<p>Now consider this example:</p>

<pre>*.md
README-secret.md
!README*.md
</pre>

<p>All of the README files are included. The middle line has no effect because <b>!README*.md</b> matches <b>README-secret.md</b> and comes last.</p>

<p>You can even use the .containerignore file to exclude the <b>Containerfile</b> or <b>Dockerfile</b> and <b>.containerignore</b> files. These files are still sent to the daemon because it needs them to do its job. But the <b>ADD</b> and <b>COPY</b> instructions do not copy them to the image.</p>

<p>Finally, you may want to specify which files to include in the context, rather than which to exclude. To achieve this, specify <b>*</b> as the first pattern, followed by one or more <b>!</b> exception patterns.</p>
 <h2>SEE ALSO</h2>
<p>buildah-build(1), podman-build(1), <a href="/docs/linux/man/1-docker-build/">docker-build</a>(1)</p>

 <h2>HISTORY</h2>
<p>*Sep 2021, Compiled by Dan Walsh (dwalsh at redhat dot com) based on docker.com .dockerignore documentation.</p>
