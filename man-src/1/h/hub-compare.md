---
title: "hub-compare(1)"
name: "hub-compare"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hub-compare/"
description: "hub-compare – Open a GitHub compare page in a web browser."
---

<p>hub-compare – Open a GitHub compare page in a web browser.</p> <h2>SYNOPSIS</h2>
<pre><code>hub compare [-uc] [-b BASE]
hub compare [-uc] [OWNER] [BASE...]HEAD</code></pre><h2>OPTIONS</h2>
<p>-u, --url</p>
<p>Print the URL instead of opening it.</p>
<p>-c, --copy</p>
<p>Put the URL to clipboard instead of opening it.</p>
<p>-b, --base <i>BASE</i></p>
<p>Base branch to compare against in case no explicit arguments were given.</p>
<p>[<i>BASE</i>...]<i>HEAD</i></p>
<p>Branch names, tag names, or commit SHAs specifying the range to compare. If a range with two dots (<b>A..B</b>) is given, it will be transformed into a range with three dots.</p><p>The <i>BASE</i> portion defaults to the default branch of the repository.</p>
<p>The <i>HEAD</i> argument defaults to the current branch. If the current branch is not pushed to a remote, the command will error.</p> <p><i>OWNER</i></p>
<p>Optionally specify the owner of the repository for the compare page URL.</p> <h2>EXAMPLES</h2> <pre>$ hub compare
&gt; open https://github.com/OWNER/REPO/compare/BRANCH
$ hub compare refactor
&gt; open https://github.com/OWNER/REPO/compare/refactor
$ hub compare v1.0..v1.1
&gt; open https://github.com/OWNER/REPO/compare/v1.0...v1.1
$ hub compare -u jingweno feature
https://github.com/jingweno/REPO/compare/feature</pre> <h2>SEE ALSO</h2>
<p>hub-browse(1), <a href="/docs/linux/man/1-hub/">hub</a>(1)</p>
