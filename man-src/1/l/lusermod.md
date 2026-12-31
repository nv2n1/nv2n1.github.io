---

title: "lusermod(1)"
name: "lusermod"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lusermod/"
description: "lusermod – Modify an user"
---

<p>lusermod – Modify an user</p>
 <h2>SYNOPSIS</h2>
<pre><code>lusermod [OPTION]... user</code></pre><h2>DESCRIPTION</h2>
<p>Modifies the user with name <i>user</i>.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--gecos</b>=<i>gecos</i></dt> 
<dd>Set <i>user</i>'s GECOS field to <i>gecos</i>. The GECOS field is traditionally used to store user's real name and other information.  </dd> 
<dt><b>-d</b>, <b>--directory</b>=<i>directory</i></dt> 
<dd>Set <i>user</i>'s home directory to <i>directory</i>.  </dd> 
<dt><b>-g</b>, <b>--gid</b>=<i>gid</i></dt> 
<dd>Change <i>user</i>'s primary group ID to <i>gid</i>. If group with ID <i>gid</i> does not exist, a warning is printed, but the operation is performed anyway.  </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd> 
<dt><b>-L</b>, <b>--lock</b></dt> 
<dd>Lock <i>user</i>'s account. This prevents logging in using <i>user</i>'s password.  </dd> 
<dt><b>-l</b>, <b>--login</b>=<i>name</i></dt> 
<dd>Rename <i>user</i> to <i>name</i>.  </dd> 
<dt><b>-m</b>, <b>--movedirectory</b></dt> 
<dd>After changing <i>user</i>'s home directory (using the <b>-d</b> option), move the old home directory to the new location.  </dd> 
<dt><b>-P</b>, <b>--plainpassword</b>=<i>password</i></dt> 
<dd>Set <i>user</i>'s password to <i>password</i>. Note that the password can be viewed while running <b>lusermod</b> using tools such as <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).  </dd> 
<dt><b>-p</b>, <b>--password</b>=<i>encrypted</i></dt> 
<dd>Set <i>user</i>'s password to the password represented by the hash <i>encrypted</i>. Note that the hash can be viewed while running <b>lusermod</b> using tools such as <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).  </dd> 
<dt><b>-s</b>, <b>--shell</b>=<i>shell</i></dt> 
<dd>Set <i>user</i>'s login shell to <i>shell</i>.  </dd> 
<dt><b>-U</b>, <b>--unlock</b></dt> 
<dd>Unlock <i>user</i>'s account.  </dd> 
<dt><b>-u</b>, <b>--uid</b>=<i>uid</i></dt> 
<dd>Change <i>user</i>'s user ID to <i>uid</i>.  </dd> 
<dt><b>--commonname</b>=<i>name</i></dt> 
<dd>Set <i>user</i>'s common name to <i>name</i>. This attribute is only supported in some backends (e.g.LDAP), and its support may have further limitations (e.g. LDAP schema rules).  </dd> 
<dt><b>--givenname</b>=<i>name</i></dt> 
<dd>Set <i>user</i>'s given name to <i>name</i>. This attribute is only supported in some backends (e.g.LDAP), and its support may have further limitations (e.g. LDAP schema rules).  </dd> 
<dt><b>--homephone</b>=<i>phone</i></dt> 
<dd>Set <i>user</i>'s home telephone number to <i>phone</i>. This attribute is only supported in some backends (e.g.LDAP), and its support may have further limitations (e.g. LDAP schema rules).  </dd> 
<dt><b>--roomnumber</b>=<i>room</i></dt> 
<dd>Set <i>user</i>'s room number to <i>room</i>. This attribute is only supported in some backends (e.g.LDAP), and its support may have further limitations (e.g. LDAP schema rules).  </dd> 
<dt><b>--surname</b>=<i>name</i></dt> 
<dd>Set <i>user</i>'s surname to <i>name</i>. This attribute is only supported in some backends (e.g.LDAP), and its support may have further limitations (e.g. LDAP schema rules).  </dd> 
<dt><b>--telephonenumber</b>=<i>phone</i></dt> 
<dd>Set <i>user</i>'s telephone number to <i>phone</i>. This attribute is only supported in some backends (e.g.LDAP), and its support may have further limitations (e.g. LDAP schema rules).  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on error.</p>
