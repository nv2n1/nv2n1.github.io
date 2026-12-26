---

title: "git-stripspace(1)"
name: "git-stripspace"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-stripspace/"
description: "git-stripspace – Remove unnecessary whitespace"
---

<p>git-stripspace – Remove unnecessary whitespace</p> <h2>SYNOPSIS</h2>
<pre><code>git stripspace [-s | --strip-comments]
git stripspace [-c | --comment-lines]</code></pre><h2>DESCRIPTION</h2>
<p>Read text, such as commit messages, notes, tags and branch descriptions, from the standard input and clean it in the manner used by Git.</p>
<p>With no arguments, this will:</p>

<p>•remove trailing whitespace from all lines</p>

<p>•collapse multiple consecutive empty lines into one empty line</p>

<p>•remove empty lines from the beginning and end of the input</p>

<p>•add a missing <i>\n</i> to the last line if necessary.</p>
<p>In the case where the input consists entirely of whitespace characters, no output will be produced.</p>
<p><b>NOTE</b>: This is intended for cleaning metadata. Prefer the <b>--whitespace=fix</b> mode of <b><a href="/docs/linux/man/1-git-apply/">git-apply</a></b>(1) for correcting whitespace of patches or files in the repository.</p> <h2>OPTIONS</h2>
<p>-s, --strip-comments</p>
<p>Skip and remove all lines starting with a comment character (<b>core.commentChar</b>, default #).</p>
<p>-c, --comment-lines</p>
<p>Prepend the comment character and a blank space to each line. Lines will automatically be terminated with a newline. On empty lines, only the comment character will be prepended.</p> <h2>EXAMPLES</h2>
<p>Given the following noisy input with <i>$</i> indicating the end of a line:</p>
 <pre>|A brief introduction   $
|   $
|$
|A new paragraph$
|# with a commented-out line    $
|explaining lots of stuff.$
|$
|# An old paragraph, also commented-out. $
|      $
|The end.$
|  $</pre> 
<p>Use <i>git stripspace</i> with no arguments to obtain:</p>
 <pre>|A brief introduction$
|$
|A new paragraph$
|# with a commented-out line$
|explaining lots of stuff.$
|$
|# An old paragraph, also commented-out.$
|$
|The end.$</pre> 
<p>Use <i>git stripspace --strip-comments</i> to obtain:</p>
 <pre>|A brief introduction$
|$
|A new paragraph$
|explaining lots of stuff.$
|$
|The end.$</pre>  <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
