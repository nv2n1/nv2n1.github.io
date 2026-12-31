---

title: "pklogin_finder(1)"
name: "pklogin_finder"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pklogin_finder/"
description: "pklogin_finder – maps certificates into a user"
---

<p>pklogin_finder – maps certificates into a user</p> <h2>SYNTAX</h2>
<p><b>pklogin_finder</b> [<b>debug</b>] [<b>config_file=<i>&lt;filename&gt;</i></b>]</p> <h2>DESCRIPTION</h2>
<p><b>pklogin_finder</b> uses the pam_pkcs11 library infrastructure to interactively map a PKCS#11 provided certificate to a user.</p>
<p><b>pklogin_finder</b> uses the the same configuration file and arguments than <b><a href="/docs/linux/man/8-pam_pkcs11/">pam_pkcs11</a></b>(8) PAM module. Load defined mapper modules, and try to find a map between found certificates and a user login.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>debug</b></dt> 
<dd>Enable debugging output. Default is no debug.</dd> 
<dt><b>config_file=</b><i>&lt;configuration file&gt;</i></dt> 
<dd>Sets the configuration file to use. Default value is <i>/etc/pam_pkcs11/pam_pkcs11.conf</i>.</dd>
</dl>
<p>As it uses the same configuration file than pam_pkcs11, all pam_pkcs11 options are also available. Note that some of them has no sense in a non-PAM environment, so they will be ignored.</p> <h2>RETURN VALUE</h2>
<p>On success <b>pklogin_finder</b> prints on stdout the login name and exits returns 0.</p>
<p>On user mapping error it returns 1.</p>
<p>On no user match it prints nothing and returns 2.</p> <h2>FILES</h2>
<p><i>/etc/pam_pkcs11/pam_pkcs11.conf</i></p> <h2>EXAMPLES</h2>
<p>To run this program the standard way, insert a smart card into the reader and type: <br/> pklogin_finder</p>
<p>Alternatively you can specify options: <br/> pklogin_finder debug config_file=${HOME}/.pam_pkcs11.conf</p> <h2>AUTHORS</h2>
<p>Juan Antonio Martinez &lt;jonsito@teleline.es&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pam_pkcs11/">pam_pkcs11</a></b>(8), <b><a href="/docs/linux/man/1-pkcs11_inspect/">pkcs11_inspect</a></b>(1), PAM-PKCS11 User Manual</p>
