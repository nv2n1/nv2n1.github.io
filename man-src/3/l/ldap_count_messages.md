---

title: "ldap_count_messages(3)"
name: "ldap_count_messages"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_count_messages/"
description: "ldap_first_message, ldap_next_message, ldap_count_messages – Stepping through messages in a result chain"
---

<p>ldap_first_message, ldap_next_message, ldap_count_messages – Stepping through messages in a result chain</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
int ldap_count_messages( LDAP *ld, LDAPMessage *result )
LDAPMessage *ldap_first_message( LDAP *ld, LDAPMessage *result )
LDAPMessage *ldap_next_message( LDAP *ld, LDAPMessage *message )</code></pre><h2>DESCRIPTION</h2>
<p>These routines are used to step through the messages in a result chain received from <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3)<b>.</b> For search operations, the result chain can contain referral, entry and result messages. The <b><a href="/docs/linux/man/3-ldap_msgtype/">ldap_msgtype</a></b>(3) function can be used to distinguish between the different message types.</p>
<p>The <b>ldap_first_message()</b> routine is used to retrieve the first message in a result chain. It takes the <i>result</i> as returned by a call to <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-ldap_search_s/">ldap_search_s</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_search_st/">ldap_search_st</a></b>(3) and returns a pointer to the first message in the result chain.</p>
<p>This pointer should be supplied on a subsequent call to <b>ldap_next_message()</b> to get the next message, the result of which should be supplied to the next call to <b>ldap_next_message()</b>, etc. <b>ldap_next_message()</b> will return NULL when there are no more messages.</p>
<p>These functions are useful when using routines like <b><a href="/docs/linux/man/3-ldap_parse_result/">ldap_parse_result</a></b>(3) that only operate on the first result in the chain.</p>
<p>A count of the number of messages in the result chain can be obtained by calling <b>ldap_count_messages()</b>. It can also be used to count the number of remaining messages in a chain if called with a message, entry or reference returned by <b>ldap_first_message() ,</b> <b>ldap_next_message() ,</b> <b><a href="/docs/linux/man/3-ldap_first_entry/">ldap_first_entry</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-ldap_next_entry/">ldap_next_entry</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-ldap_first_reference/">ldap_first_reference</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-ldap_next_reference/">ldap_next_reference</a></b>(3)<b>.</b></p> <h2>ERRORS</h2>
<p>If an error occurs in <b>ldap_first_message()</b> or <b>ldap_next_message()</b>, NULL is returned. If an error occurs in <b>ldap_count_messages()</b>, -1 is returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3), <b><a href="/docs/linux/man/3-ldap_search/">ldap_search</a></b>(3), <b><a href="/docs/linux/man/3-ldap_result/">ldap_result</a></b>(3), <b><a href="/docs/linux/man/3-ldap_parse_result/">ldap_parse_result</a></b>(3), <b><a href="/docs/linux/man/3-ldap_first_entry/">ldap_first_entry</a></b>(3), <b><a href="/docs/linux/man/3-ldap_first_reference/">ldap_first_reference</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
