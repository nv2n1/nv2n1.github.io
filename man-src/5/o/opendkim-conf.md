---
title: "opendkim.conf(5)"
name: "opendkim-conf"
section: "5"
letter: "o"
url: "/docs/linux/man/5-opendkim-conf/"
description: "opendkim.conf – Configuration file for opendkim"
---

<p><b>opendkim.conf</b> - Configuration file for opendkim</p>
 <h2>LOCATION</h2>
<p><i>/etc/opendkim.conf</i></p>
 <h2>DESCRIPTION</h2>
<p><i>opendkim(8)</i> implements the <b>DKIM</b> specification for signing and verifying e-mail messages on a per-domain basis. This file is its configuration file.</p>
<p>Blank lines are ignored. Lines containing a hash (&quot;#&quot;) character are truncated at the hash character to allow for comments in the file.</p>
<p>Other content should be the name of a parameter, followed by white space, followed by the value of that parameter, each on a separate line.</p>
<p>For parameters that are Boolean in nature, only the first byte of the value is processed. For positive values, the following are accepted: &quot;T&quot;, &quot;t&quot;, &quot;Y&quot;, &quot;y&quot;, &quot;1&quot;. For negative values, the following are accepted: &quot;F&quot;, &quot;f&quot;, &quot;N&quot;, &quot;n&quot;, &quot;0&quot;.</p>
<p>Many, but not all, of these parameters are also available as command line options to <i>opendkim(8).</i> However, new parameters are generally not added as command line options so the complete set of options is available here, and thus use of the configuration file is encouraged. In some future release, the set of available command line options is likely to get trimmed.</p>
<p>See the <i>opendkim(8)</i> man page for details about how and when the configuration file contents are reloaded.</p>
<p>Some of these parameters are listed as having a type of &quot;dataset&quot;. See the <i>opendkim(8)</i> man page for a description of such parameters.</p>
<p>Unless otherwise stated, Boolean values default to &quot;false&quot;, integer values default to 0, and string and dataset values default to being undefined.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>AllowSHA1Only (Boolean)</i></dt> 
<dd>Permit verify mode when only SHA1 support is available. RFC6376 requires that verifiers implement both SHA1 and SHA256 support. Setting this feature changes the absence of SHA256 support from an error to a warning.  </dd> 
<dt><i>AlwaysAddARHeader (Boolean)</i></dt> 
<dd>Add an &quot;Authentication-Results:&quot; header field even to unsigned messages from domains with no &quot;signs all&quot; policy. The reported DKIM result will be &quot;none&quot; in such cases. Normally unsigned mail from non-strict domains does not cause the results header field to be added.  </dd> 
<dt><i>AuthservID (string)</i></dt> 
<dd>Sets the &quot;authserv-id&quot; to use when generating the Authentication-Results: header field after verifying a message. The default is to use the name of the MTA processing the message. If the string &quot;HOSTNAME&quot; is provided, the name of the host running the filter (as returned by the <i><a href="/docs/linux/man/3-gethostname/">gethostname</a>(3)</i> function) will be used.  </dd> 
<dt><i>AuthservIDWithJobID (Boolean)</i></dt> 
<dd>If &quot;true&quot;, requests that the authserv-id portion of the added Authentication-Results: header fields contain the job ID of the message being evaluated.  </dd> 
<dt><i>AutoRestart (Boolean)</i></dt> 
<dd>Automatically re-start on failures. Use with caution; if the filter fails instantly after it starts, this can cause a tight <i><a href="/docs/linux/man/2-fork/">fork</a>(2)</i> loop.  </dd> 
<dt><i>AutoRestartCount (integer)</i></dt> 
<dd>Sets the maximum automatic restart count. After this number of automatic restarts, the filter will give up and terminate. A value of 0 implies no limit; this is the default.  </dd> 
<dt><i>AutoRestartRate (string)</i></dt> 
<dd>Sets the maximum automatic restart rate. If the filter begins restarting faster than the rate defined here, it will give up and terminate. This is a string of the form <i>n/t[u]</i> where <i>n</i> is an integer limiting the count of restarts in the given interval and <i>t[u]</i> defines the time interval through which the rate is calculated; <i>t</i> is an integer and <i>u</i> defines the units thus represented (&quot;s&quot; or &quot;S&quot; for seconds, the default; &quot;m&quot; or &quot;M&quot; for minutes; &quot;h&quot; or &quot;H&quot; for hours; &quot;d&quot; or &quot;D&quot; for days). For example, a value of &quot;10/1h&quot; limits the restarts to 10 in one hour. There is no default, meaning restart rate is not limited.  </dd> 
<dt><i>Background (Boolean)</i></dt> 
<dd>Causes <i>opendkim</i> to fork and exits immediately, leaving the service running in the background. The default is &quot;true&quot;.  </dd> 
<dt><i>BaseDirectory (string)</i></dt> 
<dd>If set, instructs the filter to change to the specified directory using <i><a href="/docs/linux/man/2-chdir/">chdir</a>(2)</i> before doing anything else. This means any files referenced elsewhere in the configuration file can be specified relative to this directory. It's also useful for arranging that any crash dumps will be saved to a specific location.  </dd> 
<dt><i>BodyLengthDB (dataset)</i></dt> 
<dd>Requests that <i>opendkim</i> include a &quot;l=&quot; body length tag when the set contains any of the envelope recipient addresses. The addresses presented are tested against the database in various forms as described under the <i>SigningTable</i> setting (below). This feature of the protocol exists to improve the likelihood that a signature will survive transit through a mailing list server, as they commonly append footers to messages. Note, however, that this creates a potential security issue since someone could add arbitrary text to the signed message and the signature would still validate. See the DKIM specification for details.  </dd> 
<dt><i>BogusKey (string)</i></dt> 
<dd>Instructs the filter to treat a passing signature associated with a bogus (forged) key in a special way. Possible values are <i>neutral</i> (return a &quot;neutral&quot; result), <i>none</i> (take no special action) and <i>fail</i> (return a &quot;fail&quot; result; this is the default).   </dd> 
<dt><i>CaptureUnknownErrors (Boolean)</i></dt> 
<dd>When set, and on systems where MTA quarantine is available, the filter will request quarantine of a message that results in an internal error or resource exhaustion.  </dd> 
<dt><i>Canonicalization (string)</i></dt> 
<dd>Selects the canonicalization method(s) to be used when signing messages. When verifying, the message's DKIM-Signature: header field specifies the canonicalization method. The recognized values are <i>relaxed</i> and <i>simple</i> as defined by the DKIM specification. The default is <i>simple.</i> The value may include two different canonicalizations separated by a slash (&quot;/&quot;) character, in which case the first will be applied to the header and the second to the body.  </dd> 
<dt><i>ChangeRootDirectory (string)</i></dt> 
<dd>Requests that the operating system change the effective root directory of the process to the one specified here prior to beginning execution. <b><a href="/docs/linux/man/2-chroot/">chroot</a></b>(2) requires superuser access. A warning will be generated if <i>UserID</i> is not also set.  </dd> 
<dt><i>ClockDrift (integer)</i></dt> 
<dd>Sets the tolerance in seconds to be applied when determining whether a signature was either expired or generated in the future. The default is 300.  </dd> 
<dt><i>Diagnostics (Boolean)</i></dt> 
<dd>Requests the inclusion of &quot;z=&quot; tags in signatures, which encode the original header field set for use by verifiers when diagnosing verification failures. Not recommended for normal operation.  </dd> 
<dt><i>DiagnosticDirectory (string)</i></dt> 
<dd>Directory into which to write diagnostic reports when message verification fails on a message bearing a &quot;z=&quot; tag. If not set (the default), these files are not generated.  </dd> 
<dt><i>DisableCryptoInit (Boolean)</i></dt> 
<dd>If set, skips initialization of the SSL library initialization steps, which are normally required in multi-threaded environments. This assumes some other library opendkim is using will do the required initialization and shutdown.  </dd> 
<dt><i>DNSConnect (Boolean)</i></dt> 
<dd>Requests that the asynchronous resolver start using TCP immediately rather than using UDP until TCP is actually needed. Does not work with all resolvers.  </dd> 
<dt><i>DNSTimeout (integer)</i></dt> 
<dd>Sets the DNS timeout in seconds. A value of 0 causes an infinite wait. The default is 5. Ignored if not using an asynchronous resolver package. See also the NOTES section below.  </dd> 
<dt><i>Domain (dataset)</i></dt> 
<dd>A set of domains whose mail should be signed by this filter. Mail from other domains will be verified rather than being signed. <p>This parameter is not required if a <i>SigningTable</i> is in use; in that case, the list of signed domains is implied by the lines in that file.</p> <p>This parameter is ignored if a <i>KeyTable</i> is defined.</p>  </dd> 
<dt><i>DomainKeysCompat (boolean)</i></dt> 
<dd>If set, backward compatibility with DomainKeys (RFC4870) key records is enabled. When not set, such keys are considered to be syntactically invalid.  </dd> 
<dt><i>DontSignMailTo (dataset)</i></dt> 
<dd>A set of e-mail address, mail to which should never be signed by the filter. Note that this is an &quot;any&quot; feature; if any one of the recipients of the message matches a member of this list, the message will not be signed.  </dd> 
<dt><i>EnableCoredumps (boolean)</i></dt> 
<dd>On systems that have such support, make an explicit request to the kernel to dump cores when the filter crashes for some reason. Some modern UNIX systems suppress core dumps during crashes for security reasons if the user ID has changed during the lifetime of the process. Currently only supported on Linux.  </dd> 
<dt><i>ExemptDomains (dataset)</i></dt> 
<dd>Specifies a set of domains, mail from which should be ignored entirely by the filter. This is similar to the <i>PeerList</i> setting except that it bases its decision on the sender of the message as identified from the header fields or other message data, not the identity of the SMTP client sending the message.  </dd> 
<dt><i>ExternalIgnoreList (dataset)</i></dt> 
<dd>Identifies a set of &quot;external&quot; hosts that may send mail through the server as one of the signing domains without credentials as such. This has the effect of suppressing the &quot;external host (hostname) tried to send mail as (domain)&quot; log messages. Entries in the data set should be of the same form as those of the <i>PeerList</i> option below. The set is empty by default.  </dd> 
<dt><i>FinalPolicyScript (string)</i></dt> 
<dd>Gives the name of a Lua script that should be run after the entire message has been received. This can be used to enact local policy decisions such as message rejection, quarantine, rerouting, etc. based on signatures found on the message, the results of attempts to verify them, and other properties of the message or signatures. See <i>opendkim-lua(3)</i> for details.  </dd> 
<dt><i>FixCRLF (Boolean)</i></dt> 
<dd>Requests that the DKIM library convert bare CRs and LFs to CRLFs during body canonicalization, anticipating that an MTA somewhere before delivery will do that conversion anyway. The default is to leave them as-is.  </dd> 
<dt><i>IdentityHeader (string)</i></dt> 
<dd>This specifies the header field where an identity is stored. (Experimental feature not enabled for this installation.)  </dd> 
<dt><i>IdentityHeaderRemove (Boolean)</i></dt> 
<dd>Remove the <i>IdentityHeader</i> after signing. (Experimental feature not enabled for this installation.)  </dd> 
<dt><i>IgnoreMalformedMail (boolean)</i></dt> 
<dd>Silently passes malformed messages without alteration. This includes messages that fail the <i>RequiredHeaders</i> check, if enabled. The default is to pass those messages but add an Authentication-Results field indicating that they were malformed.  </dd> 
<dt><i>Include (string)</i></dt> 
<dd>Names a file to be opened and read as an additional configuration file. Nesting is allowed to a maximum of five levels.  </dd> 
<dt><i>InternalHosts (dataset)</i></dt> 
<dd>Identifies a set internal hosts whose mail should be signed rather than verified. Entries in this data set follow the same form as those of the <i>PeerList</i> option below. If not specified, the default of &quot;127.0.0.1&quot; is applied. Naturally, providing a value here overrides the default, so if mail from 127.0.0.1 should be signed, the list provided here should include that address explicitly.  </dd> 
<dt><i>KeepAuthResults (boolean)</i></dt> 
<dd>Suppresses removal of Authentication-Results header fields containing DKIM results apparently added by this filter (usually the result of a misconfiguration or a forgery).  </dd> 
<dt><i>KeepTemporaryFiles (boolean)</i></dt> 
<dd>Instructs the filter to create temporary files containing the header and body canonicalizations of messages that are signed or verified. The location of these files can be set using the <i>TemporaryDirectory</i> parameter. Intended only for debugging verification problems.  </dd> 
<dt><i>KeyFile (string)</i></dt> 
<dd>Gives the location of a PEM-formatted private key to be used for signing all messages. Ignored if a <i>KeyTable</i> is defined.  </dd> 
<dt><i>KeyTable (dataset)</i></dt> 
<dd>Gives the location of a file mapping key names to signing keys. If present, overrides any <i>KeyFile</i> setting in the configuration file. The data set named here maps each key name to three values: (a) the name of the domain to use in the signature's &quot;d=&quot; value; (b) the name of the selector to use in the signature's &quot;s=&quot; value; and (c) either a private key or a path to a file containing a private key. If the first value consists solely of a percent sign (&quot;%&quot;) character, it will be replaced by the apparent domain of the sender when generating a signature. If the third value starts with a slash (&quot;/&quot;) character, or &quot;./&quot; or &quot;../&quot;, then it is presumed to refer to a file from which the private key should be read, otherwise it is itself a PEM-encoded private key or a base64-encoded DER private key; a &quot;%&quot; in the third value in this case will be replaced by the apparent domain name of the sender. The <i>SigningTable</i> (see below) is used to select records from this table to be used to add signatures based on the message sender.  </dd> 
<dt><i>LDAPAuthMechanism (string)</i></dt> 
<dd>Names the authentication mechanism to use when connecting to an LDAP server. The default is the empty string, meaning &quot;simple&quot; authentication should be done.  </dd> 
<dt><i>LDAPAuthName (string)</i></dt> 
<dd>Specifies the authenticating name to use when using SASL to authenticate to an LDAP server. Requires SASL support be installed on the local system. There is no default.  </dd> 
<dt><i>LDAPAuthRealm (string)</i></dt> 
<dd>Specifies the authentication realm to use when using SASL to authenticate to an LDAP server. Requires SASL support be installed on the local system. There is no default.  </dd> 
<dt><i>LDAPAuthUser (string)</i></dt> 
<dd>Specifies the authenticating user to use when using SASL to authenticate to an LDAP server. Requires SASL support be installed on the local system. There is no default.  </dd> 
<dt><i>LDAPBindPassword (string)</i></dt> 
<dd>Specifies the password to use when conducting an LDAP &quot;bind&quot; operation. There is no default.  </dd> 
<dt><i>LDAPBindUser (string)</i></dt> 
<dd>Specifies the user ID to use when conducting an LDAP &quot;bind&quot; operation. There is no default.  </dd> 
<dt><i>LDAPDisableCache (Boolean)</i></dt> 
<dd>Suppresses creation of a local cache in front of LDAP queries.  </dd> 
<dt><i>LDAPKeepaliveIdle (integer)</i></dt> 
<dd>Sets the number of seconds a connection to an LDAP server needs to remain idle before TCP starts sending keepalive probes. If not specified, the LDAP library default is used.  </dd> 
<dt><i>LDAPKeepaliveInterval (integer)</i></dt> 
<dd>Sets the interval in seconds between TCP keepalive probes. If not specified, the LDAP library default is used.  </dd> 
<dt><i>LDAPKeepaliveProbes (integer)</i></dt> 
<dd>Sets the maximum number of keepalive probes TCP should send before abandoning the connection. If not specified, the LDAP library default is used.  </dd> 
<dt><i>LDAPTimeout (integer)</i></dt> 
<dd>Sets the time in seconds after which an LDAP operation should be abandoned. The default is 5.  </dd> 
<dt><i>LDAPUseTLS (Boolean)</i></dt> 
<dd>Indicates whether or not a TLS connection should be established when contacting an LDAP server. The default is &quot;False&quot;.  </dd> 
<dt><i>LogResults (boolean)</i></dt> 
<dd>If logging is enabled (see <i>Syslog</i> below), requests that the results of evaluation of all signatures that were at least partly intact (i.e., the &quot;d=&quot;, &quot;s=&quot;, and &quot;b=&quot; tags could be extracted).  </dd> 
<dt><i>LogWhy (boolean)</i></dt> 
<dd>If logging is enabled (see <i>Syslog</i> below), issues very detailed logging about the logic behind the filter's decision to either sign a message or verify it. The logic behind the decision is non-trivial and can be confusing to administrators not familiar with its operation. A description of how the decision is made can be found in the OPERATIONS section of the <i>opendkim(8)</i> man page. This causes a large increase in the amount of log data generated for each message, so it should be limited to debugging use and not enabled for general operation.  </dd> 
<dt><i>MacroList (dataset)</i></dt> 
<dd>Defines a set of MTA-provided <i>macros</i> that should be checked to see if the sender has been determined to be a local user and therefore whether or not the message should be signed. If a <i>value</i> is specified matching a macro name in the data set, the value of the macro must match a value specified (matching is case-sensitive), otherwise the macro must be defined but may contain any value. The set is empty by default, meaning macros are not considered when making the sign-verify decision. The general format of the value is <i>value1[|value2[|...]];</i> if one or more value is defined then the macro must be set to one of the listed values, otherwise the macro must be set but can contain any value. <p>In order for the macro and its value to be available to the filter for checking, the MTA must send it during the protocol exchange. This is either accomplished via manual configuration of the MTA to send the desired macros or, for MTA/filter combinations that support the feature, the filter can request those macros that are of interest. The latter is a feature negotiated at the time the filter receives a connection from the MTA and its availability depends upon the version of milter used to compile the filter and the version of the MTA making the connection.</p> <p>This data set must be of type &quot;file&quot; or &quot;csl&quot;.</p> </dd> 
<dt><i>MaximumHeaders (integer)</i></dt> 
<dd>Defines the maximum number of bytes the header block of a message may consume before the filter will reject the message. This mitigates a denial-of-service attack in which a client connects to the MTA and begins feeding an unbounded number of header fields of arbitrary size; since the filter keeps a cache of these, the attacker could cause the filter to allocate an unspecified amount of memory. The default is 65536; a value of 0 removes the limit.  </dd> 
<dt><i>MaximumSignaturesToVerify (integer)</i></dt> 
<dd>Defines the maximum number of signatures on a message for which verification should be conducted. The default is three. Signatures are selected from the top of the message downward. If <i>TrustSignaturesFrom</i> is set, signatures from domains in that data set are always verified, which may consume part or all of, or even exceed, this limit.  </dd> 
<dt><i>MaximumSignedBytes (integer)</i></dt> 
<dd>Specifies the maximum number of bytes of message body to be signed. Messages shorter than this limit will be signed in their entirety. Setting this value implies use of <i>BodyLengthDB</i> for all addresses.  </dd> 
<dt><i>MilterDebug (integer)</i></dt> 
<dd>Sets the debug level to be requested from the milter library. Currently, the highest meaningful value is 6.  </dd> 
<dt><i>Minimum (string)</i></dt> 
<dd>Instructs the verification code to fail messages for which a partial signature was received. There are three possible formats: <i>min</i> indicating at least <i>min</i> bytes of the message must be signed (or if the message is smaller than <i>min</i> then all of it must be signed); <i>min%</i> requiring that at least <i>min</i> percent of the received message must be signed; and <i>min+</i> meaning there may be no more than <i>min</i> bytes of unsigned data appended to the message for it to be considered valid.  </dd> 
<dt><i>MinimumKeyBits (integer)</i></dt> 
<dd>Establishes a minimum key size for acceptable signatures. Signatures with smaller key sizes, even if they otherwise pass DKIM validation, will me marked as invalid. The default is 1024. A value of 0 accepts all keys.  </dd> 
<dt><i>Mode (string)</i></dt> 
<dd>Selects operating modes. The string is a concatenation of characters that indicate which mode(s) of operation are desired. Valid modes are <i>s</i> (signer) and <i>v</i> (verifier). The default is <i>sv</i> except in test mode (see the <i>opendkim(8)</i> man page) in which case the default is <i>v.</i> When signing mode is enabled, one of the following combinations must also be set: (a) Domain, KeyFile, Selector, no KeyTable, no SigningTable; (b) KeyTable, SigningTable, no Domain, no KeyFile, no Selector; (c) KeyTable, SetupPolicyScript, no Domain, no KeyFile, no Selector.  </dd> 
<dt><i>MTA (dataset)</i></dt> 
<dd>A set of MTA names (a la the <i>sendmail(8)</i> DaemonPortOptions Name parameter) whose mail should be signed by this filter. There is no default, meaning MTA name is not considered when making the sign-verify decision.  </dd> 
<dt><i>MTACommand (string)</i></dt> 
<dd>Specifies the path to an executable to be used for sending mail such as that generated by <i>SendReports.</i> The default is /usr/sbin/sendmail. The executable should accept typical <b>sendmail(8)</b> command line options &quot;-t&quot; (take addresses from message body) and &quot;-f&quot; (set envelope sender), accept the new message on its standard input, and return a non-zero exit status on any error.  </dd> 
<dt><i>MultipleSignatures (Boolean)</i></dt> 
<dd>Allow addition of multiple signatures when a signing table is in use. See <i>SigningTable</i> for more information.  </dd> 
<dt><i>MustBeSigned (dataset)</i></dt> 
<dd>Specifies a set of header fields that, if present, must be covered by the DKIM signature when verifying a message. If a header field in this set is present in the message and is not signed, the filter will treat even an otherwise valid signature as invalid. The default is an empty list.  </dd> 
<dt><i>Nameservers (string)</i></dt> 
<dd>Provides a comma-separated list of IP addresses that are to be used when doing DNS queries to retrieve DKIM keys, VBR records, etc. These override any local defaults built in to the resolver in use, which may be defined in <i>/etc/resolv.conf</i> or hard-coded into the software.  </dd> 
<dt><i>NoHeaderB (Boolean)</i></dt> 
<dd>If set, this feature suppresses the use of &quot;header.b&quot; tags in added Authentication-Results header fields. The default is &quot;false&quot;, which means those tags will be applied.  </dd> 
<dt><i>OmitHeaders (dataset)</i></dt> 
<dd>Specifies a set of header fields that should be omitted when generating signatures. If an entry in the list names any header field that is mandated by the DKIM specification, the entry is ignored. A set of header fields is listed in the DKIM specification (RFC6376, Section 5.4) as &quot;SHOULD NOT&quot; be signed; the default list for this parameter contains those fields (Return-Path, Received, Comments, Keywords, Bcc, Resent-Bcc and DKIM-Signature). To omit no headers, simply use the string &quot;.&quot; (or any string that will match no header field names). Specifying a list with this parameter replaces the default entirely, unless one entry is &quot;*&quot; in which case the list is interpreted as a delta to the default; for example, &quot;*,+foobar&quot; will use the entire default list plus the name &quot;foobar&quot;, while &quot;*,-Bcc&quot; would use the entire default list except for the &quot;Bcc&quot; entry.  </dd> 
<dt><i>On-BadSignature (string)</i></dt> 
<dd>Selects the action to be taken when a signature fails to validate. Possible values (with abbreviated forms in parentheses): <i>accept</i> (a) accept the message; <i>discard</i> (d) discard the message; <i>quarantine</i> (q) quarantine the message; <i>reject</i> (r) reject the message; <i>tempfail</i> (t) temp-fail the message. The default is <i>accept.</i> Note that the &quot;t&quot; (testing) flag in a DKIM key bypasses this behaviour; a bad signature that references a testing flag will still be delivered, though the added Authentication-Results field will indicate both the failed result and the test mode so that consumers of the message can take appropriate action.  </dd> 
<dt><i>On-Default (string)</i></dt> 
<dd>Selects the action to be taken when any verification or internal error of any kind is encountered. This is processed before the other &quot;On-&quot; values so it can be used as a blanket setting followed by specific overrides.  </dd> 
<dt><i>On-DNSError (string)</i></dt> 
<dd>Selects the action to be taken when a transient DNS error is encountered. Possible values are the same as those for <i>On-BadSignature.</i> The default is <i>tempfail.</i>  </dd> 
<dt><i>On-InternalError (string)</i></dt> 
<dd>Selects the action to be taken when an internal error of some kind is encountered. Possible values are the same as those for <i>On-BadSignature.</i> The default is <i>tempfail.</i>  </dd> 
<dt><i>On-KeyNotFound (string)</i></dt> 
<dd>Selects the action to be taken when the key referenced by a signature is not present in the DNS. Possible values are the same as those for <i>On-BadSignature.</i> The default is <i>accept.</i>  </dd> 
<dt><i>On-NoSignature (string)</i></dt> 
<dd>Selects the action to be taken when a message arrives unsigned. Possible values are the same as those for <i>On-BadSignature.</i> The default is <i>accept.</i>  </dd> 
<dt><i>On-Security (string)</i></dt> 
<dd>Selects the action to be taken when a message arrives containing properties that may be a security concern. Possible values are the same as those for <i>On-BadSignature.</i> The default is <i>tempfail.</i>  </dd> 
<dt><i>On-SignatureError (string)</i></dt> 
<dd>Selects the action to be taken when a message cannot be signed because of issues with the message or the key provided for signing. Possible values are the same as those for <i>On-BadSignature.</i> The default is <i>reject.</i>  </dd> 
<dt><i>OversignHeaders (dataset)</i></dt> 
<dd>Specifies a set of header fields that should be included in all signature header lists (the &quot;h=&quot; tag) once more than the number of times they were actually present in the signed message. The set is empty by default. The purpose of this, and especially of listing an absent header field, is to prevent the addition of important fields between the signer and the verifier. Since the verifier would include that header field when performing verification if it had been added by an intermediary, the signed message and the verified message were different and the verification would fail. Note that listing a field name here and not listing it in the <i>SignHeaders</i> list is likely to generate invalid signatures.  </dd> 
<dt><i>PeerList (dataset)</i></dt> 
<dd>Identifies a set of &quot;peers&quot; that identifies clients whose connections should be accepted without processing by this filter. The set should contain on each line a hostname, domain name (e.g. &quot;.example.com&quot;), IP address, an IPv6 address (including an IPv4 mapped address), or a CIDR-style IP specification (e.g. &quot;192.168.1.0/24&quot;). An entry beginning with a bang (&quot;!&quot;) character means &quot;not&quot;, allowing exclusions of specific hosts that are otherwise members of larger sets. Host and domain names are matched first, then the IP or IPv6 address depending on the connection type. More precise entries are preferred over less precise ones, i.e. &quot;192.168.1.1&quot; will match before &quot;!192.168.1.0/24&quot;. The text form of IPv6 addresses will be forced to lowercase when queried (RFC5952), so the contents of this data set should also use lowercase. The IP address portion of an entry may optionally contain square brackets; both forms (with and without) will be checked.  </dd> 
<dt><i>PidFile (string)</i></dt> 
<dd>Specifies the path to a file that should be created at process start containing the process ID.  </dd> 
<dt><i>POPDBFile (dataset)</i></dt> 
<dd>Requests that the filter consult a set for IP addresses that should be allowed for signing. This feature was designed for POP-before-SMTP datastores. (Not enabled for this installation.)  </dd> 
<dt><i>Quarantine (Boolean)</i></dt> 
<dd>Requests that messages which fail verification be quarantined by the MTA. (Requires a sufficiently recent version of the milter library.)  </dd> 
<dt><i>QueryCache (Boolean)</i></dt> 
<dd>Instructs the DKIM library to maintain its own local cache of keys and policies retrieved from DNS, rather than relying on the nameserver for caching service. Useful if the nameserver being used by the filter is not local.   </dd> 
<dt><i>RedirectFailuresTo (address)</i></dt> 
<dd>Messages bearing signatures that failed to verify are redirected to the specified address. The original envelope recipient set is recorded in the header before redirection occurs. By default, no redirection is done.  </dd> 
<dt><i>RemoveARAll (Boolean)</i></dt> 
<dd>Removes all Authentication-Results: header fields that also satisfy the requirements of <i>RemoveARFrom</i> below. By default, only those containing a DKIM result are removed.  </dd> 
<dt><i>RemoveARFrom (dataset)</i></dt> 
<dd>Defines a set of hostnames whose Authentication-Results: header fields should be removed before the message is passed for delivery. By default only those header fields matching the local host's canonical name will be removed. Matching is only done on full hostnames (e.g. &quot;host.example.com&quot;) or on domain names (e.g. &quot;.example.com&quot;).  </dd> 
<dt><i>RemoveOldSignatures (Boolean)</i></dt> 
<dd>Removes all existing signatures when operating in signing mode.  </dd> 
<dt><i>ReplaceHeaders (data set)</i></dt> 
<dd>Defines a set of header fields that should be affected by the text replacement rules defined by the <i>ReplaceRules</i> setting. By default, all header fields are included. (Note: Feature is experimental.)  </dd> 
<dt><i>ReplaceRules (string)</i></dt> 
<dd>Specifies a file containing a list of text replacement rules that are applied to the message header fields to replace certain content expected to be changed as the message passes through local MTAs. This can be used to accommodate expected changes such as those made to From: fields by MTA &quot;masquerade&quot; features. Each entry in the file consists of a POSIX regular expression, followed by a tab (ASCII 9), followed by the text that should be used to replace the text matching the expression. The '#' character denotes the beginning of a comment and text from that point on in a single line is ignored. Blank lines are also skipped. (Note: Feature is experimental.)  </dd> 
<dt><i>ReportAddress (string)</i></dt> 
<dd>Specifies the string to use in the From: header field for outgoing reports (see <i>SendReports</i> below). If not specified, the executing user and local hostname will be used to construct the address.  </dd> 
<dt><i>ReportBccAddress (string)</i></dt> 
<dd>Specifies address(es) to include in a Bcc: header field on outgoing reports (see <i>SendReports</i> below). If multiple addresses are required, they should be comma separated.  </dd> 
<dt><i>RequestReports (boolean)</i></dt> 
<dd>When signing, includes a request for signature evaluation failures in the signature. (See RFC6651 for details.)  </dd> 
<dt><i>RequiredHeaders (boolean)</i></dt> 
<dd>Checks all messages for compliance with RFC5322 header field count requirements. Non-compliant messages are rejected.  </dd> 
<dt><i>RequireSafeKeys (boolean)</i></dt> 
<dd>When reading a key file, a message will be logged if the key file has the read or write bit set other than for the owner or for a group that the executing process is in. With this feature set to &quot;true&quot;, the filter will further consider this an error and refuse to make use of the file's contents. The default is &quot;true&quot;.  </dd> 
<dt><i>ResignAll (boolean)</i></dt> 
<dd>Where <i>ResignMailTo</i> triggers a re-signing action, this flag indicates whether or not all mail should be signed (if set) versus only verified mail being signed (if not set). (Experimental feature not enabled for this installation.)  </dd> 
<dt><i>ResignMailTo (dataset)</i></dt> 
<dd>Checks each message recipient against the specified dataset for a matching record. The full address is checked in each case, then the hostname, then each domain preceded by &quot;.&quot;. If there is a match, the value returned is presumed to be the name of a key in the <i>KeyTable</i> (if defined) to be used to re-sign the message in addition to verifying it. If there is a match without a <i>KeyTable,</i> the default key is applied. (Experimental feature not enabled for this installation.)  </dd> 
<dt><i>ResolverConfiguration (string)</i></dt> 
<dd>Provides the given string as configuration information to the underlying resolver. For the standard UNIX resolver, this is unused; for Unbound, the string contains a filename that is considered to be a configuration file. There is no default.  </dd> 
<dt><i>ResolverTracing (Boolean)</i></dt> 
<dd>Requests resolver tracing features be enabled, if available. The effect of this depends on how debugging features of the resolver might be implemented. Currently only effective with the OpenDKIM asynchronous resolver library.  </dd> 
<dt><i>ScreenPolicyScript (string)</i></dt> 
<dd>Gives the name of a Lua script that should be run after all of the header fields have been processed for a message; in particular, this is useful after all DKIM signatures have been detected and initial evaluation has been done. The script has access to all of the header fields and connection information and can direct that certain signatures be ignored based on that information. See <i>opendkim-lua(3)</i> for details.  </dd> 
<dt><i>SelectCanonicalizationHeader (string)</i></dt> 
<dd>Defines a header field name which, if present, adjusts which canonicalization will be used to generate an outgoing signature. Overrides the <i>Canonicalization</i> setting if the header field is present. The default is &quot;X-Canonicalization&quot;.  </dd> 
<dt><i>Selector (string)</i></dt> 
<dd>Defines the name of the selector to be used when signing messages. See the <b>DKIM</b> specification for details. Used only when signing with a single key; see the <i>SigningTable</i> parameter below for more information. <p>This parameter is ignored if a <i>KeyTable</i> is defined.</p>  </dd> 
<dt><i>SenderHeaders (dataset)</i></dt> 
<dd>Specifies an ordered list of header fields that should be searched to determine the sender of a message. The first header field found is the one whose value is used. This is mainly used when signing for deciding which signing request(s) to make. By default, the &quot;From&quot; header field is the only one checked. See the <i>OmitHeaders</i> setting for a description of possible values.  </dd> 
<dt><i>SenderMacro (string)</i></dt> 
<dd>Use the milter macro string to determine the sender of the message. (Note: Feature is experimental.)  </dd> 
<dt><i>SendReports (Boolean)</i></dt> 
<dd>If true, when a signature verification fails and the signature included a reporting request (&quot;r=y&quot;) and the signing domain advertises a reporting address (i.e. <i>ra=user)</i> in a reporting record in the DNS, the filter will send a structured report to that address containing details needed to reproduce the problem. See RFC6651 for a complete description of this mechanism.  </dd> 
<dt><i>SetupPolicyScript (string)</i></dt> 
<dd>Gives the name of a Lua script that should be run once all header fields for a message have arrived. The script has access to all of the header fields and connection information and can request DKIM verification or signing based on that information. See <i>opendkim-lua(3)</i> for details.  </dd> 
<dt><i>SignatureAlgorithm (string)</i></dt> 
<dd>Selects the signing algorithm to use when generating signatures. Use 'opendkim -V' to see the list of supported algorithms. The default is <i>rsa-sha256</i> if it is available, otherwise it will be <i>rsa-sha1.</i>  </dd> 
<dt><i>SignatureTTL (integer)</i></dt> 
<dd>Sets the time-to-live, in seconds, of signatures generated by the filter. If not set, no expiration time is added to signatures.  </dd> 
<dt><i>SignHeaders (dataset)</i></dt> 
<dd>Specifies the set of header fields that should be included when generating signatures. If the list omits any header field that is mandated by the DKIM specification, those fields are implicitly added. By default, those fields listed in the DKIM specification as &quot;SHOULD&quot; be signed (RFC6376, Section 5.4) will be signed by the filter. See the <i>OmitHeaders</i> configuration option for more information about the format and interpretation of this field.  </dd> 
<dt><i>SigningTable (dataset)</i></dt> 
<dd>Defines a table used to select one or more signatures to apply to a message based on the address found in the From: header field. Keys in this table vary depending on the type of table used; values in this data set should include one field that contains a name found in the <i>KeyTable</i> (see above) that identifies which key should be used in generating the signature, and an optional second field naming the signer of the message that will be included in the &quot;i=&quot; tag in the generated signature. Note that the &quot;i=&quot; value will not be included in the signature if it conflicts with the signing domain (the &quot;d=&quot; value). <p>If the first field contains only a &quot;%&quot; character, it will be replaced by the domain found in the From: header field. Similarly, within the optional second field, any &quot;%&quot; character will be replaced by the domain found in the From: header field.</p> <p>If this table specifies a regular expression file (&quot;refile&quot;), then the keys are wildcard patterns that are matched against the address found in the From: header field. Entries are checked in the order in which they appear in the file.</p> <p>For all other database types, the full <i>user@host</i> is checked first, then simply <i>host,</i> then <i>user@.domain</i> (with all superdomains checked in sequence, so &quot;foo.example.com&quot; would first check &quot;user@foo.example.com&quot;, then &quot;user@.example.com&quot;, then &quot;user@.com&quot;), then <i>.domain,</i> then <i>user@*,</i> and finally <i>*.</i></p> <p>In any case, only the first match is applied, unless <i>MultipleSignatures</i> is enabled in which case all matches are applied.</p>  </dd> 
<dt><i>SMTPURI (string)</i></dt> 
<dd>Specifies a URI (e.g., &quot;smtp://localhost&quot;) to which mail should be sent via SMTP when notifications are generated. (Not enabled for this installation.)  </dd> 
<dt><i>Socket (string)</i></dt> 
<dd>Specifies the socket that should be established by the filter to receive connections from <i>sendmail(8)</i> in order to provide service. <i>socketspec</i> is in one of two forms: <i>local:path,</i> which creates a UNIX domain socket at the specified <i>path,</i> or <i>inet:port[@host]</i> or <i>inet6:port[@host]</i> which creates a TCP socket on the specified <i>port</i> and in the specified protocol family. If the <i>host</i> is not given as either a hostname or an IP address, the socket will be listening on all interfaces. A literal IP address must be enclosed in square brackets. This option is mandatory either in the configuration file or on the command line.  </dd> 
<dt><i>SoftStart (Boolean)</i></dt> 
<dd>If set, the inability to connect and authenticate to an LDAP or SQL server will not prevent the filter from starting, and reconnections will be attempted for each query. The default is &quot;False&quot;.  </dd> 
<dt><i>SoftwareHeader (Boolean)</i></dt> 
<dd>Causes <i>opendkim</i> to add an &quot;DKIM-Filter&quot; header field indicating the presence of this filter in the path of the message from injection to delivery. The product's name, version, and the job ID are included in the header field's contents. Note that the header field is not added if the <i>Mode</i> setting causes the message to be ignored (e.g., if only signing mode is enabled and the configuration causes the message not to be signed, or only verify mode is enabled and configuration would otherwise have caused the message to be signed, then it will not have this header field added).  </dd> 
<dt><i>Statistics (filename)</i></dt> 
<dd>This specifies a file in which to store DKIM transaction statistics. See <i>opendkim-stats(8)</i> for a mechanism to parse the file's contents, and <i>opendkim-importstats()</i> for a mechanism to translate the file's contents into SQL database insertions. (Note: Feature is experimental.)  </dd> 
<dt><i>StatisticsName (string)</i></dt> 
<dd>Defines the name to be used as the reporting host in statistics logs. By default, the local host's name returned by <i><a href="/docs/linux/man/3-gethostname/">gethostname</a>(3)</i> is used. (Note: Feature is experimental.)  </dd> 
<dt><i>StatisticsPolicyScript (string)</i></dt> 
<dd>The statistics script is run after all of the DKIM verification and signing work has been completed but before any final message handling is done. The main purpose of this script is to give the user an opportunity to examine the message or its signatures and make arbitrary additional statistical observations that should be recorded by the statistics module.  </dd> 
<dt><i>StatisticsPrefix (string)</i></dt> 
<dd>When <i>AnonymousStatistics</i> is enabled, this string may be specified and will be prepended to all data before hashing for more complete anonymization. This means two records from different sources referencing the same source will still produce different hashes, meaning such correlation is now only possible within the data from a single repoter.  </dd> 
<dt><i>StrictHeaders (Boolean)</i></dt> 
<dd>If set, instructs the DKIM library to refuse processing of a message if the header field count does not conform to RFC5322 Section 3.6.  </dd> 
<dt><i>StrictTestMode (Boolean)</i></dt> 
<dd>Selects strict CRLF mode during testing (see the <i>-t</i> command line flag in the <i>opendkim(8)</i> man page); messages for which all header fields and body lines are not CRLF-terminated are considered malformed and will produce an error.  </dd> 
<dt><i>SubDomains (Boolean)</i></dt> 
<dd>Sign subdomains of those listed by the <i>Domain</i> parameter as well as the actual domains.  </dd> 
<dt><i>Syslog (Boolean)</i></dt> 
<dd>Log via calls to <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> any interesting activity.  </dd> 
<dt><i>SyslogFacility (string)</i></dt> 
<dd>Log via calls to <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> using the named facility. The facility names are the same as the ones allowed in <i>syslog.conf(5).</i> The default is &quot;mail&quot;.  </dd> 
<dt><i>SyslogName (string)</i></dt> 
<dd>Log via calls to <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> using that name. That way one could distinguish multiple instances. The default is the name of the executable, normally &quot;opendkim&quot;.  </dd> 
<dt><i>SyslogSuccess (Boolean)</i></dt> 
<dd>Log via calls to <i><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</i> additional entries indicating successful signing or verification of messages.  </dd> 
<dt><i>TemporaryDirectory (string)</i></dt> 
<dd>Specifies the directory in which temporary canonicalization files should be written. The default is to use the <i>libopendkim</i> default location, currently <i>/tmp.</i>  </dd> 
<dt><i>TestDNSData (data set)</i></dt> 
<dd>Provides a data set whose keys will be treated as DNS record names and values as TXT record contents. Intended for use during automated testing.  </dd> 
<dt><i>TestPublicKeys (string)</i></dt> 
<dd>Names a file from which public keys should be read. Intended for use only during automated testing.  </dd> 
<dt><i>TrustAnchorFile (string)</i></dt> 
<dd>Specifies a file from which trust anchor data should be read when doing DNS queries and applying the DNSSEC protocol. This is currently ignored unless the underlying library is compiled to use Unbound; see the documentation at at http://unbound.net for the expected format of this file.  </dd> 
<dt><i>TrustSignaturesFrom (dataset)</i></dt> 
<dd>This value consists of a set of domains that are considered trustworthy in terms of third-party signatures. That is, if a message arrives with a signature from a domain that doesn't match the domain in the From: header, this setting determines whether or not that signature will be trusted. If this value is undefined, all signatures are trusted.  </dd> 
<dt><i>UMask (integer)</i></dt> 
<dd>Requests a specific permissions mask to be used for file creation. This only really applies to creation of the socket when <i>Socket</i> specifies a UNIX domain socket, and to the <i>PidFile</i> (if any); temporary files are created by the <i><a href="/docs/linux/man/3-mkstemp/">mkstemp</a>(3)</i> function that enforces a specific file mode on creation regardless of the process umask. See <i><a href="/docs/linux/man/2-umask/">umask</a>(2)</i> for more information.  </dd> 
<dt><i>UnprotectedKey (string)</i></dt> 
<dd>Instructs the filter to treat a passing signature associated with a key found in an insecure (i.e. not protected by DNSSEC) DNS record in a special way. Possible values are <i>neutral</i> (return a &quot;neutral&quot; result), <i>none</i> (take no special action; this is the default) and <i>fail</i> (return a &quot;fail&quot; result).   </dd> 
<dt><i>UserID (string)</i></dt> 
<dd>Attempts to become the specified userid before starting operations. The value is of the form <i>userid[:group].</i> The process will be assigned all of the groups and primary group ID of the named <i>userid</i> unless an alternate <i>group</i> is specified.  </dd> 
<dt><i>VBR-Certifiers (string)</i></dt> 
<dd>The default certifiers if not specified in X-VBR-Certifiers header field. (Note: Feature is experimental.)  </dd> 
<dt><i>VBR-PurgeFields (string)</i></dt> 
<dd>If set, arranges to remove X-VBR-Certifiers and X-VBR-Type fields on messages prior to sending them. (Note: Feature is experimental.)  </dd> 
<dt><i>VBR-TrustedCertifiers (string)</i></dt> 
<dd>A colon or comma sparated list of trusted certifiers to accept when verifying VBR-Info header field. (Note: Feature is experimental.)  </dd> 
<dt><i>VBR-TrustedCertifiersOnly (Boolean)</i></dt> 
<dd>By default, the certifiers that are in both the trusted certifiers list (above) and those in the message's VBR-Info header field will be checked for vouching. With this option set, the trusted certifiers will be checked and the ones claimed by the message will be ignored. (Note: Feature is experimental.)  </dd> 
<dt><i>VBR-Type (string)</i></dt> 
<dd>This default VBR type if not specified in the X-VBR-Type header field. (Note: Feature is experimental.)  </dd> 
<dt><i>WeakSyntaxChecks (Boolean)</i></dt> 
<dd>Requests that the library continue processing messages even if syntax errors are discovered early in message analysis. This means, for example, that a signed message with a mangled From: field will still proceed to verification even if the author's domain could not be determined.  </dd>
</dl> <h2>NOTES</h2>
<p>When using DNS timeouts (see the <i>DNSTimeout</i> option above), be sure not to use a timeout that is larger than the timeout being used for interaction between <i>sendmail</i> and the filter. Otherwise, the MTA could abort a message while waiting for a reply from the filter, which in turn is still waiting for a DNS reply.</p>
<p>Features that involve specification of IPv4 addresses or CIDR blocks will use the <i><a href="/docs/linux/man/3-inet_addr/">inet_addr</a>(3)</i> function to parse that information. Users should be familiar with the way that function handles the non-trivial cases (for example, &quot;192.0.2/24&quot; and &quot;192.0.2.0/24&quot; are not the same thing).</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/opendkim.conf</i></dt> 
<dd>Default location of this file.</dd>
</dl> <h2>VERSION</h2>
<p>This man page covers version 2.11.0 of <i>opendkim.</i></p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007, 2008, Sendmail, Inc. and its suppliers. All rights reserved.</p>
<p>Copyright (c) 2009-2015, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8), opendkim-lua(3), sendmail(8)</i></p>
<p>RFC5451 - Message Header Field for Indicating Message Authentication Status</p>
<p>RFC5617 - DKIM Author Domain Signing Practises</p>
<p>RFC5965 - An Extensible Format for Email Feedback Reports</p>
<p>RFC6008 - Authentication-Results Registration for Differentiating among Cryptographic Results</p>
<p>RFC6376 - DomainKeys Identified Mail</p>
<p>RFC6651 - Extensions to DomainKeys Identified Mail (DKIM) for Failure Reporting</p>
