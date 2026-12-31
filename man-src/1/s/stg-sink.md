---

title: "stg-sink(1)"
name: "stg-sink"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-sink/"
description: "stg-sink – Move patches deeper in the stack"
---

<p>stg-sink – Move patches deeper in the stack</p> <h2>SYNOPSIS</h2>
<pre><code>stg sink [OPTIONS] [patch]...</code></pre><h2>DESCRIPTION</h2>
<p>Move the specified patches down the stack.</p>
<p>If no patch is specified on the command line, the current (topmost) patch is sunk. By default, patches are sunk to the bottom of the stack, but the <i>--above</i> or <i>--below</i> (alias <i>--to</i>) options may be used to place them above or below any applied patch.</p>
<p>Internally, sinking involves popping all patches to the bottom (or to the target patch if <i>--above</i> or <i>--below</i> is used), then pushing the patches to sink, and then, unless <i>--nopush</i> is specified, pushing back any other formerly applied patches.</p>
<p>Sinking may be useful, for example, to group stable patches at the bottom of the stack where they less likely to be impacted by the push of another patch, and from where they can be more easily committed or pushed to another repository.</p> <h2>OPTIONS</h2>
<p>-n, --nopush</p>
<p>Do not push any formerly applied patches after sinking. Only the patches to sink are pushed.</p>
<p>-t &lt;target&gt;, --below=&lt;target&gt;, --to=&lt;target&gt;</p>
<p>Sink patches below &lt;target&gt; patch.</p><p>Specified patches are placed below &lt;target&gt; instead of at the bottom of the stack.</p> <p>-T &lt;target&gt;, --above=&lt;target&gt;</p>
<p>Sink patches above &lt;target&gt; patch.</p><p>Specified patches are placed above &lt;target&gt; instead of at the bottom of the stack.</p> <p>-k, --keep</p>
<p>Keep the local changes</p>
<p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
