---

title: "lnewusers(1)"
name: "lnewusers"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lnewusers/"
description: "lnewusers – Create new user accounts"
---

<p>lnewusers – Create new user accounts</p>
 <h2>SYNOPSIS</h2>
<pre><code>lnewusers [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Creates new user accounts using data read from standard input.</p>
<p>The input data consists of lines, each line has 7 colon-separated fields:</p>

<dl> 
<dt>User name</dt> 
 
<dt>Plaintext password</dt> 
 
<dt>User ID</dt> 
<dd><b>lnewusers</b> refuses to create users with user ID 0 (the <b>root</b> user ID).  </dd> 
<dt>Group</dt> 
<dd>If this field is a valid group ID, it is interpreted as a group ID, otherwise as a group name. If the field is empty, a group name equal to user name is used. <p>If the specified group does not exist, it is automatically created. If the group is specified with a group ID, the created group has group name equal to the user name.</p>  </dd> 
<dt>GECOS</dt> 
<dd>The GECOS field is traditionally used to store user's real name and other information.  </dd> 
<dt>Home directory</dt> 
<dd>If this field is empty, a default specified by <b>libuser</b> configuration, or <b>/home/</b><i>username</i> if <b>libuser</b> configuration does not specify a default, is used.  </dd> 
<dt>Login shell</dt> 
<dd>If this field is empty, a default specified by <b>libuser</b> configuration is used.  </dd>
</dl>
<p>Errors in user specifications are reported and processing continues on the next line.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>--file</b>=<i>file</i></dt> 
<dd>Read account data from <i>file</i> instead of standard input.  </dd> 
<dt><b>-i</b>, <b>--interactive</b></dt> 
<dd>Ask all questions when connecting to the user database, even if default answers are set up in <b>libuser</b> configuration.  </dd> 
<dt><b>-M</b>, <b>--nocreatehome</b></dt> 
<dd>Don't create home directories.  </dd> 
<dt><b>-n</b>, <b>--nocreatemail</b></dt> 
<dd>Don't create mail spool files.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status is 0 on success, nonzero on fatal error. Errors in user specifications are not reflected in the exit status.</p>
