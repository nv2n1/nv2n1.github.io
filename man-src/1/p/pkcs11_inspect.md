---

title: "pkcs11_inspect(1)"
name: "pkcs11_inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcs11_inspect/"
description: "pkcs11_inspect – print certificate contents"
---

<p>pkcs11_inspect – print certificate contents</p> <h2>SYNOPSIS</h2>
<pre><code>pkcs11_inspect [debug] [config_file=&lt;filename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>pkcs11_inspect</b> uses the pam_pkcs11 library infrastructure to get the content of a certificate and display it.</p>
<p><b>pkcs11_inspect</b> uses the same configuration file and arguments than <b><a href="/docs/linux/man/8-pam_pkcs11/">pam_pkcs11</a></b>(8) PAM module. It loads defined mapper modules, and use them to look into the certificate for required entries (ie: ms_mapper looks for ms UPN entries, and so on).</p>
<p>When a mapper module finds a proper entry in the certificate, it converts to UTF-8 and print it to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>debug</b></dt> 
<dd>Enable debugging output.</dd> 
<dt><b>config_file=<i>&lt;filename&gt;</i></b></dt> 
<dd>Sets the configuration file to use. Default value is <i>/etc/pam_pkcs11/pam_pkcs11.conf</i>.</dd>
</dl>
<p>As it uses the same configuration file as pam_pkcs11, all pam_pkcs11 options are also available. Note that some of them have no sense in a non-PAM environment, so they will be ignored. Some mapper options (mapfile, ignorecase) have no effect on certificate contents, so they will be ignored too.</p> <h2>RETURN VALUE</h2>
<p>On success <b>pkcs11_inspect</b> prints on stdout all certificate contents that are found for mappers and returns 0.</p>
<p>On error it returns 1.</p> <h2>FILES</h2>
<p><i>/etc/pam_pkcs11/pam_pkcs11.conf</i></p> <h2>EXAMPLES</h2>
<p>To run this program the standard way, insert a smart card in the reader and type:</p>
<p> <br/> pkcs11_inspect</p>
<p>Alternatively you can specify options:</p>
<p> <br/> pkcs11_inspect debug config_file=${HOME}/.pam_pkcs11.conf</p> <h2>AUTHORS</h2>
<p>Juan Antonio Martinez &lt;jonsito@teleline.es&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pam_pkcs11/">pam_pkcs11</a></b>(8), <b><a href="/docs/linux/man/1-pklogin_finder/">pklogin_finder</a></b>(1) <br/> PAM-PKCS11 User Manual</p>
