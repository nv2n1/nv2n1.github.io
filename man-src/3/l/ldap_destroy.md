---

title: "ldap_destroy(3)"
name: "ldap_destroy"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_destroy/"
description: "ldap_dup, ldap_destroy – Duplicate and destroy LDAP session handles"
---

<p>ldap_dup, ldap_destroy – Duplicate and destroy LDAP session handles</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
LDAP *ldap_dup(
LDAP *old );
int ldap_destroy(
LDAP *old );</code></pre><h2>DESCRIPTION</h2>
<p><b>ldap_dup()</b> duplicates an existing LDAP (<b>LDAP *</b>) session handle. The new session handle may be used concurrently with the original session handle. In a threaded environment, different threads may execute concurrent requests on the same connection/session without fear of contamination. Each session handle manages its own private error results.</p>
<p><b>ldap_destroy()</b> destroys an existing session handle.</p>
<p>The <b>ldap_dup()</b> and <b>ldap_destroy()</b> functions are used in conjunction with a &quot;thread safe&quot; version of <b>libldap</b> to enable operation thread safe API calls, so that a single session may be simultaneously used across multiple threads with consistent error handling.</p>
<p>When a session is created through the use of one of the session creation functions including <b><a href="/docs/linux/man/3-ldap_open/">ldap_open</a></b>(3), <b><a href="/docs/linux/man/3-ldap_init/">ldap_init</a></b>(3), <b><a href="/docs/linux/man/3-ldap_initialize/">ldap_initialize</a></b>(3) or <b><a href="/docs/linux/man/3-ldap_init_fd/">ldap_init_fd</a></b>(3) an <b>LDAP *</b> session handle is returned to the application. The session handle may be shared amongst threads, however the error codes are unique to a session handle. Multiple threads performing different operations using the same session handle will result in inconsistent error codes and return values.</p>
<p>To prevent this confusion, <b>ldap_dup()</b> is used duplicate an existing session handle so that multiple threads can share the session, and maintain consistent error information and results.</p>
<p>The message queues for a session are shared between sibling session handles. Results of operations on a sibling session handles are accessible to all the sibling session handles. Applications desiring results associated with a specific operation should provide the appropriate msgid to <b>ldap_result()</b>. Applications should avoid calling <b>ldap_result()</b> with <b>LDAP_RES_ANY</b> as that may &quot;steal&quot; and return results in the calling thread that another operation in a different thread, using a different session handle, may require to complete.</p>
<p>When <b>ldap_unbind()</b> is called on a session handle with siblings, all the siblings become invalid.</p>
<p>Siblings must be destroyed using <b>ldap_destroy()</b>. Session handle resources associated with the original (<b>LDAP *</b>) will be freed when the last session handle is destroyed or when <b>ldap_unbind()</b> is called, if no other session handles currently exist.</p> <h2>ERRORS</h2>
<p>If an error occurs, <b>ldap_dup()</b> will return NULL and <i>errno</i> should be set appropriately. <b>ldap_destroy()</b> will directly return the LDAP code associated to the error (or <i>LDAP_SUCCESS</i> in case of success); <i>errno</i> should be set as well whenever appropriate.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap_open/">ldap_open</a></b>(3), <b><a href="/docs/linux/man/3-ldap_init/">ldap_init</a></b>(3), <b><a href="/docs/linux/man/3-ldap_initialize/">ldap_initialize</a></b>(3), <b><a href="/docs/linux/man/3-ldap_init_fd/">ldap_init_fd</a></b>(3), <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This work is based on the previously proposed <b>LDAP C API Concurrency Extensions</b> draft <b>(</b>draft-zeilenga-ldap-c-api-concurrency-00.txt<b>)</b> effort. <b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
