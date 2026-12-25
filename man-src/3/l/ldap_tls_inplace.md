---

title: "ldap_tls_inplace(3)"
name: "ldap_tls_inplace"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_tls_inplace/"
description: "ldap_start_tls, ldap_start_tls_s, ldap_tls_inplace, ldap_install_tls – LDAP TLS initialization routines"
---

<p>ldap_start_tls, ldap_start_tls_s, ldap_tls_inplace, ldap_install_tls – LDAP TLS initialization routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
int ldap_start_tls(LDAP *ld);
int ldap_start_tls_s(LDAP *ld, LDAPControl
    **serverctrls, LDAPControl
  **clientctrls);
int ldap_tls_inplace(LDAP *ld);
int ldap_install_tls(LDAP *ld);</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to initiate TLS processing on an LDAP session. <b>ldap_start_tls_s</b>() sends a StartTLS request to a server, waits for the reply, and then installs TLS handlers on the session if the request succeeded. The routine returns <b>LDAP_SUCCESS</b> if everything succeeded, otherwise it returns an LDAP error code. <b>ldap_start_tls</b>() sends a StartTLS request to a server and does nothing else. It returns <b>LDAP_SUCCESS</b> if the request was sent successfully. <b>ldap_tls_inplace</b>() returns 1 if TLS handlers have been installed on the specified session, 0 otherwise. <b>ldap_install_tls</b>() installs the TLS handlers on the given session. It returns <b>LDAP_LOCAL_ERROR</b> if TLS is already installed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
