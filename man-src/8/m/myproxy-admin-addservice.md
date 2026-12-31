---
title: "myproxy-admin-addservice(8)"
name: "myproxy-admin-addservice"
section: "8"
letter: "m"
url: "/docs/linux/man/8-myproxy-admin-addservice/"
description: "myproxy-admin-adduser – add a user or service credential"
---

<p>myproxy-admin-adduser – add a user or service credential</p> <h2>SYNOPSIS</h2>
<p>myproxy-admin-adduser [ options ]</p><p>myproxy-admin-addservice [ options ]</p><h2>DESCRIPTION</h2>
<p>The <b>myproxy-admin-adduser</b> and <b>myproxy-admin-addservice</b> commands create a new credential for a user or service and load it into the MyProxy repository. They are <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) scripts that run <b>grid-cert-request</b> (a standard Grid Community Toolkit program) and <b>grid-ca-sign</b> (from the Globus Simple CA package) to create the credential and then run <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8) to load the credential into the MyProxy repository.</p>
<p>The command prompts for the common name to be included in the new certificate (if the <b>-c</b> argument is not specified), the Globus Simple CA key password for signing the certificate, the MyProxy username (if the <b>-l</b> or <b>-d</b> arguments are not specified), and the MyProxy passphrase for the credential. Most of the command-line options for this command are passed directly to the <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8) command.</p>
<p>The <b>grid-ca-sign</b> program is not provided in the MyProxy distribution. It must be installed separately, from the Globus Simple CA package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-u</b></dt> 
<dd>Displays command usage text and exits.</dd> 
<dt><b>-v</b></dt> 
<dd>Enables verbose debugging output to the terminal.</dd> 
<dt><b>-c</b><i> cn</i></dt> 
<dd>Specifies the Common Name for the new credential (for example: &quot;Jim Basney&quot;).</dd> 
<dt><b>-s</b><i> dir</i></dt> 
<dd>Specifies the location of the credential storage directory. The directory must be accessible only by the user running the <b>myproxy-server</b> process for security reasons. Default: /var/lib/myproxy or /var/myproxy or $GLOBUS_LOCATION/var/myproxy</dd> 
<dt><b>-l</b><i> username</i></dt> 
<dd>Specifies the MyProxy account under which the credential should be stored.</dd> 
<dt><b>-t</b><i> hours</i></dt> 
<dd>Specifies the maximum lifetime of credentials retrieved from the <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8) using the stored credential. Default: 12 hours</dd> 
<dt><b>-p</b><i> CA-password</i></dt> 
<dd>Specifies the password for the CA's private key using the format documented in the PASS PHRASE ARGUMENTS section of <b>openssl</b>(1).</dd> 
<dt><b>-n</b></dt> 
<dd>Disables passphrase authentication for the stored credential. If specified, the command will not prompt for a passphrase, the credential will not be encrypted by a passphrase in the repository, and the credential will not be retrievable using passphrase authentication with <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1). This option is used for storing renewable credentials and is implied by <b>-R</b>.</dd> 
<dt><b>-d</b></dt> 
<dd>Use the certificate subject (DN) as the username.</dd> 
<dt><b>-a</b></dt> 
<dd>Allow credentials to be retrieved with just pass phrase authentication. By default, only entities with credentials that match the <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5) default retriever policy may retrieve credentials. This option allows entities without existing credentials to retrieve a credential using pass phrase authentication by including &quot;anonymous&quot; in the set of allowed retrievers. The <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5) server-wide policy must also allow &quot;anonymous&quot; clients for this option to have an effect.</dd> 
<dt><b>-A</b></dt> 
<dd>Allow credentials to be renewed by any client. Any client with a valid credential with a subject name that matches the stored credential may retrieve a new credential from the MyProxy repository if this option is given. Since this effectively defeats the purpose of proxy credential lifetimes, it is not recommended. It is included only for sake of completeness.</dd> 
<dt><b>-r</b><i> name</i></dt> 
<dd>Allow the specified entity to retrieve credentials. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior.</dd> 
<dt><b>-R</b><i> name</i></dt> 
<dd>Allow the specified entity to renew credentials. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior. This option implies <b>-n</b> since passphrase authentication is not used for credential renewal.</dd> 
<dt><b>-Z</b><i> name, </i><b>--retrievable_by_cert</b><i> name</i></dt> 
<dd>Allow the specified entity to retrieve credentials without a passphrase. See <b>-x</b> and <b>-X</b> options for controlling name matching behavior. This option implies <b>-n</b>.</dd> 
<dt><b>-x</b></dt> 
<dd>Specifies that names used with following options <b>-r</b>, <b>-R</b>, and <b>-Z</b> will be matched against the full certificate subject distinguished name (DN) according to <b>REGULAR EXPRESSIONS</b> in <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5).</dd> 
<dt><b>-X</b></dt> 
<dd>Specifies that names used with following options <b>-r</b>, <b>-R</b>, and <b>-Z</b> will be matched against the certificate subject common name (CN) according to <b>REGULAR EXPRESSIONS</b> in <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5). For example, if an argument of <b>-r</b> &quot;Jim Basney&quot; is specified, then the resulting policy will be &quot;*/CN=Jim Basney&quot;. This is the default behavior.</dd> 
<dt><b>-k</b><i> name</i></dt> 
<dd>Specifies the credential name.</dd> 
<dt><b>-K</b><i> description</i></dt> 
<dd>Specifies credential description.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>0 on success, &gt;0 on error</p> <h2>AUTHORS</h2>
<p>See <b>http://grid.ncsa.illinois.edu/myproxy/about</b> for the list of MyProxy authors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-myproxy-change-pass-phrase/">myproxy-change-pass-phrase</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-destroy/">myproxy-destroy</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-info/">myproxy-info</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-init/">myproxy-init</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-logon/">myproxy-logon</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-retrieve/">myproxy-retrieve</a></b>(1), <b><a href="/docs/linux/man/1-myproxy-store/">myproxy-store</a></b>(1), <b><a href="/docs/linux/man/5-myproxy-server-config/">myproxy-server.config</a></b>(5), <b><a href="/docs/linux/man/8-myproxy-admin-change-pass/">myproxy-admin-change-pass</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-load-credential/">myproxy-admin-load-credential</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-admin-query/">myproxy-admin-query</a></b>(8), <b><a href="/docs/linux/man/8-myproxy-server/">myproxy-server</a></b>(8)</p>
