---

title: "ldap_count_references(3)"
name: "ldap_count_references"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_count_references/"
description: "ldap_first_reference, ldap_next_reference, ldap_count_references – Stepping through continuation references in a result chain"
---

<p>ldap_first_reference, ldap_next_reference, ldap_count_references – Stepping through continuation references in a result chain</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
int ldap_count_references( LDAP *ld, LDAPMessage *result )
LDAPMessage *ldap_first_reference( LDAP *ld, LDAPMessage *result )
LDAPMessage *ldap_next_reference( LDAP *ld, LDAPMessage *reference )</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to step through the continuation references in a result chain received from <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3) or the synchronous LDAP search operation routines.</p>
<p>The <b>ldap_first_reference()</b> routine is used to retrieve the first reference message in a result chain. It takes the <i>result</i> as returned by a call to <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-ldap_search_s/">ldap_search_s</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_search_st/">ldap_search_st</a></b>(3) and returns a pointer to the first reference message in the result chain.</p>
<p>This pointer should be supplied on a subsequent call to <b>ldap_next_reference()</b> to get the next reference message, the result of which should be supplied to the next call to <b>ldap_next_reference()</b>, etc. <b>ldap_next_reference()</b> will return NULL when there are no more reference messages. The reference messages returned from these calls are used by <b><a href="/docs/linux/man/3-ldap_parse_reference/">ldap_parse_reference</a></b>(3) to extract referrals and controls.</p>
<p>A count of the number of reference messages in the search result can be obtained by calling <b>ldap_count_references()</b>. It can also be used to count the number of reference messages remaining in a result chain.</p> <h2>ERRORS</h2>
<p>If an error occurs in <b>ldap_first_reference()</b> or <b>ldap_next_reference()</b>, NULL is returned. If an error occurs in <b>ldap_count_references()</b>, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3), <b><a href="/docs/linux/man/3-ldap_search/">ldap_search</a></b>(3), <b><a href="/docs/linux/man/3-ldap_parse_reference/">ldap_parse_reference</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
