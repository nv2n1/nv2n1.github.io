---
title: "myproxy-admin-query(8)"
name: "myproxy-admin-query"
section: "8"
letter: "m"
url: "/docs/linux/man/8-myproxy-admin-query/"
description: "myproxy-admin-query – query MyProxy repository contents"
---

<p>myproxy-admin-query – query MyProxy repository contents</p> <h2>SYNOPSIS</h2>
<pre><code>myproxy-admin-query [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>myproxy-admin-query</b> command displays information about the credentials stored in the MyProxy repository. It can also be used to remove credentials from the repository, by combining query options with <b>--remove</b>. It accesses the repository directly and must be run on the machine where the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) is installed from the account that owns the repository.</p>
<p>An example cron job for running <b>myproxy-admin-query</b> periodically to remove invalid (expired, revoked, etc.) credentials from the repository is provided at <i>$GLOBUS_LOCATION/share/myproxy/myproxy.cron</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-u, --usage</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enables verbose debugging output to the terminal.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Displays version information and exits.</dd> 
<dt><b>-l</b><i> username, </i><b>--username</b><i> username</i></dt> 
<dd>Return information on credentials for a single username. By default, the command returns information on all credentials for all usernames.</dd> 
<dt><b>-k</b><i> name, </i><b>--credname</b><i> name</i></dt> 
<dd>Return information on the credentials with the specified name.</dd> 
<dt><b>-o</b><i> DN, </i><b>--owner</b><i> DN</i></dt> 
<dd>Return information on the credentials owned by the specified distinguished name.</dd> 
<dt><b>-e</b><i> hours, </i><b>--expiring_in</b><i> hours</i></dt> 
<dd>Return information on credentials with remaining lifetime less than the specified number of hours. For example, <b>-e</b><i> 0</i> will return all expired credentials.</dd> 
<dt><b>-t</b><i> hours, </i><b>--time_left</b><i> hours</i></dt> 
<dd>Return information on credentials with remaining lifetime greater than the specified number of hours.</dd> 
<dt><b>-i, --invalid</b></dt> 
<dd>Return information on invalid (expired, revoked, etc.) credentials.</dd> 
<dt><b>-s</b><i> dir, </i><b>--storage</b><i> dir</i></dt> 
<dd>Specifies the location of the credential storage directory. The directory must be accessible only by the user running the <b>myproxy-server</b> process for security reasons. Default: /var/lib/myproxy or /var/myproxy or $GLOBUS_LOCATION/var/myproxy</dd> 
<dt><b>-c</b><i> file, </i><b>--config</b><i> file</i></dt> 
<dd>Specifies the location of the <b>myproxy-server</b> configuration file, for OCSP options. Default: /etc/myproxy-server.config or $GLOBUS_LOCATION/etc/myproxy-server.config</dd> 
<dt><b>-r, --remove</b></dt> 
<dd>Remove the credentials matching the query from the repository. For example, <i>myproxy-admin-query -e 0 -r</i> will remove all expired credentials from the repository.</dd> 
<dt><b>-L</b><i> 'msg', </i><b>--lock</b><i> 'msg'</i></dt> 
<dd>Places the credentials matching the query under an administrative lock and specifies a message to be returned on access attempts. Be sure to put the message in quotes so it is captured as one argument to the command.</dd> 
<dt><b>-U, --unlock</b></dt> 
<dd>Removes any administrative locks for the credentials matching the query.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 on success, &gt;0 on error</p> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8)</p>
