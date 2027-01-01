---
title: "Net::LDAP::Constant(3)"
name: "net-ldap-constant"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-constant/"
description: "Net::LDAP::Constant – Constants for use with Net::LDAP"
---

<p>Net::LDAP::Constant – Constants for use with Net::LDAP</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP qw(LDAP_SUCCESS LDAP_PROTOCOL_ERROR);</code></pre><h2>DESCRIPTION</h2>
<p><b>Net::LDAP::Constant</b> exports constants, technically: constant subroutines, for the LDAP status codes and OIDs listed in the sections below.</p>
<p>In addition to exporting individual constants, the following tags can be used to export groups of constants.</p>
<dl> 
<dt>:all</dt> 
<dd>Export all constants known to &quot;Net::LDAP::Constant&quot;.</dd> 
<dt>&quot;:codes&quot;</dt> 
<dd>Export all LDAP status codes mentioned in the section &quot;Protocol Constants&quot;.</dd> 
<dt>&quot;:controls&quot;</dt> 
<dd>Export all &quot;LDAP_CONTROL_*&quot; constants.</dd> 
<dt>&quot;:extensions&quot;</dt> 
<dd>Export all &quot;LDAP_EXTENSION_*&quot; constants.</dd> 
<dt>&quot;:features&quot;</dt> 
<dd>Export all &quot;LDAP_FEATURE_*&quot; constants.</dd> 
<dt>&quot;:capabilities&quot;</dt> 
<dd>Export all &quot;LDAP_CAP_*&quot; constants.</dd>
</dl> <h3>Protocol Constants</h3>
<dl> 
<dt>LDAP_SUCCESS (0)</dt> 
<dd>Operation completed without error</dd> 
<dt>LDAP_OPERATIONS_ERROR (1)</dt> 
<dd>Server encountered an internal error</dd> 
<dt>LDAP_PROTOCOL_ERROR (2)</dt> 
<dd>Unrecognized version number or incorrect PDU structure</dd> 
<dt>LDAP_TIMELIMIT_EXCEEDED (3)</dt> 
<dd>The time limit on a search operation has been exceeded</dd> 
<dt>LDAP_SIZELIMIT_EXCEEDED (4)</dt> 
<dd>The maximum number of search results to return has been exceeded.</dd> 
<dt>LDAP_COMPARE_FALSE (5)</dt> 
<dd>This code is returned when a compare request completes and the attribute value given is not in the entry specified</dd> 
<dt>LDAP_COMPARE_TRUE (6)</dt> 
<dd>This code is returned when a compare request completes and the attribute value given is in the entry specified</dd> 
<dt>LDAP_AUTH_METHOD_NOT_SUPPORTED (7)</dt> 
<dd>Unrecognized SASL mechanism name</dd> 
<dt>LDAP_STRONG_AUTH_NOT_SUPPORTED (7)</dt> 
<dd>Unrecognized SASL mechanism name</dd> 
<dt>LDAP_STRONG_AUTH_REQUIRED (8)</dt> 
<dd>The server requires authentication be performed with a SASL mechanism</dd> 
<dt>LDAP_PARTIAL_RESULTS (9)</dt> 
<dd>Returned to version 2 clients when a referral is returned. The response will contain a list of URLs for other servers.</dd> 
<dt>LDAP_REFERRAL (10)</dt> 
<dd>The server is referring the client to another server. The response will contain a list of URLs</dd> 
<dt>LDAP_ADMIN_LIMIT_EXCEEDED (11)</dt> 
<dd>The server has exceed the maximum number of entries to search while gathering a list of search result candidates</dd> 
<dt>LDAP_UNAVAILABLE_CRITICAL_EXT (12)</dt> 
<dd>A control or matching rule specified in the request is not supported by the server</dd> 
<dt>LDAP_CONFIDENTIALITY_REQUIRED (13)</dt> 
<dd>This result code is returned when confidentiality is required to perform a given operation</dd> 
<dt>LDAP_SASL_BIND_IN_PROGRESS (14)</dt> 
<dd>The server requires the client to send a new bind request, with the same SASL mechanism, to continue the authentication process</dd> 
<dt>LDAP_NO_SUCH_ATTRIBUTE (16)</dt> 
<dd>The request referenced an attribute that does not exist</dd> 
<dt>LDAP_UNDEFINED_TYPE (17)</dt> 
<dd>The request contains an undefined attribute type</dd> 
<dt>LDAP_INAPPROPRIATE_MATCHING (18)</dt> 
<dd>An extensible matching rule in the given filter does not apply to the specified attribute</dd> 
<dt>LDAP_CONSTRAINT_VIOLATION (19)</dt> 
<dd>The request contains a value which does not meet with certain constraints. This result can be returned as a consequence of</dd>
</dl> <ul> <li>The request was to add or modify a user password, and the password fails to meet the criteria the server is configured to check. This could be that the password is too short, or a recognizable word (e.g. it matches one of the attributes in the users entry) or it matches a previous password used by the same user.</li> <li>The request is a bind request to a user account that has been locked</li>
</ul> 
<dl> 
<dt>LDAP_TYPE_OR_VALUE_EXISTS (20)</dt> 
<dd>The request attempted to add an attribute type or value that already exists</dd> 
<dt>LDAP_INVALID_SYNTAX (21)</dt> 
<dd>Some part of the request contained an invalid syntax. It could be a search with an invalid filter or a request to modify the schema and the given schema has a bad syntax.</dd> 
<dt>LDAP_NO_SUCH_OBJECT (32)</dt> 
<dd>The server cannot find an object specified in the request</dd> 
<dt>LDAP_ALIAS_PROBLEM (33)</dt> 
<dd>Server encountered a problem while attempting to dereference an alias</dd> 
<dt>LDAP_INVALID_DN_SYNTAX (34)</dt> 
<dd>The request contained an invalid DN</dd> 
<dt>LDAP_IS_LEAF (35)</dt> 
<dd>The specified entry is a leaf entry</dd> 
<dt>LDAP_ALIAS_DEREF_PROBLEM (36)</dt> 
<dd>Server encountered a problem while attempting to dereference an alias</dd> 
<dt>LDAP_PROXY_AUTHZ_FAILURE (47)</dt> 
<dd>The user bound is not authorized to assume the requested identity.</dd> 
<dt>LDAP_INAPPROPRIATE_AUTH (48)</dt> 
<dd>The server requires the client which had attempted to bind anonymously or without supplying credentials to provide some form of credentials</dd> 
<dt>LDAP_INVALID_CREDENTIALS (49)</dt> 
<dd>The wrong password was supplied or the SASL credentials could not be processed</dd> 
<dt>LDAP_INSUFFICIENT_ACCESS (50)</dt> 
<dd>The client does not have sufficient access to perform the requested operation</dd> 
<dt>LDAP_BUSY (51)</dt> 
<dd>The server is too busy to perform requested operation</dd> 
<dt>LDAP_UNAVAILABLE (52)</dt> 
<dd>The server in unavailable to perform the request, or the server is shutting down</dd> 
<dt>LDAP_UNWILLING_TO_PERFORM (53)</dt> 
<dd>The server is unwilling to perform the requested operation</dd> 
<dt>LDAP_LOOP_DETECT (54)</dt> 
<dd>The server was unable to perform the request due to an internal loop detected</dd> 
<dt>LDAP_SORT_CONTROL_MISSING (60)</dt> 
<dd>The search contained a &quot;virtual list view&quot; control, but not a server-side sorting control, which is required when a &quot;virtual list view&quot; is given.</dd> 
<dt>LDAP_INDEX_RANGE_ERROR (61)</dt> 
<dd>The search contained a control for a &quot;virtual list view&quot; and the results exceeded the range specified by the requested offsets.</dd> 
<dt>LDAP_NAMING_VIOLATION (64)</dt> 
<dd>The request violates the structure of the DIT</dd> 
<dt>LDAP_OBJECT_CLASS_VIOLATION (65)</dt> 
<dd>The request specifies a change to an existing entry or the addition of a new entry that does not comply with the servers schema</dd> 
<dt>LDAP_NOT_ALLOWED_ON_NONLEAF (66)</dt> 
<dd>The requested operation is not allowed on an entry that has child entries</dd> 
<dt>LDAP_NOT_ALLOWED_ON_RDN (67)</dt> 
<dd>The requested operation ill affect the RDN of the entry</dd> 
<dt>LDAP_ALREADY_EXISTS (68)</dt> 
<dd>The client attempted to add an entry that already exists. This can occur as a result of</dd>
</dl> <ul> <li>An add request was submitted with a DN that already exists</li> <li>A modify DN requested was submitted, where the requested new DN already exists</li> <li>The request is adding an attribute to the schema and an attribute with the given OID or name already exists</li>
</ul> 
<dl> 
<dt>LDAP_NO_OBJECT_CLASS_MODS (69)</dt> 
<dd>Request attempt to modify the object class of an entry that should not be modified</dd> 
<dt>LDAP_RESULTS_TOO_LARGE (70)</dt> 
<dd>The results of the request are to large</dd> 
<dt>LDAP_AFFECTS_MULTIPLE_DSAS (71)</dt> 
<dd>The requested operation needs to be performed on multiple servers where the requested operation is not permitted</dd> 
<dt>LDAP_VLV_ERROR (76)</dt> 
<dd>A VLV error has occurred</dd> 
<dt>LDAP_OTHER (80)</dt> 
<dd>An unknown error has occurred</dd> 
<dt>LDAP_SERVER_DOWN (81)</dt> 
<dd>&quot;Net::LDAP&quot; cannot establish a connection or the connection has been lost</dd> 
<dt>LDAP_LOCAL_ERROR (82)</dt> 
<dd>An error occurred in &quot;Net::LDAP&quot;</dd> 
<dt>LDAP_ENCODING_ERROR (83)</dt> 
<dd>&quot;Net::LDAP&quot; encountered an error while encoding the request packet that would have been sent to the server</dd> 
<dt>LDAP_DECODING_ERROR (84)</dt> 
<dd>&quot;Net::LDAP&quot; encountered an error while decoding a response packet from the server.</dd> 
<dt>LDAP_TIMEOUT (85)</dt> 
<dd>&quot;Net::LDAP&quot; timeout while waiting for a response from the server</dd> 
<dt>LDAP_AUTH_UNKNOWN (86)</dt> 
<dd>The method of authentication requested in a bind request is unknown to the server</dd> 
<dt>LDAP_FILTER_ERROR (87)</dt> 
<dd>An error occurred while encoding the given search filter.</dd> 
<dt>LDAP_USER_CANCELED (88)</dt> 
<dd>The user canceled the operation</dd> 
<dt>LDAP_PARAM_ERROR (89)</dt> 
<dd>An invalid parameter was specified</dd> 
<dt>LDAP_NO_MEMORY (90)</dt> 
<dd>Out of memory error</dd> 
<dt>LDAP_CONNECT_ERROR (91)</dt> 
<dd>A connection to the server could not be established</dd> 
<dt>LDAP_NOT_SUPPORTED (92)</dt> 
<dd>An attempt has been made to use a feature not supported by Net::LDAP</dd> 
<dt>LDAP_CONTROL_NOT_FOUND (93)</dt> 
<dd>The controls required to perform the requested operation were not found.</dd> 
<dt>LDAP_NO_RESULTS_RETURNED (94)</dt> 
<dd>No results were returned from the server.</dd> 
<dt>LDAP_MORE_RESULTS_TO_RETURN (95)</dt> 
<dd>There are more results in the chain of results.</dd> 
<dt>LDAP_CLIENT_LOOP (96)</dt> 
<dd>A loop has been detected. For example when following referrals.</dd> 
<dt>LDAP_REFERRAL_LIMIT_EXCEEDED (97)</dt> 
<dd>The referral hop limit has been exceeded.</dd> 
<dt>LDAP_CANCELED (118)</dt> 
<dd>Operation was canceled</dd> 
<dt>LDAP_NO_SUCH_OPERATION (119)</dt> 
<dd>Server has no knowledge of the operation requested for cancellation</dd> 
<dt>LDAP_TOO_LATE (120)</dt> 
<dd>Too late to cancel the outstanding operation</dd> 
<dt>LDAP_CANNOT_CANCEL (121)</dt> 
<dd>The identified operation does not support cancellation or the cancel operation cannot be performed</dd> 
<dt>LDAP_ASSERTION_FAILED (122)</dt> 
<dd>An assertion control given in the LDAP operation evaluated to false causing the operation to not be performed.</dd> 
<dt>LDAP_SYNC_REFRESH_REQUIRED (4096)</dt> 
<dd>Refresh Required.</dd>
</dl> <h3>Control OIDs</h3>
<p><b>Control OIDs</b> identify LDAP Controls.</p>
<p>By announcing the respective OIDs in the operational attribute &quot;supportedControls&quot; of the Root DSE an LDAP server indicates which LDAP Controls it supports.</p>
<dl> 
<dt>LDAP_CONTROL_SORTREQUEST (1.2.840.113556.1.4.473)</dt> 
<dd>See Net::LDAP::Control::Sort.</dd> 
<dt>LDAP_CONTROL_SORTRESULT (1.2.840.113556.1.4.474)</dt> 
 
<dt>LDAP_CONTROL_SORTRESPONSE (1.2.840.113556.1.4.474)</dt> 
<dd>See Net::LDAP::Control::SortResult.</dd> 
<dt>LDAP_CONTROL_VLVREQUEST (2.16.840.1.113730.3.4.9)</dt> 
<dd>See Net::LDAP::Control::VLV.</dd> 
<dt>LDAP_CONTROL_VLVRESPONSE (2.16.840.1.113730.3.4.10)</dt> 
<dd>See Net::LDAP::Control::VLVResponse.</dd> 
<dt>LDAP_CONTROL_PROXYAUTHORIZATION (2.16.840.1.113730.3.4.18)</dt> 
 
<dt>LDAP_CONTROL_PROXYAUTHENTICATION (2.16.840.1.113730.3.4.18)</dt> 
<dd>See Net::LDAP::Control::ProxyAuth.</dd> 
<dt>LDAP_CONTROL_PAGED (1.2.840.113556.1.4.319)</dt> 
<dd>See Net::LDAP::Control::Paged.</dd> 
<dt>LDAP_CONTROL_TREE_DELETE (1.2.840.113556.1.4.805)</dt> 
<dd>See Net::LDAP::Control::TreeDelete.</dd> 
<dt>LDAP_CONTROL_MATCHEDVALS (1.2.826.0.1.3344810.2.2)</dt> 
<dd>Outdated OID mentioned in predecessors to RFC 3876. Superseded by &quot;LDAP_CONTROL_MATCHEDVALUES&quot;.</dd> 
<dt>LDAP_CONTROL_MATCHEDVALUES (1.2.826.0.1.3344810.2.3)</dt> 
<dd>See Net::LDAP::Control::MatchedValues.</dd> 
<dt>LDAP_CONTROL_MANAGEDSAIT (2.16.840.1.113730.3.4.2)</dt> 
<dd>See Net::LDAP::Control::ManageDsaIT.</dd> 
<dt>LDAP_CONTROL_PERSISTENTSEARCH (2.16.840.1.113730.3.4.3)</dt> 
<dd>See Net::LDAP::Control::PersistentSearch.</dd> 
<dt>LDAP_CONTROL_ENTRYCHANGE (2.16.840.1.113730.3.4.7)</dt> 
<dd>See Net::LDAP::Control::EntryChange.</dd> 
<dt>LDAP_CONTROL_PWEXPIRED (2.16.840.1.113730.3.4.4)</dt> 
 
<dt>LDAP_CONTROL_PWEXPIRING (2.16.840.1.113730.3.4.5)</dt> 
 
<dt>LDAP_CONTROL_REFERRALS (1.2.840.113556.1.4.616)</dt> 
 
<dt>LDAP_CONTROL_RELAX (1.3.6.1.4.1.4203.666.5.12)</dt> 
<dd>See Net::LDAP::Control::Relax.</dd> 
<dt>LDAP_CONTROL_PASSWORDPOLICY (1.3.6.1.4.1.42.2.27.8.5.1)</dt> 
<dd>See Net::LDAP::Control::PasswordPolicy.</dd> 
<dt>LDAP_CONTROL_PERMISSIVEMODIFY (1.2.840.113556.1.4.1413)</dt> 
 
<dt>LDAP_CONTROL_PREREAD (1.3.6.1.1.13.1)</dt> 
<dd>See Net::LDAP::Control::PreRead.</dd> 
<dt>LDAP_CONTROL_POSTREAD (1.3.6.1.1.13.2)</dt> 
<dd>See Net::LDAP::Control::PostRead.</dd> 
<dt>LDAP_CONTROL_ASSERTION (1.3.6.1.1.12)</dt> 
<dd>See Net::LDAP::Control::Assertion.</dd> 
<dt>LDAP_CONTROL_DONTUSECOPY (1.3.6.1.1.22)</dt> 
<dd>See Net::LDAP::Control::DontUseCopy.</dd> 
<dt>LDAP_CONTROL_NOOP (1.3.6.1.4.1.4203.666.5.2)</dt> 
<dd>See Net::LDAP::Control::NoOp.</dd> 
<dt>LDAP_CONTROL_SUBENTRIES (1.3.6.1.4.1.4203.1.10.1)</dt> 
<dd>See Net::LDAP::Control::Subentries.</dd> 
<dt>LDAP_CONTROL_SYNC (1.3.6.1.4.1.4203.1.9.1.1)</dt> 
<dd>See Net::LDAP::Control::SyncRequest.</dd> 
<dt>LDAP_CONTROL_SYNC_STATE (1.3.6.1.4.1.4203.1.9.1.2)</dt> 
<dd>See Net::LDAP::Control::SyncState.</dd> 
<dt>LDAP_CONTROL_SYNC_DONE (1.3.6.1.4.1.4203.1.9.1.3)</dt> 
<dd>See Net::LDAP::Control::SyncDone.</dd> 
<dt>LDAP_SYNC_INFO (1.3.6.1.4.1.4203.1.9.1.4)</dt> 

</dl> <h3>Control constants</h3>
<dl> 
<dt>LDAP_PP_PASSWORD_EXPIRED (0) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The account's password has expired.</dd> 
<dt>LDAP_PP_ACCOUNT_LOCKED (1) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The account is locked.</dd> 
<dt>LDAP_PP_CHANGE_AFTER_RESET (2) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The account's password has been reset and now must be changed.</dd> 
<dt>LDAP_PP_PASSWORD_MOD_NOT_ALLOWED (3) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The account's password may not be modified.</dd> 
<dt>LDAP_PP_MUST_SUPPLY_OLD_PASSWORD (4) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The old password must also be supplied when setting a new password.</dd> 
<dt>LDAP_PP_INSUFFICIENT_PASSWORD_QUALITY (5) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The new password was not of sufficient quality.</dd> 
<dt>LDAP_PP_PASSWORD_TOO_SHORT (6) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The new password was too short.</dd> 
<dt>LDAP_PP_PASSWORD_TOO_YOUNG (7) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The previous password was changed too recently.</dd> 
<dt>LDAP_PP_PASSWORD_IN_HISTORY (8) [LDAP_CONTROL_PASSWORDPOLICY]</dt> 
<dd>The new password was used too recently.</dd> 
<dt>LDAP_SYNC_NONE (0) [LDAP_CONTROL_SYNC]</dt> 
 
<dt>LDAP_SYNC_REFRESH_ONLY (1) [LDAP_CONTROL_SYNC]</dt> 
 
<dt>LDAP_SYNC_RESERVED (2) [LDAP_CONTROL_SYNC]</dt> 
 
<dt>LDAP_SYNC_REFRESH_AND_PERSIST (3) [LDAP_CONTROL_SYNC]</dt> 
 
<dt>LDAP_SYNC_REFRESH_PRESENTS (0) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_SYNC_REFRESH_DELETES (1) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_TAG_SYNC_NEW_COOKIE (0x80) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_TAG_SYNC_REFRESH_DELETE (0xa1) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_TAG_SYNC_REFRESH_PRESENT (0xa2) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_TAG_SYNC_ID_SET (0xa3) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_TAG_SYNC_COOKIE (0x04) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_TAG_REFRESHDELETES (0x01) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_TAG_REFRESHDONE (0x01) [LDAP_SYNC_INFO]</dt> 
 
<dt>LDAP_TAG_RELOAD_HINT (0x01) [LDAP_CONTROL_SYNC]</dt> 
 
<dt>LDAP_SYNC_PRESENT (0) [LDAP_CONTROL_SYNC_STATE]</dt> 
 
<dt>LDAP_SYNC_ADD (1) [LDAP_CONTROL_SYNC_STATE]</dt> 
 
<dt>LDAP_SYNC_MODIFY (2) [LDAP_CONTROL_SYNC_STATE]</dt> 
 
<dt>LDAP_SYNC_DELETE (3) [LDAP_CONTROL_SYNC_STATE]</dt> 

</dl>
<p><i>Active Directory Control OIDs</i></p>
<p>See section <i>LDAP Extended Controls</i> in &lt;https://winprotocoldoc.blob.core.windows.net/productionwindowsarchives/MS-ADTS/[MS-ADTS].pdf&gt;.</p>
<dl> 
<dt>LDAP_CONTROL_SHOW_DELETED (1.2.840.113556.1.4.417)</dt> 
 
<dt>LDAP_CONTROL_CROSSDOMAIN_MOVE (1.2.840.113556.1.4.521)</dt> 
 
<dt>LDAP_CONTROL_SERVER_NOTIFICATION (1.2.840.113556.1.4.528)</dt> 
 
<dt>LDAP_CONTROL_EXTENDED_DN (1.2.840.113556.1.4.529)</dt> 
 
<dt>LDAP_CONTROL_LAZY_COMMIT (1.2.840.113556.1.4.619)</dt> 
 
<dt>LDAP_CONTROL_SD_FLAGS (1.2.840.113556.1.4.801)</dt> 
 
<dt>LDAP_CONTROL_RANGE_OPTION (1.2.840.113556.1.4.802)</dt> 
 
<dt>LDAP_CONTROL_DIRSYNC (1.2.840.113556.1.4.841)</dt> 
 
<dt>LDAP_CONTROL_GET_STATS (1.2.840.113556.1.4.970)</dt> 
 
<dt>LDAP_CONTROL_VERIFY_NAME (1.2.840.113556.1.4.1338)</dt> 
 
<dt>LDAP_CONTROL_DOMAIN_SCOPE (1.2.840.113556.1.4.1339)</dt> 
 
<dt>LDAP_CONTROL_SEARCH_OPTIONS (1.2.840.113556.1.4.1340)</dt> 
 
<dt>LDAP_CONTROL_RODC_DCPROMO (1.2.840.113556.1.4.1341)</dt> 
 
<dt>LDAP_CONTROL_ASQ (1.2.840.113556.1.4.1504)</dt> 
 
<dt>LDAP_CONTROL_QUOTA_CONTROL (1.2.840.113556.1.4.1852)</dt> 
 
<dt>LDAP_CONTROL_SHUTDOWN_NOTIFY (1.2.840.113556.1.4.1907)</dt> 
 
<dt>LDAP_CONTROL_RANGE_RETRIEVAL_NOERR (1.2.840.113556.1.4.1948)</dt> 
 
<dt>LDAP_CONTROL_FORCE_UPDATE (1.2.840.113556.1.4.1974)</dt> 
 
<dt>LDAP_CONTROL_DN_INPUT (1.2.840.113556.1.4.2026)</dt> 
 
<dt>LDAP_CONTROL_SHOW_RECYCLED (1.2.840.113556.1.4.2064)</dt> 
 
<dt>LDAP_CONTROL_SHOW_DEACTIVATED_LINK (1.2.840.113556.1.4.2065)</dt> 
 
<dt>LDAP_CONTROL_POLICY_HINTS_DEPRECATED (1.2.840.113556.1.4.2066)</dt> 
 
<dt>LDAP_CONTROL_DIRSYNC_EX (1.2.840.113556.1.4.2090)</dt> 
 
<dt>LDAP_CONTROL_TREE_DELETE_EX (1.2.840.113556.1.4.2204)</dt> 
 
<dt>LDAP_CONTROL_UPDATE_STATS (1.2.840.113556.1.4.2205)</dt> 
 
<dt>LDAP_CONTROL_SEARCH_HINTS (1.2.840.113556.1.4.2206)</dt> 
 
<dt>LDAP_CONTROL_EXPECTED_ENTRY_COUNT (1.2.840.113556.1.4.2211)</dt> 
 
<dt>LDAP_CONTROL_POLICY_HINTS (1.2.840.113556.1.4.2239)</dt> 
 
<dt>LDAP_CONTROL_SET_OWNER (1.2.840.113556.1.4.2255)</dt> 
 
<dt>LDAP_CONTROL_BYPASS_QUOTA (1.2.840.113556.1.4.2256)</dt> 
 
<dt>LDAP_CONTROL_LINK_TTL (1.2.840.113556.1.4.2309)</dt> 
 
<dt>LDAP_CONTROL_SET_CORRELATION_ID (1.2.840.113556.1.4.2330)</dt> 
 
<dt>LDAP_CONTROL_THREAD_TRACE_OVERRIDE (1.2.840.113556.1.4.2354)</dt> 

</dl> <h3>Extension OIDs</h3>
<p><b>Extension OIDs</b> identify LDAP Extended operations.</p>
<p>By announcing the respective OIDs in the operational attribute &quot;supportedExtension&quot; of the Root DSE an LDAP server indicates which LDAP Extended operations it supports.</p>
<dl> 
<dt>LDAP_NOTICE_OF_DISCONNECTION (1.3.6.1.4.1.1466.20036)</dt> 
<dd>Indicates that the server is about to close the connection due to an error (RFC 4511).</dd> 
<dt>LDAP_EXTENSION_START_TLS (1.3.6.1.4.1.1466.20037)</dt> 
<dd>Indicates if the server supports the Start TLS extension (RFC 4513). See &quot;start_tls&quot; in Net::LDAP.</dd> 
<dt>LDAP_EXTENSION_PASSWORD_MODIFY (1.3.6.1.4.1.4203.1.11.1)</dt> 
<dd>Indicates that the server supports the Password Modify extension (RFC 3062). See Net::LDAP::Extension::SetPassword.</dd> 
<dt>LDAP_EXTENSION_WHO_AM_I (1.3.6.1.4.1.4203.1.11.3)</dt> 
<dd>Indicates that the server supports the &quot;Who am I?&quot; extension (RFC 4532). See Net::LDAP::Extension::WhoAmI.</dd> 
<dt>LDAP_EXTENSION_REFRESH (1.3.6.1.4.1.1466.101.119.1)</dt> 
<dd>Indicates that the server supports the Refresh extension (RFC 2589). See Net::LDAP::Extension::Refresh.</dd> 
<dt>LDAP_EXTENSION_CANCEL (1.3.6.1.1.8)</dt> 
<dd>Indicates the server supports the Cancel extension (RFC 3909). See Net::LDAP::Extension::Cancel.</dd>
</dl>
<p><i>Active Directory Extension OIDs</i></p>
<p>See section <i>LDAP Extended Operations</i> in &lt;https://winprotocoldoc.blob.core.windows.net/productionwindowsarchives/MS-ADTS/[MS-ADTS].pdf&gt;.</p>
<dl> 
<dt>LDAP_EXTENSION_FAST_BIND (1.2.840.113556.1.4.1781)</dt> 
 
<dt>LDAP_EXTENSION_BATCH_REQUEST (1.2.840.113556.1.4.2212)</dt> 

</dl>
<p><i>Novell eDirectory Extension OIDs</i></p>
<dl> 
<dt>LDAP_EXTENSION_NDSTOLDAP (2.16.840.1.113719.1.27.100.2)</dt> 
 
<dt>LDAP_EXTENSION_SPLIT_PARTITION (2.16.840.1.113719.1.27.100.3)</dt> 
 
<dt>LDAP_EXTENSION_MERGE_PARTITION (2.16.840.1.113719.1.27.100.5)</dt> 
 
<dt>LDAP_EXTENSION_ADD_REPLICA (2.16.840.1.113719.1.27.100.7)</dt> 
 
<dt>LDAP_EXTENSION_REFRESH_LDAP_SERVER (2.16.840.1.113719.1.27.100.9)</dt> 
 
<dt>LDAP_EXTENSION_REMOVE_REPLICA (2.16.840.1.113719.1.27.100.11)</dt> 
 
<dt>LDAP_EXTENSION_PARTITION_ENTRY_COUNT (2.16.840.1.113719.1.27.100.13)</dt> 
 
<dt>LDAP_EXTENSION_CHANGE_REPLICA_TYPE (2.16.840.1.113719.1.27.100.15)</dt> 
 
<dt>LDAP_EXTENSION_GET_REPLICA_INFO (2.16.840.1.113719.1.27.100.17)</dt> 
 
<dt>LDAP_EXTENSION_LIST_REPLICAS (2.16.840.1.113719.1.27.100.19)</dt> 
 
<dt>LDAP_EXTENSION_RECEIVE_ALL_UPDATES (2.16.840.1.113719.1.27.100.21)</dt> 
 
<dt>LDAP_EXTENSION_SEND_ALL_UPDATES (2.16.840.1.113719.1.27.100.23)</dt> 
 
<dt>LDAP_EXTENSION_REQUEST_PARTITIONSYNC (2.16.840.1.113719.1.27.100.25)</dt> 
 
<dt>LDAP_EXTENSION_REQUEST_SCHEMASYNC (2.16.840.1.113719.1.27.100.27)</dt> 
 
<dt>LDAP_EXTENSION_ABORT_PARTITION_OPERATION (2.16.840.1.113719.1.27.100.29)</dt> 
 
<dt>LDAP_EXTENSION_GET_BINDDN (2.16.840.1.113719.1.27.100.31)</dt> 
 
<dt>LDAP_EXTENSION_GET_EFFECTIVE_PRIVILEGES (2.16.840.1.113719.1.27.100.33)</dt> 
 
<dt>LDAP_EXTENSION_SET_REPLICATION_FILTER (2.16.840.1.113719.1.27.100.35)</dt> 
 
<dt>LDAP_EXTENSION_GET_REPLICATION_FILTER (2.16.840.1.113719.1.27.100.37)</dt> 
 
<dt>LDAP_EXTENSION_CREATE_ORPHAN_PARTITION (2.16.840.1.113719.1.27.100.39)</dt> 
 
<dt>LDAP_EXTENSION_REMOVE_ORPHAN_PARTITION (2.16.840.1.113719.1.27.100.41)</dt> 
 
<dt>LDAP_EXTENSION_TRIGGER_BACKLINKER (2.16.840.1.113719.1.27.100.43)</dt> 
 
<dt>LDAP_EXTENSION_TRIGGER_DRLPROCESS (2.16.840.1.113719.1.27.100.45)</dt> 
 
<dt>LDAP_EXTENSION_TRIGGER_JANITOR (2.16.840.1.113719.1.27.100.47)</dt> 
 
<dt>LDAP_EXTENSION_TRIGGER_LIMBER (2.16.840.1.113719.1.27.100.49)</dt> 
 
<dt>LDAP_EXTENSION_TRIGGER_SKULKER (2.16.840.1.113719.1.27.100.51)</dt> 
 
<dt>LDAP_EXTENSION_TRIGGER_SCHEMASYNC (2.16.840.1.113719.1.27.100.53)</dt> 
 
<dt>LDAP_EXTENSION_TRIGGER_PARTITIONPURGE (2.16.840.1.113719.1.27.100.55)</dt> 
 
<dt>LDAP_EXTENSION_MONITOR_EVENTS (2.16.840.1.113719.1.27.100.79)</dt> 
 
<dt>LDAP_EXTENSION_EVENT_NOTIFICATION (2.16.840.1.113719.1.27.100.81)</dt> 
 
<dt>LDAP_EXTENSION_FILTERED_EVENT_MONITOR (2.16.840.1.113719.1.27.100.84)</dt> 
 
<dt>LDAP_EXTENSION_LDAPBACKUP (2.16.840.1.113719.1.27.100.96)</dt> 
 
<dt>LDAP_EXTENSION_LDAPRESTORE (2.16.840.1.113719.1.27.100.98)</dt> 
 
<dt>LDAP_EXTENSION_GET_EFFECTIVE_LIST_PRIVILEGES (2.16.840.1.113719.1.27.100.103)</dt> 
 
<dt>LDAP_EXTENSION_CREATE_GROUPING (2.16.840.1.113719.1.27.103.1)</dt> 
 
<dt>LDAP_EXTENSION_END_GROUPING (2.16.840.1.113719.1.27.103.2)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_PUT_LOGIN_CONFIGURATION (2.16.840.1.113719.1.39.42.100.1)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_GET_LOGIN_CONFIGURATION (2.16.840.1.113719.1.39.42.100.3)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_DELETE_LOGIN_CONFIGURATION (2.16.840.1.113719.1.39.42.100.5)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_PUT_LOGIN_SECRET (2.16.840.1.113719.1.39.42.100.7)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_DELETE_LOGIN_SECRET (2.16.840.1.113719.1.39.42.100.9)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_SET_PASSWORD (2.16.840.1.113719.1.39.42.100.11)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_GET_PASSWORD (2.16.840.1.113719.1.39.42.100.13)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_DELETE_PASSWORD (2.16.840.1.113719.1.39.42.100.15)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_PASSWORD_POLICYCHECK (2.16.840.1.113719.1.39.42.100.17)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_GET_PASSWORD_POLICY_INFO (2.16.840.1.113719.1.39.42.100.19)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_CHANGE_PASSWORD (2.16.840.1.113719.1.39.42.100.21)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_GAMS (2.16.840.1.113719.1.39.42.100.23)</dt> 
 
<dt>LDAP_EXTENSION_NMAS_MANAGEMENT (2.16.840.1.113719.1.39.42.100.25)</dt> 
 
<dt>LDAP_EXTENSION_START_FRAMED_PROTOCOL (2.16.840.1.113719.1.142.100.1)</dt> 
 
<dt>LDAP_EXTENSION_END_FRAMED_PROTOCOL (2.16.840.1.113719.1.142.100.4)</dt> 
 
<dt>LDAP_EXTENSION_LBURP_OPERATION (2.16.840.1.113719.1.142.100.6)</dt> 

</dl> <h3>Feature OIDs</h3>
<p><b>Feature OIDs</b> identify LDAP features.</p>
<p>By announcing the respective OIDs in the operational attribute &quot;supportedFeature&quot; of the Root DSE an LDAP server indicates which LDAP features it supports.</p>
<dl> 
<dt>LDAP_FEATURE_ALL_OPATTS (1.3.6.1.4.1.4203.1.5.1)</dt> 
<dd>Indicates if the server allows &quot;+&quot; for returning all operational attributes (RFC 3673)</dd> 
<dt>LDAP_FEATURE_OBJECTCLASS_ATTRS (1.3.6.1.4.1.4203.1.5.2)</dt> 
<dd>Indicates that the server allows &quot;@<i>objectclass</i>&quot; for returning all attributes used to represent a particular class of object (RFC 4529)</dd> 
<dt>LDAP_FEATURE_ABSOLUTE_FILTERS (1.3.6.1.4.1.4203.1.5.3)</dt> 
<dd>Indicates that the server supports &quot;(&amp;)&quot; for the absolute <i>True</i> filter, and &quot;(|)&quot; for the absolute <i>False</i> filter (RFC 4526).</dd> 
<dt>LDAP_FEATURE_LANGUAGE_TAG_OPTIONS (1.3.6.1.4.1.4203.1.5.4)</dt> 
<dd>Indicates the server supports language tag options of the form &quot;lang-<i>language-tag</i>&quot; with attributes (RFC 3866)</dd> 
<dt>LDAP_FEATURE_LANGUAGE_RANGE_OPTIONS (1.3.6.1.4.1.4203.1.5.5)</dt> 
<dd>Indicates that the server supports language tag range options (RFC 3866)</dd> 
<dt>LDAP_FEATURE_MODIFY_INCREMENT (1.3.6.1.1.14)</dt> 
<dd>Indicates if the server supports the Modify Increment extension (RFC 4525). See &quot;modify&quot; in Net::LDAP.</dd>
</dl> <h3>Active Directory Capability OIDs</h3>
<p>The following constants are specific to Microsoft Active Directory. They serve to denote capabilities via the non-standard operational attribute &quot;supportedCapabilities&quot; in the Root DSE of an an LDAP server.</p>
<dl> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY (1.2.840.113556.1.4.800)</dt> 
<dd>Indicates that the LDAP server is running Active Directory and is running as AD DS.</dd> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY_LDAP_INTEG (1.2.840.113556.1.4.1791)</dt> 
<dd>Indicates that the LDAP server on the DC is capable of signing and sealing on an NTLM authenticated connection, and that the server is capable of performing subsequent binds on a signed or sealed connection.</dd> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY_V51 (1.2.840.113556.1.4.1670)</dt> 
<dd>On an Active Directory DC operating as AD DS, the presence of this capability indicates that the LDAP server is running at least the Windows 2003. <p>On an Active Directory DC operating as AD LDS, the presence of this capability indicates that the LDAP server is running at least the Windows 2008.</p> </dd> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY_ADAM (1.2.840.113556.1.4.1851)</dt> 
<dd>Indicates that the LDAP server is running Active Directory as AD LDS.</dd> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY_ADAM_DIGEST (1.2.840.113556.1.4.1880)</dt> 
<dd>Indicates on a DC operating as AD LDS, that the DC accepts DIGEST-MD5 binds for AD LDS security principals.</dd> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY_PARTIAL_SECRETS (1.2.840.113556.1.4.1920)</dt> 
<dd>Indicates that the Active Directory DC operating as AD DS, is an RODC.</dd> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY_V60 (1.2.840.113556.1.4.1935)</dt> 
<dd>Indicates that the LDAP server is running at least the Windows 2008.</dd> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY_V61_R2 (1.2.840.113556.1.4.2080)</dt> 
<dd>Indicates that the LDAP server is running at least the Windows 2008 R2.</dd> 
<dt>LDAP_CAP_ACTIVE_DIRECTORY_W8 (1.2.840.113556.1.4.2237)</dt> 
<dd>Indicates that the LDAP server is running at least the Windows 2012.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::Message</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2009 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
