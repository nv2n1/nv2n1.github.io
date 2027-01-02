---
title: "mbox-extract-patch(1)"
name: "mbox-extract-patch"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mbox-extract-patch/"
description: "mbox-extract-patch – extract a git patch series from an mbox"
---

<p>mbox-extract-patch – extract a git patch series from an mbox</p> <h2>SYNOPSIS</h2>
<pre><code>mbox-extract-patch [OPTIONS] &lt;MBOX</code></pre><h2>DESCRIPTION</h2>
<p><b>mbox-extract-patch</b> extracts a series of git patches from an mbox. It is designed to extract patches that were originally sent using <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1). It skips cover letters and replies/reviews in its output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>|<b>--reroll-count=</b><i>N</i></dt> 
<dd>Try to extract the <i>N</i>th version of a patch series, where these patches are identified by subject prefixes like &quot;[PATCH v<i>N</i> 1/3]&quot;. <p>If this option is not specified, and there is more than one series, default to extracting the version of the patch series with the highest version number we find.</p> <p>Note that this option should not usually be needed, because best practices when sharing patches with <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1) include starting a new thread when posting a revised series. The <i>--in-reply-to</i> option to <b><a href="/docs/linux/man/1-git-format-patch/">git-format-patch</a></b>(1) is used mainly for posting a patch series in reply to a bug report.</p> </dd> 
<dt><b>--trailers</b></dt> 
<dd>Extract and add to patches lines like  <pre>    Acked-by: A. Developer &lt;a.dev@example.net&gt;
    </pre> <p>sent in reply to those patches. <b>--trailers</b> is on by default, and <b>--no-trailers</b> can be used to disable adding the trailers.</p> </dd> 
<dt><b>--cover-letter-trailers</b></dt> 
<dd>Additionally add to all patches in the series any trailers sent in reply to the cover letter of the patch series.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    % git checkout -b test-feature
    % mbox-extract-patch &lt;thread.mbox | git am
</pre> <h2>LIMITATIONS</h2>
<p>Detection of cover letters is currently quite simplistic.</p> <h2>SEE ALSO</h2>
<p><b>notmuch</b>(1), <b><a href="/docs/linux/man/1-git-send-email/">git-send-email</a></b>(1), <b>notmuch-extract-patch</b>(1)</p> <h2>AUTHOR</h2>
<p>Sean Whitton &lt;spwhitton@spwhitton.name&gt;</p>
