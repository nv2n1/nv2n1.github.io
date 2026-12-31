---

title: "lchfn(1)"
name: "lchfn"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lchfn/"
description: "lchfn – Change finger information"
---

<p>lchfn – Change finger information</p>
 <h2>SYNOPSIS</h2>
<pre><code>lchfn [OPTION]... [user]</code></pre><h2>DESCRIPTION</h2>
<p>Displays and allows changing information about <i>user</i> that is available using the <b><a href="/docs/linux/man/1-finger/">finger</a></b>(1) command (usually stored in the &quot;gecos&quot; field of <i>/etc/passwd</i>).</p>
<p>If the <i>user</i> argument is not provided, username of the invoking user is used; the <i>user</i> argument is ignored if <b>lchfn</b> is run set-uid to a different user.</p>
<p>Entering an empty string (by pressing Enter) at a prompt is interpreted as accepting a default value; to erase an attribute (or to use an empty string as the attribute value), enter a single dot character.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, 1 on error.</p>
