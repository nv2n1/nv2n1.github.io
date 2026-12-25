---

title: "ldap_count_entries(3)"
name: "ldap_count_entries"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_count_entries/"
description: "ldap_first_entry, ldap_next_entry, ldap_count_entries – LDAP result entry parsing and counting routines"
---

<p>ldap_first_entry, ldap_next_entry, ldap_count_entries – LDAP result entry parsing and counting routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
int ldap_count_entries( LDAP *ld, LDAPMessage *result )
LDAPMessage *ldap_first_entry( LDAP *ld, LDAPMessage *result )
LDAPMessage *ldap_next_entry( LDAP *ld, LDAPMessage *entry )</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to parse results received from <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3) or the synchronous LDAP search operation routines <b><a href="/docs/linux/man/3-ldap_search_s/">ldap_search_s</a></b>(3) and <b><a href="/docs/linux/man/3-ldap_search_st/">ldap_search_st</a></b>(3).</p>
<p>The <b>ldap_first_entry()</b> routine is used to retrieve the first entry in a chain of search results. It takes the <i>result</i> as returned by a call to <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_search_s/">ldap_search_s</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_search_st/">ldap_search_st</a></b>(3) and returns a pointer to the first entry in the result.</p>
<p>This pointer should be supplied on a subsequent call to <b>ldap_next_entry()</b> to get the next entry, the result of which should be supplied to the next call to <b>ldap_next_entry()</b>, etc. <b>ldap_next_entry()</b> will return NULL when there are no more entries. The entries returned from these calls are used in calls to the routines described in <b><a href="/docs/linux/man/3-ldap_get_dn/">ldap_get_dn</a></b>(3), <b><a href="/docs/linux/man/3-ldap_first_attribute/">ldap_first_attribute</a></b>(3), <b><a href="/docs/linux/man/3-ldap_get_values/">ldap_get_values</a></b>(3), etc.</p>
<p>A count of the number of entries in the search result can be obtained by calling <b>ldap_count_entries()</b>.</p> <h2>ERRORS</h2>
<p>If an error occurs in <b>ldap_first_entry()</b> or <b>ldap_next_entry()</b>, NULL is returned and the ld_errno field in the <i>ld</i> parameter is set to indicate the error. If an error occurs in <b>ldap_count_entries()</b>, -1 is returned, and <b>ld_errno</b> is set appropriately. See <b><a href="/docs/linux/man/3-ldap_error/">ldap_error</a></b>(3) for a description of possible error codes.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3), <b><a href="/docs/linux/man/3-ldap_search/">ldap_search</a></b>(3), <b><a href="/docs/linux/man/3-ldap_first_attribute/">ldap_first_attribute</a></b>(3), <b><a href="/docs/linux/man/3-ldap_get_values/">ldap_get_values</a></b>(3), <b><a href="/docs/linux/man/3-ldap_get_dn/">ldap_get_dn</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
