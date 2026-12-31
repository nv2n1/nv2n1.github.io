---
title: "eurephiadm-users(7)"
name: "eurephiadm-users"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephiadm-users/"
description: "eurephiadm-users – User management module"
---

<p>eurephiadm-users – User management module</p> <h2>SYNOPSIS</h2>
<pre><code>eurephiadm users --list|-l [-S|--sort &lt;sort keys&gt;]
eurephiadm users --show|-s [-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;] [-l|-|-lastlog] [-L|--lastlog-details] [-a|--attempts] [-b|--blacklist]
eurephiadm users --activate|-a [-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;]
eurephiadm users --deactivate|-d [-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;]
eurephiadm users --add|-A [-u|--username &lt;user name&gt;] [-P|--password &lt;plain text password&gt;] [-C|--certid &lt;certificate ID&gt;] [-D|--digest &lt;certificate SHA1 digest&gt;] [-c|--certfile &lt;certificate file&gt;] [-2|--pkcs12]
eurephiadm users --delete|-D [-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;]
eurephiadm users --password|-p [-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;]
eurephiadm users [-h|--help [&lt;mode&gt;]]</code></pre><h2>DESCRIPTION</h2>
<p><b>eurephiadm users</b> manages eurephia user accounts. It provides an interface for listing, creating new, modify and delete user accounts.</p> <h2>MODES</h2> <h3>Available modes:</h3>
<dl> 
<dt><b>-l | --list</b></dt> 
<dd>[-S|--sort &lt;sort keys&gt;] <br/> List all user accounts. Providing <b>-S|--sort</b> and a sort key will define the sort order of the list. Valid sort keys are:</dd>
<dd>uid - user ID <br/> username - User name belonging to the user account <br/> activated - When the user account was activated <br/> deactivated - When the user account was deactivated <br/> lastaccess - When the user account was last used</dd></dl>
<dl> 
<dt><b>-s | --show</b></dt> 
<dd>[-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;] [-l|--lastlog] [-L|--lastlog-details] [-a|--attempts] [-b|--blacklist] <br/> Show user account details. <b>--uid</b> or <b>--username</b> are required. The other arguments only defined which kind of information to show.</dd> 
<dt><b>-a | --activate</b></dt> 
<dd>[-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;] <br/> Activate a user account. <b>--uid</b> or <b>--username</b> is required.</dd> 
<dt><b>-d | --deactivate</b></dt> 
<dd>[-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;] <br/> Deactivate a user account. <b>--uid</b> or <b>--username</b> is required.</dd> 
<dt><b>-A | --add</b></dt> 
<dd>[-u|--username &lt;user name&gt;] [-P|--password &lt;plain text password&gt;] [-C|--certid &lt;certificate ID&gt;] [-D|--digest &lt;certificate SHA1 digest&gt;] [-c|--certfile &lt;certificate file&gt;] [-2|--pkcs12] <br/> Add a new user account. <b>--username</b> is required. If you want to assign a password for the new user account via the command line, provide the password with <b>--password</b>.</dd>
<dd>To associate this user account against an already regstistered certificate, it can be done by either referring to the certificate ID in eurephia using <b>--certid</b> or providing the certificate SHA1 digest/fingerprint to <b>--digest</b>.</dd> 
 
<dd>A brand new certificate can be registered and linked to the user account directly if you have access to the certificate file. The file can be in either PEM/DER format or PKCS#12. Use <b>--certfile</b> to indicate the certificate file to extract the information from and <b>--pkcs12</b> if it is a PKCS#12 file.</dd></dl>
<dl> 
<dt><b>-D | --delete</b></dt> 
<dd>[-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;] <br/> Delete a user account. <b>--uid</b> or <b>--username</b> is required.</dd> 
<dt><b>-p | --password</b></dt> 
<dd>[-i|--uid &lt;user id&gt;] [-u|--username &lt;user name&gt;] <br/> Change password on a user account. <b>--uid</b> or <b>--username</b> is required.</dd> 
<dt><b>-h | --help</b></dt> 
<dd>[&lt;mode&gt;] <br/> Show a help screen. Without any arguments, all modes are listed. Providing a mode will show more information about the chosen mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm/">eurephiadm</a></b>(7), <b><a href="/docs/linux/man/7-eurephiadm-certs/">eurephiadm-certs</a></b>(7)</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
