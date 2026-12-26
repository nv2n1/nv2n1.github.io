---

title: "git-check-mailmap(1)"
name: "git-check-mailmap"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-check-mailmap/"
description: "git-check-mailmap – Show canonical names and email addresses of contacts"
---

<p>git-check-mailmap – Show canonical names and email addresses of contacts</p> <h2>SYNOPSIS</h2>
<pre><code>git check-mailmap [&lt;options&gt;] &lt;contact&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>For each “Name &lt;user@host&gt;”, “&lt;user@host&gt;”, or “user@host” from the command-line or standard input (when using <b>--stdin</b>), look up the person’s canonical name and email address (see &quot;Mapping Authors&quot; below). If found, print them; otherwise print the input as-is.</p> <h2>OPTIONS</h2>
<p>--stdin</p>
<p>Read contacts, one per line, from the standard input after exhausting contacts provided on the command-line.</p>
<p>--mailmap-file=&lt;file&gt;</p>
<p>In addition to any configured mailmap files, read the specified mailmap file. Entries in this file take precedence over entries in either the default mailmap file or any configured mailmap file.</p>
<p>--mailmap-blob=&lt;blob&gt;</p>
<p>Like <b>--mailmap-file</b>, but consider the value as a reference to a blob in the repository. If both <b>--mailmap-file</b> and <b>--mailmap-blob</b> are specified, entries in <b>--mailmap-file</b> will take precedence.</p> <h2>OUTPUT</h2>
<p>For each contact, a single line is output, terminated by a newline. If the name is provided or known to the <i>mailmap</i>, “Name &lt;user@host&gt;” is printed; otherwise only “&lt;user@host&gt;” is printed.</p> <h2>CONFIGURATION</h2>
<p>See <b>mailmap.file</b> and <b>mailmap.blob</b> in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) for how to specify a custom <b>.mailmap</b> target file or object.</p> <h2>MAPPING AUTHORS</h2>
<p>See <b><a href="/docs/linux/man/5-gitmailmap/">gitmailmap</a></b>(5).</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
