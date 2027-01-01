---
title: "ikiwiki-comment(1)"
name: "ikiwiki-comment"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ikiwiki-comment/"
description: "ikiwiki-comment – posts a comment"
---

<p>ikiwiki-comment – posts a comment</p> <h2>SYNOPSIS</h2>
<pre><code>ikiwiki-comment page.mdwn</code></pre><h2>DESCRIPTION</h2>
<p>ikiwiki-comment creates a comment for the specified wiki page file, and opens your editor to edit it.</p>
<p>Once you're done, it's up to you to add the comment to whatever version control system is being used by the wiki, and do any necessary pushing to publish it.</p>
<p>Note that since ikiwiki-comment is not passed the configuration of the wiki it's acting on, it doesn't know what types of markup are available. Instead, it always removes one level of extensions from the file, so when run on a page.mdwn file, it puts the comment in page/</p>
<p>The username field is set to the unix account name you're using. You may want to edit it to match the username you use elsewhere on the wiki.</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;joey@ikiwiki.info&gt;</p>
