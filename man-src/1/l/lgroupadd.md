---

title: "lgroupadd(1)"
name: "lgroupadd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lgroupadd/"
description: "lgroupadd – Add an user group"
---

<p>lgroupadd – Add an user group</p>
 <h2>SYNOPSIS</h2>
<pre><code>lgroupadd [OPTION]... group</code></pre><h2>DESCRIPTION</h2>
<p>Adds a new user group with name <i>group</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b>, <b>--gid</b>=<i>gid</i></dt> 
<dd>Use group ID <i>gid</i> for the newly created group. A group ID is selected automatically if this option is not present.  </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd> 
<dt><b>-r</b>, <b>--reserved</b></dt> 
<dd>The group is a system group. Groups that are not marked as system groups usually have automatically selected group IDs above a certain value (configured as <b>LU_GIDNUMBER</b> in <b><a href="/docs/linux/man/5-libuser-conf/">libuser.conf</a></b>(5)). This information is also passed to the <b>libuser</b> backends.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
