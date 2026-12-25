---

title: "ldap_count_values_len(3)"
name: "ldap_count_values_len"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_count_values_len/"
description: "ldap_get_values, ldap_get_values_len, ldap_count_values – LDAP attribute value handling routines"
---

<p>ldap_get_values, ldap_get_values_len, ldap_count_values – LDAP attribute value handling routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
char **ldap_get_values(ld, entry, attr)
LDAP *ld;
LDAPMessage *entry;
char *attr;
struct berval **ldap_get_values_len(ld, entry, attr)
LDAP *ld;
LDAPMessage *entry;
char *attr;
int ldap_count_values(vals)
char **vals;
int ldap_count_values_len(vals)
struct berval **vals;
void ldap_value_free(vals)
char **vals;
void ldap_value_free_len(vals)
struct berval **vals;</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to retrieve and manipulate attribute values from an LDAP entry as returned by <b><a href="/docs/linux/man/3-ldap_first_entry/">ldap_first_entry</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_next_entry/">ldap_next_entry</a></b>(3). <b>ldap_get_values()</b> takes the <i>entry</i> and the attribute <i>attr</i> whose values are desired and returns a NULL-terminated array of the attribute's values. <i>attr</i> may be an attribute type as returned from <b><a href="/docs/linux/man/3-ldap_first_attribute/">ldap_first_attribute</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_next_attribute/">ldap_next_attribute</a></b>(3), or if the attribute type is known it can simply be given.</p>
<p>The number of values in the array can be counted by calling <b>ldap_count_values()</b>. The array of values returned can be freed by calling <b>ldap_value_free()</b>.</p>
<p>If the attribute values are binary in nature, and thus not suitable to be returned as an array of char *'s, the <b>ldap_get_values_len()</b> routine can be used instead. It takes the same parameters as <b>ldap_get_values()</b>, but returns a NULL-terminated array of pointers to berval structures, each containing the length of and a pointer to a value.</p>
<p>The number of values in the array can be counted by calling <b>ldap_count_values_len()</b>. The array of values returned can be freed by calling <b>ldap_value_free_len()</b>.</p> <h2>ERRORS</h2>
<p>If an error occurs in <b>ldap_get_values()</b> or <b>ldap_get_values_len()</b>, NULL is returned and the <b>ld_errno</b> field in the <i>ld</i> parameter is set to indicate the error. See <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3) for a description of possible error codes.</p> <h2>NOTES</h2>
<p>These routines dynamically allocate memory which the caller must free using the supplied routines.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_first_entry/">ldap_first_entry</a></b>(3), <b><a href="/docs/linux/man/3-ldap_first_attribute/">ldap_first_attribute</a></b>(3), <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
