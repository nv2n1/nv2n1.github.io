---
title: "notmuch-extract-patch(1)"
name: "notmuch-extract-patch"
section: "1"
letter: "n"
url: "/docs/linux/man/1-notmuch-extract-patch/"
description: "notmuch-extract-patch – extract a git patch series from notmuch"
---

<p>notmuch-extract-patch – extract a git patch series from notmuch</p> <h2>SYNOPSIS</h2>
<pre><code>notmuch-extract-patch [mbox-extract-patch(1) options] [--] QUERY</code></pre><h2>DESCRIPTION</h2>
<p><b>notmuch-extract-patch</b> is a wrapper around <b>mbox-extract-patch</b>(1) to extract a series of git patches from your notmuch database. It is designed to extract patches that were originally sent using <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1). It skips cover letters and replies/reviews in its output.</p> <h2>EXAMPLE</h2>
<pre>    % git checkout -b test-feature
    % notmuch-extract-patch thread:000000000000265f | git am
</pre> <h2>LIMITATIONS</h2>
<p>We inherit limitations of <b>mbox-extract-patch</b>(1).</p>
<p><b>notmuch-extract-patch</b> can select patches to extract based on the reroll count (see -v in <b>mbox-extract-patch</b>(1)), but otherwise typical usage assumes that there is only one patch series in a thread.</p>
<p>If this assumption is violated, you would need to construct a notmuch query that includes only the patches you want to extract, which somewhat defeats the purpose of having this script.</p> <h2>SEE ALSO</h2>
<p><b>notmuch</b>(1), <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1), <b>mbox-extract-patch</b>(1)</p>
<p>Emacs functions 'notmuch-extract-thread-patches' and 'notmuch-extract-message-patches', provided by mailscripts.el</p>
<p>The piem project: &lt;https://docs.kyleam.com/piem/&gt;</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p>
<p>Rewrite, with additional features, of a script by Aurelien Aptel.</p>
