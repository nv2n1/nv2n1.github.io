---

title: "lpasswd(1)"
name: "lpasswd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lpasswd/"
description: "lpasswd – Change group or user password"
---

<p>lpasswd – Change group or user password</p>
 <h2>SYNOPSIS</h2>
<pre><code>lpasswd [OPTION]... [name]</code></pre><h2>DESCRIPTION</h2>
<p>Changes password of user or group <i>name</i>.</p>
<p>If the <i>name</i> argument is not provided, username of the invoking user is used; the <i>name</i> argument is ignored if <b>lpasswd</b> is run set-uid to a different user.</p>
<p>Entering an empty password (by pressing Enter) aborts the password setting operation.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--plainpassword-fd</b>=<i>fd</i></dt> 
<dd>Read password from file descriptor <i>fd</i>, terminated by end of file, <b>'\r'</b> or <b>'\n'</b>.  </dd> 
<dt><b>-f</b>, <b>--password-fd</b>=<i>fd</i></dt> 
<dd>Read password hash from file descriptor <i>fd</i>, terminated by end of file, <b>'\r'</b> or <b>'\n'</b>.  </dd> 
<dt><b>-g</b>, <b>--group</b></dt> 
<dd>Change password of group <i>name</i>. By default the password of user <i>name</i> is changed.  </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd> 
<dt><b>-P</b>, <b>--plainpassword</b>=<i>password</i></dt> 
<dd>Set the password to <i>password</i>. Note that the password can be viewed while running <b>lpasswd</b> using tools such as <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).  </dd> 
<dt><b>-p</b>, <b>--password</b>=<i>encrypted</i></dt> 
<dd>Set the password to the password represented by the hash <i>encrypted</i>. Note that the hash can be viewed while running <b>lpasswd</b> using tools such as <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
