---

title: "luserdel(1)"
name: "luserdel"
section: "1"
letter: "l"
url: "/docs/linux/man/1-luserdel/"
description: "luserdel – Delete an user"
---

<p>luserdel – Delete an user</p>
 <h2>SYNOPSIS</h2>
<pre><code>luserdel [OPTION]... user</code></pre><h2>DESCRIPTION</h2>
<p>Deletes the user with name <i>user</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-G</b>, <b>--dontremovegroup</b></dt> 
<dd>By default the user's primary group is removed if it has group name <i>user</i> (user's private group). This option disables this behavior.  </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd> 
<dt><b>-r</b>, <b>--removehome</b></dt> 
<dd>Remove user's home directory and mail spool after deleting the user.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
