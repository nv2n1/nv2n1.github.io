---
title: "myproxy-admin-load-credential(8)"
name: "myproxy-admin-load-credential"
section: "8"
letter: "m"
url: "/docs/linux/man/8-myproxy-admin-load-credential/"
description: "myproxy-admin-load-credential – directly load repository"
---

<p>myproxy-admin-load-credential – directly load repository</p> <h2>SYNOPSIS</h2>
<pre><code>myproxy-admin-load-credential [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>myproxy-admin-load-credential</b> command stores a credential directly in the local MyProxy repository. It must be run from the account that owns the repository. Many of the options are similar to <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1). However, unlike <b>myproxy-init</b>, <b>myproxy-admin-load-credential</b> does not create a proxy from the source credential but instead directly loads a copy of the source credential into the repository. The pass phrase of the source credential is unchanged. Use <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8) to change the pass phrase after the credential is stored if desired. Proxy credentials with default lifetime of 12 hours can then be retrieved by <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1) using the MyProxy passphrase. The command's behavior is controlled by the following options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-u, --usage</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Enables verbose debugging output to the terminal.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Displays version information and exits.</dd> 
<dt><b>-s</b><i> dir, </i><b>--storage</b><i> dir</i></dt> 
<dd>Specifies the location of the credential storage directory. The directory must be accessible only by the user running the <b>myproxy-server</b> process for security reasons. Default: /var/lib/myproxy or /var/myproxy or $GLOBUS_LOCATION/var/myproxy</dd> 
<dt><b>-c</b><i> filename, </i><b>--certfile</b><i> filename</i></dt> 
<dd>Specifies the filename of the source certificate. This is a required parameter.</dd> 
<dt><b>-y</b><i> filename, </i><b>--keyfile</b><i> filename</i></dt> 
<dd>Specifies the filename of the source private key. This is a required parameter. If the private key is encrypted, MyProxy clients will be required to give the encryption passphrase to access the key. When used with <b>-R</b> or <b>-Z</b>, it is common for the private key to not be encrypted, so MyProxy clients can access the credentials using only certificate-based authentication and authorization.</dd> 
<dt><b>-l</b><i> username, </i><b>--username</b><i> username</i></dt> 
<dd>Specifies the MyProxy account under which the credential should be stored. By default, the command uses the value of the <b>LOGNAME</b> environment variable. Use this option to specify a different account username on the MyProxy server. The MyProxy username need not correspond to a real Unix username.</dd> 
<dt><b>-t</b><i> hours, </i><b>--proxy_lifetime</b><i> hours</i></dt> 
<dd>Specifies the maximum lifetime of credentials retrieved from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) using the stored credential. Default: 12 hours</dd> 
<dt><b>-d, --dn_as_username</b></dt> 
<dd>Use the certificate subject (DN) as the username.</dd> 
<dt><b>-a, --allow_anonymous_retrievers</b></dt> 
<dd>Allow credentials to be retrieved with just pass phrase authentication. By default, only entities with credentials that match the <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5) default retriever policy may retrieve credentials. This option allows entities without existing credentials to retrieve a credential using pass phrase authentication by including &quot;anonymous&quot; in the set of allowed retrievers. The <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5) server-wide policy must also allow &quot;anonymous&quot; clients for this option to have an effect.</dd> 
<dt><b>-A, --allow_anonymous_renewers</b></dt> 
<dd>Allow credentials to be renewed by any client. Any client with a valid credential with a subject name that matches the stored credential may retrieve a new credential from the MyProxy repository if this option is given. Since this effectively defeats the purpose of proxy credential lifetimes, it is not recommended. It is included only for sake of completeness.</dd> 
<dt><b>-r</b><i> name, </i><b>--retrievable_by</b><i> name</i></dt> 
<dd>Allow the specified entity to retrieve credentials. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior.</dd> 
<dt><b>-E</b><i> name, </i><b>--retrieve_key</b><i> name</i></dt> 
<dd>Allow the specified entity to retrieve end-entity credentials. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior.</dd> 
<dt><b>-R</b><i> name, </i><b>--renewable_by</b><i> name</i></dt> 
<dd>Allow the specified entity to renew credentials. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior.</dd> 
<dt><b>-Z</b><i> name, </i><b>--retrievable_by_cert</b><i> name</i></dt> 
<dd>Allow the specified entity to retrieve credentials without a passphrase. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior.</dd> 
<dt><b>-x, --regex_dn_match</b></dt> 
<dd>Specifies that names used with following options <b>-r</b>, <b>-E</b>, <b>-R</b>, and <b>-Z</b> will be matched against the full certificate subject distinguished name (DN) according to <b>REGULAR EXPRESSIONS</b> in <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5).</dd> 
<dt><b>-X, --match_cn_only</b></dt> 
<dd>Specifies that names used with following options <b>-r</b>, <b>-E</b>, <b>-R</b>, and <b>-Z</b> will be matched against the certificate subject common name (CN) according to <b>REGULAR EXPRESSIONS</b> in <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5). For example, if an argument of <b>-r</b> &quot;Jim Basney&quot; is specified, then the resulting policy will be &quot;*/CN=Jim Basney&quot;. This is the default behavior.</dd> 
<dt><b>-k</b><i> name, </i><b>--credname</b><i> name</i></dt> 
<dd>Specifies the credential name.</dd> 
<dt><b>-K</b><i> description, </i><b>--creddesc</b><i> description</i></dt> 
<dd>Specifies credential description.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 on success, &gt;0 on error</p> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-info/">myproxy-info</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/8-myproxy-admin-adduser/">myproxy-admin-adduser</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-query/">myproxy-admin-query</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8)</p>
