---
title: "git-pw-series(1)"
name: "git-pw-series"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-pw-series/"
description: "git-pw-series – Interact with series."
---

<p>git-pw-series – Interact with series.</p> <h2>SYNOPSIS</h2>
<pre><code>git-pw series [OPTIONS] COMMAND [ARGS]...</code></pre><h2>DESCRIPTION</h2>
<p>Interact with series.</p>
<p> <br/> Series are groups of patches, along with an optional cover letter. <br/> Series are mostly dumb containers, though they also contain some <br/> metadata themselves, such as a version (which is inherited by the <br/> patches and cover letter) and a count of the number of patches <br/> found in the series.</p>
 <h2>COMMANDS</h2>
<p><b>apply</b> <br/> Apply series. <br/> See <b>git-pw series-apply(1)</b> for full documentation on the <b>apply</b> command.</p>
<p><b>show</b> <br/> Show information about series. <br/> See <b>git-pw series-show(1)</b> for full documentation on the <b>show</b> command.</p>
<p><b>download</b> <br/> Download series in mbox format. <br/> See <b>git-pw series-download(1)</b> for full documentation on the <b>download</b> command.</p>
<p><b>list</b> <br/> List series. <br/> See <b>git-pw series-list(1)</b> for full documentation on the <b>list</b> command.</p>
