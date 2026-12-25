---

title: "ldap_result2error(3)"
name: "ldap_result2error"
section: "3"
letter: "l"
url: "/docs/linux/man/3-ldap_result2error/"
description: "ldap_perror, ld_errno, ldap_result2error, ldap_errlist, ldap_err2string – LDAP protocol error handling routines"
---

<p>ldap_perror, ld_errno, ldap_result2error, ldap_errlist, ldap_err2string – LDAP protocol error handling routines</p> <h2>LIBRARY</h2>
<p>OpenLDAP LDAP (libldap, -lldap)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ldap.h&gt;
char *ldap_err2string( int err );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ldap_err2string()</b> routine provides short description of the various codes returned by routines in this library. The returned string is a pointer to a static area that should not be modified.</p>
<p>These codes are either negative, indicating an API error code; positive, indicating an LDAP resultCode other than ´success' (0), or - zero, indicating both successful use of the API and the LDAP resultCode ´success' (0).</p>
<p>The code associated with an LDAP session is accessible using <b><a href="/docs/linux/man/3-ldap_get_option/">ldap_get_option</a></b>(3) and <b><a href="/docs/linux/man/3-ldap_set_option/">ldap_set_option</a></b>(3) with the <b>LDAP_OPT_RESULT_CODE</b> option (previously called <b>LDAP_OPT_ERROR_NUMBER</b>).</p>
 <h2>PROTOCOL RESULT CODES</h2>
<p>This section provides a partial list of protocol codes recognized by the library. As LDAP is extensible, additional values may be returned. A complete listing of <i>registered</i> LDAP result codes can be obtained from the <i>Internet Assigned Numbers Authority</i> &lt;http://www.iana.org&gt;.</p>

<dl> 
<dt><small>LDAP_SUCCESS</small></dt> 
<dd>The request was successful.</dd> 
<dt><small>LDAP_OPERATIONS_ERROR</small></dt> 
<dd>An operations error occurred.</dd> 
<dt><small>LDAP_PROTOCOL_ERROR</small></dt> 
<dd>A protocol violation was detected.</dd> 
<dt><small>LDAP_TIMELIMIT_EXCEEDED</small></dt> 
<dd>An LDAP time limit was exceeded.</dd> 
<dt><small>LDAP_SIZELIMIT_EXCEEDED</small></dt> 
<dd>An LDAP size limit was exceeded.</dd> 
<dt><small>LDAP_COMPARE_FALSE</small></dt> 
<dd>A compare operation returned false.</dd> 
<dt><small>LDAP_COMPARE_TRUE</small></dt> 
<dd>A compare operation returned true.</dd> 
<dt><small>LDAP_STRONG_AUTH_NOT_SUPPORTED</small></dt> 
<dd>The LDAP server does not support strong authentication.</dd> 
<dt><small>LDAP_STRONG_AUTH_REQUIRED</small></dt> 
<dd>Strong authentication is required for the operation.</dd> 
<dt><small>LDAP_PARTIAL_RESULTS</small></dt> 
<dd>Partial results only returned.</dd> 
<dt><small>LDAP_NO_SUCH_ATTRIBUTE</small></dt> 
<dd>The attribute type specified does not exist in the entry.</dd> 
<dt><small>LDAP_UNDEFINED_TYPE</small></dt> 
<dd>The attribute type specified is invalid.</dd> 
<dt><small>LDAP_INAPPROPRIATE_MATCHING</small></dt> 
<dd>Filter type not supported for the specified attribute.</dd> 
<dt><small>LDAP_CONSTRAINT_VIOLATION</small></dt> 
<dd>An attribute value specified violates some constraint (e.g., a postalAddress has too many lines, or a line that is too long).</dd> 
<dt><small>LDAP_TYPE_OR_VALUE_EXISTS</small></dt> 
<dd>An attribute type or attribute value specified already exists in the entry.</dd> 
<dt><small>LDAP_INVALID_SYNTAX</small></dt> 
<dd>An invalid attribute value was specified.</dd> 
<dt><small>LDAP_NO_SUCH_OBJECT</small></dt> 
<dd>The specified object does not exist in The Directory.</dd> 
<dt><small>LDAP_ALIAS_PROBLEM</small></dt> 
<dd>An alias in The Directory points to a nonexistent entry.</dd> 
<dt><small>LDAP_INVALID_DN_SYNTAX</small></dt> 
<dd>A syntactically invalid DN was specified.</dd> 
<dt><small>LDAP_IS_LEAF</small></dt> 
<dd>The object specified is a leaf.</dd> 
<dt><small>LDAP_ALIAS_DEREF_PROBLEM</small></dt> 
<dd>A problem was encountered when dereferencing an alias.</dd> 
<dt><small>LDAP_INAPPROPRIATE_AUTH</small></dt> 
<dd>Inappropriate authentication was specified (e.g., LDAP_AUTH_SIMPLE was specified and the entry does not have a userPassword attribute).</dd> 
<dt><small>LDAP_INVALID_CREDENTIALS</small></dt> 
<dd>Invalid credentials were presented (e.g., the wrong password).</dd> 
<dt><small>LDAP_INSUFFICIENT_ACCESS</small></dt> 
<dd>The user has insufficient access to perform the operation.</dd> 
<dt><small>LDAP_BUSY</small></dt> 
<dd>The DSA is busy.</dd> 
<dt><small>LDAP_UNAVAILABLE</small></dt> 
<dd>The DSA is unavailable.</dd> 
<dt><small>LDAP_UNWILLING_TO_PERFORM</small></dt> 
<dd>The DSA is unwilling to perform the operation.</dd> 
<dt><small>LDAP_LOOP_DETECT</small></dt> 
<dd>A loop was detected.</dd> 
<dt><small>LDAP_NAMING_VIOLATION</small></dt> 
<dd>A naming violation occurred.</dd> 
<dt><small>LDAP_OBJECT_CLASS_VIOLATION</small></dt> 
<dd>An object class violation occurred (e.g., a &quot;must&quot; attribute was missing from the entry).</dd> 
<dt><small>LDAP_NOT_ALLOWED_ON_NONLEAF</small></dt> 
<dd>The operation is not allowed on a nonleaf object.</dd> 
<dt><small>LDAP_NOT_ALLOWED_ON_RDN</small></dt> 
<dd>The operation is not allowed on an RDN.</dd> 
<dt><small>LDAP_ALREADY_EXISTS</small></dt> 
<dd>The entry already exists.</dd> 
<dt><small>LDAP_NO_OBJECT_CLASS_MODS</small></dt> 
<dd>Object class modifications are not allowed.</dd> 
<dt><small>LDAP_OTHER</small></dt> 
<dd>An unknown error occurred.  </dd>
</dl> <h2>API ERROR CODES</h2>
<p>This section provides a complete list of API error codes recognized by the library. Note that LDAP_SUCCESS indicates success of an API call in addition to representing the return of the LDAP ´success' resultCode.</p>

<dl> 
<dt><small>LDAP_SERVER_DOWN</small></dt> 
<dd>The LDAP library can't contact the LDAP server.</dd> 
<dt><small>LDAP_LOCAL_ERROR</small></dt> 
<dd>Some local error occurred. This is usually a failed dynamic memory allocation.</dd> 
<dt><small>LDAP_ENCODING_ERROR</small></dt> 
<dd>An error was encountered encoding parameters to send to the LDAP server.</dd> 
<dt><small>LDAP_DECODING_ERROR</small></dt> 
<dd>An error was encountered decoding a result from the LDAP server.</dd> 
<dt><small>LDAP_TIMEOUT</small></dt> 
<dd>A timelimit was exceeded while waiting for a result.</dd> 
<dt><small>LDAP_AUTH_UNKNOWN</small></dt> 
<dd>The authentication method specified to ldap_bind() is not known.</dd> 
<dt><small>LDAP_FILTER_ERROR</small></dt> 
<dd>An invalid filter was supplied to ldap_search() (e.g., unbalanced parentheses).</dd> 
<dt><small>LDAP_PARAM_ERROR</small></dt> 
<dd>An ldap routine was called with a bad parameter.</dd> 
<dt><small>LDAP_NO_MEMORY</small></dt> 
<dd>An memory allocation (e.g., <a href="/docs/linux/man/3-malloc/">malloc</a>(3) or other dynamic memory allocator) call failed in an ldap library routine.</dd> 
<dt><small>LDAP_USER_CANCELED</small></dt> 
<dd>Indicates the user cancelled the operation.</dd> 
<dt><small>LDAP_CONNECT_ERROR</small></dt> 
<dd>Indicates a connection problem.</dd> 
<dt><small>LDAP_NOT_SUPPORTED</small></dt> 
<dd>Indicates the routine was called in a manner not supported by the library.</dd> 
<dt><small>LDAP_CONTROL_NOT_FOUND</small></dt> 
<dd>Indicates the control provided is unknown to the client library.</dd> 
<dt><small>LDAP_NO_RESULTS_RETURNED</small></dt> 
<dd>Indicates no results returned.</dd> 
<dt><small>LDAP_MORE_RESULTS_TO_RETURN</small></dt> 
<dd>Indicates more results could be returned.</dd> 
<dt><small>LDAP_CLIENT_LOOP</small></dt> 
<dd>Indicates the library has detected a loop in its processing.</dd> 
<dt><small>LDAP_REFERRAL_LIMIT_EXCEEDED</small></dt> 
<dd>Indicates the referral limit has been exceeded.  </dd>
</dl> <h2>DEPRECATED</h2>
<p>Deprecated interfaces generally remain in the library. The macro LDAP_DEPRECATED can be defined to a non-zero value (e.g., -DLDAP_DEPRECATED=1) when compiling program designed to use deprecated interfaces. It is recommended that developers writing new programs, or updating old programs, avoid use of deprecated interfaces. Over time, it is expected that documentation (and, eventually, support) for deprecated interfaces to be eliminated.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ldap/">ldap</a></b>(3),</p> <h2>ACKNOWLEDGEMENTS</h2>
<p><b>OpenLDAP Software</b> is developed and maintained by The OpenLDAP Project &lt;http://www.openldap.org/&gt;. <b>OpenLDAP Software</b> is derived from the University of Michigan LDAP 3.3 Release.</p>
