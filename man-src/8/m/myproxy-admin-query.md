---
title: "myproxy-admin-query(8)"
name: "myproxy-admin-query"
section: "8"
letter: "m"
url: "/docs/linux/man/8-myproxy-admin-query/"
description: "myproxy-admin-query – query MyProxy repository contents"
---

<p>myproxy-admin-query &#8211; query MyProxy repository contents</p>
<h2>Synopsis</h2>
<p><code>myproxy-admin-query</code> [ <i>options</i> ]</p>
<h2>Description</h2>
<p>The <code>myproxy-admin-query</code> command displays information about the credentials stored in the MyProxy repository. It can also be used to remove credentials from the repository, by combining query options with <code>--remove</code>. It accesses the repository directly and must be run on the machine where the <code><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></code>(8) is installed from the account that owns the repository. </p>
<p> An example cron job for running <code>myproxy-admin-query</code> periodically to remove invalid (expired, revoked, etc.) credentials from the repository is provided at <i>$GLOBUS_LOCATION/share/myproxy/myproxy.cron</i>.</p>
<h2>Options</h2>
<dl>
<dt><code>-h, --help</code></dt>
<dd>Displays command usage text and exits.</dd>
<dt><code>-u, --usage</code></dt>
<dd>Displays command usage text and exits.</dd>
<dt><code>-v, --verbose</code></dt>
<dd>Enables verbose debugging output to the terminal.</dd>
<dt><code>-V, --version</code></dt>
<dd>Displays version information and exits.</dd>
<dt><code>-l</code><i> username, </i><code>--username</code><i> username</i></dt>
<dd>Return information on credentials for a single username. By default, the command returns information on all credentials for all usernames.</dd>
<dt><code>-k</code><i> name, </i><code>--credname</code><i> name</i></dt>
<dd>Return information on the credentials with the specified name.</dd>
<dt><code>-o</code><i> DN, </i><code>--owner</code><i> DN</i></dt>
<dd>Return information on the credentials owned by the specified distinguished name.</dd>
<dt><code>-e</code><i> hours, </i><code>--expiring_in</code><i> hours</i></dt>
<dd>Return information on credentials with remaining lifetime less than the specified number of hours. For example, <code>-e</code><i> 0</i> will return all expired credentials.</dd>
<dt><code>-t</code><i> hours, </i><code>--time_left</code><i> hours</i></dt>
<dd>Return information on credentials with remaining lifetime greater than the specified number of hours.</dd>
<dt><code>-i, --invalid</code></dt>
<dd>Return information on invalid (expired, revoked, etc.) credentials.</dd>
<dt><code>-s</code><i> dir, </i><code>--storage</code><i> dir</i></dt>
<dd>Specifies the location of the credential storage directory. The directory must be accessible only by the user running the <code>myproxy-server</code> process for security reasons. Default: /var/lib/myproxy or /var/myproxy or $GLOBUS_LOCATION/var/myproxy</dd>
<dt><code>-c</code><i> file, </i><code>--config</code><i> file</i></dt>
<dd>Specifies the location of the <code>myproxy-server</code> configuration file, for OCSP options. Default: /etc/myproxy-server.config or $GLOBUS_LOCATION/etc/myproxy-server.config</dd>
<dt><code>-r, --remove</code></dt>
<dd>Remove the credentials matching the query from the repository. For example, <i>myproxy-admin-query -e 0 -r</i> will remove all expired credentials from the repository.</dd>
<dt><code>-L</code><i> &#8216;msg&#8217;, </i><code>--lock</code><i> &#8216;msg&#8217;</i></dt>
<dd>Places the credentials matching the query under an administrative lock and specifies a message to be returned on access attempts. Be sure to put the message in quotes so it is captured as one argument to the command.</dd>
<dt><code>-U, --unlock</code></dt>
<dd>Removes any administrative locks for the credentials matching the query.</dd></dl>
<h2>Exit Status</h2>
<p>0 on success, &gt;0 on error</p>
<h2>Authors</h2>
<p>See <code><a rel="nofollow" href="http://grid.ncsa.illinois.edu/myproxy/about">http://grid.ncsa.illinois.edu/myproxy/about</a></code> for the list of MyProxy authors.</p>
<h2>See Also</h2>
<p><code><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></code>(1), <code><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></code>(1), <code><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></code>(1), <code><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></code>(1), <code><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></code>(1), <code><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></code>(1), <code><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></code>(5), <code><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></code>(8), <code><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></code>(8), <code><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></code>(8), <code><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></code>(8) </p>
