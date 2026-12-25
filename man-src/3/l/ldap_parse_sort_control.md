---

title: "ldap_parse_sort_control(3)"
name: "ldap_parse_sort_control"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_parse_sort_control/"
description: "ldap_parse_sort_control – Decode the information returned from a search operation that used a server-side sort control"
---

<p>ldap_parse_sort_control – Decode the information returned from a search operation that used a server-side sort control</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
int ldap_parse_sort_control(ld, ctrls, returnCode, attribute)
LDAP *ld;
LDAPControl **ctrls;
unsigned long *returnCode;
char **attribute;</code></pre><h2>DESCRIPTION</h2>
<p>This function is used to parse the results returned in a search operation that uses a server-side sort control.</p>
<p>It takes a null terminated array of LDAPControl structures usually obtained by a call to the <b>ldap_parse_result</b> function. A returncode which points to the sort control result code,and an array of LDAPControl structures that list the client controls to use with the search. The function also takes an out parameter <i>attribute</i> and if the sort operation fails, the server may return a string that indicates the first attribute in the sortKey list that caused the failure. If this parameter is NULL, no string is returned. If a string is returned, the memory should be freed by calling the ldap_memfree function.</p>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3), <b><a href="/docs/linux/man/3-ldap_controls_free/">ldap_controls_free</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
