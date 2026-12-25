---

title: "htdigest(1)"
name: "htdigest"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htdigest/"
description: "htdigest – manage user files for digest authentication"
---

<p>htdigest – manage user files for digest authentication</p>
 <h2>SYNOPSIS</h2>
<pre><code>htdigest [ -c ] passwdfile
    realm username</code></pre><h2>SUMMARY</h2>
<p><b>htdigest</b> is used to create and update the flat-files used to store usernames, realm and password for digest authentication of HTTP users. Resources available from the Apache HTTP server can be restricted to just the users listed in the files created by <b>htdigest</b>.</p>

<p>This manual page only lists the command line arguments. For details of the directives necessary to configure digest authentication in <b>httpd</b> see the Apache manual, which is part of the Apache distribution or can be found at http://httpd.apache.org/.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Create the <i>passwdfile</i>. If <i>passwdfile</i> already exists, it is deleted first.</dd> 
<dt><b></b><i>passwdfile</i></dt> 
<dd>Name of the file to contain the username, realm and password. If <b>-c</b> is given, this file is created if it does not already exist, or deleted and recreated if it does exist.</dd> 
<dt><b></b><i>realm</i></dt> 
<dd>The realm name to which the user name belongs. See 2617 for more details.</dd> 
<dt><b></b><i>username</i></dt> 
<dd>The user name to create or update in <i>passwdfile</i>. If <i>username</i> does not exist is this file, an entry is added. If it does exist, the password is changed.  </dd>
</dl> <h2>SECURITY CONSIDERATIONS</h2>
<p>This program is not safe as a setuid executable. Do <i>not</i> make it setuid.</p>
 <h2>FILES</h2>
<p>The digest authentication file path is specified as an argument on the command line and may be located anywhere on the filesystem.</p>

<dl> 
<dt><i>passwdfile</i></dt> 
<dd>The flat-file containing usernames, realms, and password hashes.  </dd>
</dl>
