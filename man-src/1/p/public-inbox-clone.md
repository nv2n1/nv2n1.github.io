---
title: "public-inbox-clone(1)"
name: "public-inbox-clone"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-clone/"
description: "public-inbox-clone – \"git clone --mirror\" wrapper"
---

<p>public-inbox-clone – &quot;git clone --mirror&quot; wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>public-inbox-clone INBOX_URL [INBOX_DIR]</code></pre><h2>DESCRIPTION</h2>
<p>public-inbox-clone is a wrapper around &quot;git clone --mirror&quot; for making the initial clone of a remote HTTP(S) public-inbox. It allows cloning multi-epoch v2 inboxes with a single command and zero configuration.</p>
<p>It does not run <b>public-inbox-init</b>(1) nor <b>public-inbox-index</b>(1). Those commands must be run separately if serving/searching the mirror is required. As-is, public-inbox-clone is suitable for creating a git-only backup.</p>
<p>public-inbox-clone creates a Makefile with handy targets to update the inbox once indexed. This Makefile may be edited by the user; it will not be rewritten by <b>public-inbox-fetch</b>(1) unless it is removed completely.</p>
<p>public-inbox-clone does not use nor require any extra configuration files (not even &quot;~/.public-inbox/config&quot;).</p>
<p><b>public-inbox-fetch</b>(1) may be used to keep &quot;INBOX_DIR&quot; up-to-date.</p>
<p>For v2 inboxes, it will create a &quot;$INBOX_DIR/manifest.js.gz&quot; file to speed up subsequent <b>public-inbox-fetch</b>(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt>--epoch=RANGE</dt> 
<dd>Restrict clones of <b>public-inbox-v2-format</b>(5) inboxes to the given range of epochs. The range may be a single non-negative integer or a (possibly open-ended) &quot;LOW..HIGH&quot; range of non-negative integers. &quot;~&quot; may be prefixed to either (or both) integer values to represent the offset from the maximum possible value. <p>For example, &quot;--epoch=~0&quot; alone clones only the latest epoch, &quot;--epoch=~2..&quot; clones the three latest epochs.</p> <p>Default: &quot;0..~0&quot; or 0.. or &quot;..~0&quot; (all epochs, all three examples are equivalent)</p> </dd> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Quiets down progress messages, also passed to <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</dd> 
<dt>-v</dt> 
 
<dt>--verbose</dt> 
<dd>Increases verbosity, also passed to <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1).</dd> 
<dt>--torsocks=auto|no|yes</dt> 
 
<dt>--no-torsocks</dt> 
<dd>Whether to wrap <b><a href="/docs/linux/man/1-git/">git</a></b>(1) and <b><a href="/docs/linux/man/1-curl/">curl</a></b>(1) commands with <b><a href="/docs/linux/man/1-torsocks/">torsocks</a></b>(1). <p>Default: &quot;auto&quot;</p> </dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-fetch</b>(1), <b>public-inbox-init</b>(1), <b>public-inbox-index</b>(1)</p>
