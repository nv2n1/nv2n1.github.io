---
title: "Net::IMAP(3)"
name: "net-imap"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-imap/"
description: "Net::IMAP – A client interface to IMAP (Internet Message Access Protocol)."
---

<p>Net::IMAP – A client interface to IMAP (Internet Message Access Protocol).</p>
<p>WARNING: This code is in alpha release. Expect the interface to change release to release.</p> <h2>SYNOPSIS</h2>
<pre><code>"use Net::IMAP;"</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::IMAP&quot; provides a perl interface to the client portion of IMAP (Internet Message Access Protocol).</p>
<p><b>add more meat - describe overall design (commands, responses,</b> <b>callbacks, convenience routines</b></p> <h2>METHODS</h2> <h3>new $host, %options</h3>
<p>Creates a new &quot;Net::IMAP&quot; object, connects to $host on port 143, performs some preliminary setup of the session, and returns a reference to the object.</p>
<p>Once connected, it processes the connection banner sent by the server. If the considers the session to be preauthenticated, &quot;new&quot; notes the fact, allowing commands to be issued without logging in.</p>
<p>The method also issues a &quot;capability&quot; command, and notes the result. If the server does support IMAP4rev1, the method closes the connection and returns &quot;undef&quot;.</p>
<p>The client will use non-synchronizing literals if the server supports the &quot;LITERAL+&quot; extension (RFC2088) and the &quot;NonSyncLits&quot; options is set to 1.</p>
<p>The following &quot;Net::xAP&quot; options are relevant to &quot;Net::IMAP&quot;:</p>
<dl> 
<dt>&quot;Synchronous =&gt; 1&quot;</dt> 
 
<dt>&quot;NonSyncLits =&gt; 0&quot;</dt> 
 
<dt>&quot;Debug =&gt; 0&quot;</dt> 
 
<dt>&quot;InternetDraft =&gt; 0&quot;</dt> 

</dl>
<p>&quot;Net::IMAP&quot; also understands the following options, specific to the module:</p>
<dl> 
<dt>&quot;EOL =&gt; 'lf'&quot;</dt> 
<dd>Controls what style of end-of-line processing to presented to the end-programmer. The default, 'lf', assumes that the programemr wants to fling messages terminated with bare LFs when invoking append, and when fetching messages. In this case, the module will map to/from CRLF accordingly. <p>If &quot;EOL&quot; is set to 'crlf', the assumption is that the programmer wants messages, or portions of messages, to be terminated with CRLF. It also assumes the programmer is providing messages terminated with the string when invoking the &quot;append&quot; method, and will not provide an EOL mapping.</p> </dd>
</dl> <h2>IMAP COMMAND METHODS</h2>
<p>There are numerous commands in the IMAP protocol. Each of these are mapped to a corresponding method in the &quot;Net::IMAP&quot; module.</p>
<p>Some commands can only be issued in certain protocol states. Some commands alter the state of the session. These facts are indicated in the documentation for the individual command methods.</p>
<p>The following list enumerates the protocol states:</p>
<dl> 
<dt>Non-authenticated</dt> 
<dd>The client has not authenticated with the server. Most commands are unavailable in this state.</dd> 
<dt>Authenticated</dt> 
<dd>The client has authenticated with the server.</dd> 
<dt>Selected</dt> 
<dd>The client has opened a mailbox on the server.</dd>
</dl> <h3>noop</h3>
<p>Sends a &quot;noop&quot; command to the server. It is valid in any protocol state.</p>
<p>This method is useful for placating the auto-logout god, or for triggering pending unsolicited responses from the server.</p> <h3>capability</h3>
<p>The &quot;capability&quot; method retrieves the capabilities the IMAP server supports. This method is valid in any protocol state.</p>
<p>The server sends a &quot;capability&quot; response back to the client.</p>
<p>If the response does not indicate support for the &quot;LITERAL+&quot; extension, the &quot;NonSyncLits&quot; option is forced off.</p> <h3>logout</h3>
<p>Logs off of the server. This method is valid in any protocol state.</p> <h3>login $user, $password</h3>
<p>Logs into the server using a simple plaintext password. This method is only valid when the protocol is in the non-authenticated state.</p>
<p>If the server supports RFC2221 (IMAP4 Login Referrals), the completion response could include a referral. See RFC2221 for further information about login referrals.</p>
<p>If successful, the session state is changed to <i>authenticated</i>.</p> <h3>authenticate $authtype, @authinfo</h3>
<p>Logs into the server using the authentication mechanism specified in $authtype. This method is only valid when the protocol is in the non-authenticated state.</p>
<p>The IMAP &quot;authenticate&quot; command is the same as that documented in RFC2222 (Simple Authentication and Security Layer (SASL)), despite the fact that IMAP predates SASL.</p>
<p>If successful, the session state is changed to <i>authenticated</i>.</p>
<p>The following authentication mechanisms are currently supported:</p>
<dl> 
<dt>'login'</dt> 
<dd>This is a variation on the simple login technique, except that the information is transmitted in Base64. This does not provide any additional security, but does allow clients to use &quot;authenticate&quot;.</dd> 
<dt>'cram-md5'</dt> 
<dd>This implements the authentication mechanism defined in RFC2195 (IMAP/POP AUTHorize Extension for Simple Challenge/Response). It uses keyed MD5 to avoid sending the password over the wire.</dd> 
<dt>'anonymous'</dt> 
<dd>This implements the authentication mechanism defined in RFC2245 (Anonymous SASL Mechanism). Anonymous IMAP access is intended to provide access to public mailboxes or newsgroups.</dd>
</dl>
<p>The method returns &quot;undef&quot; is $authtype specifies an unsupported mechanism or if the server does not advertise support for the mechanism. The &quot;has_authtype&quot; method can be used to see whether the server supports a particular authentication mechanism.</p>
<p>In general, if the server supports a mechanism supported by &quot;Net::IMAP&quot;, the &quot;authenticate&quot; command should be used instead of the &quot;login&quot; method.</p> <h3>select $mailbox</h3>
<p>Opens the specified mailbox with the intention of performing reading and writing. This method is valid only when the session is in the authenticated or selected states.</p>
<p>If successful, the server sends several responses: &quot;flags&quot;, &quot;exists&quot;, &quot;resent&quot;, as well as &quot;ok&quot; responses containing a &quot;unseen&quot;, &quot;permanentflags&quot;, &quot;uidnext&quot;, and &quot;uidvalidity&quot; codes. If also changes the session state to <i>selected</i>.</p>
<p>If server returns a &quot;no&quot; response containing a &quot;newname&quot; response code, this means $mailbox does not exist but the server thinks this is because the folder was renamed. In this case, try specifying the new folder name provided with the &quot;newname&quot; response code.</p> <h3>examine $mailbox</h3>
<p>Opens the specified mailbox in read-only mode. This method is valid only when the session is in the authenticated or selected states.</p> <h3>create $mailbox [, $partition]</h3>
<p>Creates the specified mailbox. This method is valid only when the session is in the authenticated or selected states.</p>
<p>The optional $partition argument is only valid with the Cyrus IMAP daemon. Refer to the section 'Specifying Partitions with &quot;create&quot;' the &quot;doc/overview&quot; file for that package for further information. This feature can only be used by administrators creating new mailboxes. Other servers will probably reject the command if this argument is used. The results are undefined if another server accepts a second argument.</p> <h3>delete $mailbox</h3>
<p>Deletes the specified mailbox. Returns &quot;undef&quot; if $mailbox is the currently open mailbox. This method is valid only when the session is in the authenticated or selected states.</p> <h3>rename $oldmailboxname, $newmailboxname [, $partition]</h3>
<p>Renames the mailbox specified in $oldmailbox to the name specified in $newmailbox. This method is valid only when the session is in the authenticated or selected states.</p>
<p>The optional $partition argument is only valid with the Cyrus IMAP daemon. Refer to the section 'Specifying Partitions with &quot;rename&quot;' the &quot;doc/overview&quot; file for that package for further information. This feature can only be used by administrators. Other servers will probably reject the command if this argument is used. The results are undefined if another server accepts a third argument.</p> <h3>subscribe $mailbox</h3>
<p>Subscribe to the specified $mailbox. Subscribing in IMAP is subscribing in Usenet News, except that the server maintains the subscription list. This method is valid only when the session is in the authenticated or selected states.</p> <h3>unsubscribe $mailbox</h3>
<p>Unsubscribe from the specified $mailbox. This method is valid only when the session is in the authenticated or selected states.</p> <h3>list $referencename, $mailbox_pattern</h3>
<p>Send an IMAP &quot;list&quot; command to the server. This method is valid only when the session is in the authenticated or selected states.</p>
<p>Although IMAP folders do not need to be implemented as directories, think of an IMAP reference name as a parameter given to a &quot;cd&quot; or &quot;chdir&quot; command, prior to checking for folders matching $mailbox_pattern.</p>
<p>The $mailbox_pattern parameter allows a couple wildcard characters to list subsets of the mailboxes on the server.</p>
<dl> 
<dt>&quot;*&quot;</dt> 
<dd>Matches zero or more characters at the specified location.</dd> 
<dt>&quot;%&quot;</dt> 
<dd>Like &quot;*&quot;, matches zero or more characters at the specified location, but does not match hierarchy delimiter characters. <p>If the last character in $mailbox_pattern is a &quot;%&quot;, matching levels of hierarchy are also returned. In other words: subfolders.</p> </dd>
</dl>
<p>This method will fail, returning &quot;undef&quot;, if $mailbox_pattern is &quot;*&quot;. This behavior is not built into the IMAP protocol; it is wired into &quot;Net::IMAP&quot;. Doing otherwise could be rude to both the client and server machines. If you want to know why, imagine doing &quot;list('#news.', '*')&quot; on a machine with a full news feed. The &quot;%&quot; character should be used to build up a folder tree incrementally.</p>
<p>If successful, the server sends a series of &quot;list&quot; responses.</p>
<p>Please note that the $referencename is an IMAPism, not a Perl reference. Also note that the wildcards usable in $mailbox_pattern are specific to IMAP. Perl regexps are not usable here.</p> <h3>lsub $referencename, $mailbox_pattern</h3>
<p>Sends an IMAP &quot;lsub&quot; command to the server. The &quot;lsub&quot; command is similar to the &quot;list&quot; command, except that the server only returns subscribed mailboxes. This method is valid only when the session is in the authenticated or selected states.</p>
<p>The parameters are the same as those for the &quot;list&quot; method.</p>
<p>If successful, the server sends a series of &quot;lsub&quot; responses.</p> <h3>status $mailbox, @statusattrs</h3>
<p>Retrieves status information for the specified $mailbox. This method is valid only when the session is in the authenticated or selected states.</p>
<p>Per RFC2060, the @statusattrs can contain any of the following strings:</p>
<ul> <li>messages <p>The number of messages in the mailbox.</p> </li> <li>recent <p>The number of messages with the &quot;\recent&quot; flag set.</p> </li> <li>uidnext <p>The UID expected to be assigned to the next mailbox appended to the mailbox. This requires some explanation. Rather than using this value for prefetching the next UID, it should be used to detect whether messages have been added to the mailbox. The value will not change until messages are appended to the mailbox.</p> </li> <li>uidvalidity <p>The unique identifier validity value of the mailbox.</p> </li> <li>unseen <p>The number of messages without the &quot;\seen&quot; flag set.</p> </li>
</ul>
<p>This method will fail, returning &quot;undef&quot; if $mailbox is the currently open mailbox.</p>
<p>If successful, the server sends one or more &quot;status&quot; responses.</p>
<p>The status operation can be rather expensive on some folder implementations, so clients should use this method sparingly.</p> <h3>append $mailbox, $message [, Flags =&gt; $flaglistref] [, Date =&gt; $date]</h3>
<p>Appends the email message specified in $message to the mailbox specified in $mailbox. This method is valid only when the session is in the authenticated or selected states.</p>
<p>In general, the email message should be a real RFC822 message, although exceptions such as draft messages are reasonable in some situations. Also note that the line terminators in $message need to be CRLF.</p>
<p>The &quot;Flags&quot; option allows a set of flags to be specified for the message when it is appended. Servers are not required to honor this, but most, if not all, do so.</p>
<p>The &quot;Date&quot; option forces the internaldate to the specified value. If $date is a string, the format of the string is &quot;dd-mmm-yyyy hh:mm:ss [-+]zzzz&quot;, where &quot;dd&quot; is the day of the month (starting from 1), &quot;mmm&quot; is the three-character abbreviation for the month name, &quot;yyyy&quot; is the 4-digit year, &quot;hh&quot; is the hour, &quot;mm&quot; is the minutes, &quot;ss&quot; is the seconds, and &quot;[-+]zzzz&quot; is the numeric timezone offset. This happens to be the same format returned by the &quot;internaldate&quot; item from the &quot;fetch&quot; command. If $date is a list reference, it is expected to contain two elements: a time integer and a timezone offset string. The timezone string is expected to be formatted as &quot;[-+]zzzz&quot;. These two values will be used to synthesize a string in the format expected by the IMAP server. As with the &quot;Flags&quot; options, servers are not required to honor the &quot;Date&quot; option, but most, if not all, do so.</p>
<p>Note that the options are specified at the end of the list of method arguments. This is due to the fact that it is possible to have a $mailbox named &quot;Flags&quot; or &quot;Date&quot;. Processing the options at the end of the argument list simplifies argument processing. The order of the arguments will be changed if enough people complain.</p>
<p>If server returns a &quot;no&quot; response containing a &quot;trycreate&quot; response code, this means $mailbox does not exist but the server thinks the command would have succeeded if the an appropriate &quot;create&quot; command was issued. On the other hand, failure with no &quot;trycreate&quot; response code generally means that a &quot;create&quot; should not be attempted.</p> <h3>check</h3>
<p>Ask the server to perform a checkpoint of its data. This method is valid only when the session is in the selected state.</p>
<p>While not always needed, this should be called if the client issues a large quantity of updates to a folder in an extended session.</p> <h3>close</h3>
<p>Close the current mailbox. This method is valid only when the session is in the selected state.</p>
<p>If successful, the session state is changed to <i>authenticated</i>.</p> <h3>expunge</h3>
<p>Delete messages marked for deletion. This method is valid only when the session is in the selected state.</p>
<p>If successful, the server sends a series of &quot;expunge&quot; responses.</p>
<p>It will return &quot;undef&quot; is the mailbox is marked read-only.</p> <h3>search [Charset =&gt; $charset,] @searchkeys</h3>
<p>Searches the mailbox for messages matching the criteria contained in @searchkeys. This method is valid only when the session is in the selected state.</p>
<p>The @searchkeys list contains strings matching the format described in Section 6.4.4 of RFC2060.</p>
<p>If successful, the server send zero or more &quot;search&quot; responses. Lack of a &quot;search&quot; response means the server found no matches. Note that the server can send the results of one search in multiple responses.</p> <h3>fetch $msgset, 'all'|'full'|'fast'|$fetchattr|@fetchattrs</h3>
<p>Retrieves data about a set of messages. This method is valid only when the session is in the selected state.</p>
<p>The $msgset parameter identifies the set of messages from which to retrieve the items of interest. The notation accepted is similar to that found in &quot;.newsrc&quot; files, except that &quot;:&quot; is used to specify ranges, instead of &quot;-&quot;. Thus, to specify messages 1, 2, 3, 5, 7, 8, 9, the following string could be used: '1:3,5,7:9'. The character &quot;*&quot; can be used to indicate the highest message number in the mailbox. Thus, to specify the last 4 messages in an 8-message mailbox, you can use '5-*'.</p>
<p>The following list enumerates the items that can be retrieved with &quot;fetch&quot;. Refer to Section 6.4.5 of RFC2060 for a description of each of these items.</p>
<ul> <li>body[$section]&lt;$partial&gt;</li> <li>body.peek[$section]&lt;$partial&gt; <p>Important: the response item returned for a &quot;body.peek&quot; is &quot;body&quot;.</p> </li> <li>bodystructure</li> <li>body</li> <li>envelope</li> <li>flags</li> <li>internaldate</li> <li>rfc822</li> <li>rfc822.header</li> <li>rfc822.size</li> <li>rfc822.text</li> <li>uid</li>
</ul>
<p>Please note that the items returning messages, or portion of messages, return strings terminated with CRLF.</p>
<p>RFC2060 also defines several items that are actually macros for other sets of items:</p>
<ul> <li>all <p>A macro equivalent to &quot;('flags', 'internaldate', 'rfc822.size', 'envelope')&quot;.</p> </li> <li>full <p>A macro equivalent to &quot;('flags', 'rfc822.size', 'envelope', 'body')&quot;.</p> </li> <li>fast <p>A macro equivalent to &quot;('flags', 'internaldate', 'rfc822.size')&quot;.</p> </li>
</ul>
<p>The &quot;all&quot;, &quot;full&quot;, and &quot;fast&quot; items are not intended to be used with other items.</p>
<p>If successful, the server responses with one or more &quot;fetch&quot; responses.</p>
<p>If the completion response from a &quot;fetch&quot; command is &quot;no&quot;, the client should send a &quot;noop&quot; command, to force any pending expunge responses from the server, and retry the &quot;fetch&quot; command with $msgset adjusted accordingly.</p> <h3>store $msgset, $itemname, @storeattrflags</h3>
<p>Sets various attributes for the messages identified in $msgset. This method is valid only when the session is in the selected state.</p>
<p>The $msgset parameter is described in the section describing &quot;fetch&quot;.</p>
<p>The $itemname can be one of the following:</p>
<ul> <li>flags <p>Replaces the current flags with the flags specified in @storeattrflags.</p> </li> <li>+flags <p>Adds the flags specified in @storeattrflags to the current flags.</p> </li> <li>-flags <p>Removes the flags specified in @storeattrflags from the current flags.</p> </li>
</ul>
<p>The $itemname can also have &quot;.silent&quot; appended, which causes the server to not send back update responses for the messages.</p>
<p>If successful, and &quot;.silent&quot; is used used in $itemname, the server response with a series of &quot;fetch&quot; responses reflecting the updates to the specified messages.</p>
<p>If the completion response from a &quot;store&quot; command is &quot;no&quot;, the client should send a &quot;noop&quot; command, to force any pending expunge responses from the server, and retry the &quot;store&quot; command with $msgset adjusted accordingly.</p>
<p>The @storeattrflags is a list of flag strings.</p> <h3>copy $msgset, $mailbox</h3>
<p>Copy the messages $msgset to the specified mailbox. This method is valid only when the session is in the selected state.</p>
<p>The $msgset parameter is described in the section describing &quot;fetch&quot;.</p>
<p>If server returns a &quot;no&quot; response containing a &quot;trycreate&quot; response code, this means $mailbox does not exist but the server thinks the command would have succeeded if the an appropriate &quot;create&quot; command was issued. On the other hand, failure with no &quot;trycreate&quot; response code generally means that a &quot;create&quot; should not be attempted.</p> <h3>uid_copy $msgset, $mailbox</h3>
<p>A variant of &quot;copy&quot; that uses UIDs in $msgset, instead of message numbers. This method is valid only when the session is in the selected state.</p> <h3>uid_fetch $msgset, 'all'|'full'|'fast'|$fetchattr|@fetchattrs</h3>
<p>A variant of &quot;fetch&quot; that uses UIDs, instead of message numbers, in $msgset and &quot;fetch&quot; responses. This method is valid only when the session is in the selected state.</p> <h3>uid_search [Charset =&gt; $charset,] @searchkeys</h3>
<p>A variant of &quot;search&quot; that uses UIDs, instead of message numbers, in $msgset and &quot;search&quot; responses. This method is valid only when the session is in the selected state.</p> <h3>uid_store $msgset, $itemname, @storeattrflags</h3>
<p>A variant of &quot;store&quot; that uses UIDs, instead of message numbers, in $msgset and &quot;fetch&quot; responses. This method is valid only when the session is in the selected state.</p> <h2>CONVENIENCE ROUTINES</h2>
<p>In addition to the core protocol methods, &quot;Net::IMAP&quot; provides several methods for accessing various pieces of information.</p> <h3>is_preauth</h3>
<p>Returns a boolean valud indicating whether the IMAP session is preauthenticated.</p> <h3>banner</h3>
<p>Returns the banner string issued by the server at connect time.</p> <h3>capabilities</h3>
<p>Returns the list of capabilities supported by the server, minus the authentication capabilities. The list is not guaranteed to be in any specific order.</p> <h3>has_capability $capname</h3>
<p>Returns a boolean value indicating whether the server supports the specified capability.</p> <h3>authtypes</h3>
<p>Returns a list of authentication types supported by the server.</p> <h3>has_authtype $authname</h3>
<p>Returns a boolean value indicating whether the server supports the specified authentication type.</p> <h3>qty_messages</h3>
<p>Returns the quantity of messages in the currently selected folder.</p> <h3>qty_recent</h3>
<p>Returns the quantity of recent messages in the currently selected folder.</p> <h3>first_unseen</h3>
<p>Returns the message number of the first unseen messages in the currently selected folder.</p> <h3>uidvalidity</h3>
<p>Returns the &quot;uidvalidity&quot; value for the currently selected folder. This is useful for IMAP clients that cache data in persistent storage. Cache data for a mailbox should only be considered valid if the &quot;uidvalidity&quot; is the same for both cached data and the remote mailbox. See Section 2.3.1.1 of RFC2060 for further details.</p> <h3>uidnext</h3>
<p>Returns the &quot;uidnext&quot; value for the currently selected folder.</p> <h3>permanentflags</h3>
<p>Returns the list of permanent flags the server has identified for the currently open mailbox.</p>
<p>If a &quot;\*&quot; flag is present, the server allows new persistent keywords to be created.</p> <h3>is_permanentflag $flag</h3>
<p>Returns a boolean value indicating whether the server considers $flag to be a permanent flag.</p> <h3>flags</h3>
<p>Returns a list of the flags associated with the mailbox.</p> <h3>has_flag $flag</h3>
<p>Returns a boolean value indicating whether the given $flag is defined for the mailbox.</p> <h3>mailbox</h3>
<p>Returns the name of the currently open mailbox. Returns &quot;undef&quot; if no mailbox is currently open.</p> <h3>is_readonly</h3>
<p>Returns a boolean value indicating whether the currently open mailbox is read-only.</p> <h2>NAMESPACE EXTENSION</h2>
<p>The following methods are available if the server advertises support for RFC2342 (IMAP4 Namespace). Refer to that RFC for additional information.</p> <h3>namespace</h3>
<p>Sends a &quot;namespace&quot; command to the server, if the server advertises support for the extension extension.</p> <h2>ACCESS CONTROL EXTENSION</h2>
<p>The following methods are available if the server advertises support for RFC2086 (IMAP4 ACL Extension). Refer to that RFC for additional information.</p> <h3>setacl $mailbox, $identifier, $modrights</h3>
<p>Sets the access control list for $identifier on $mailbox according to the rights contained in $modrights.</p>
<p>The $identifier typically identifies an account name, but can also specify abstract entities, such as groups.</p>
<p>The format for $modrights is documented in RFC2086.</p> <h3>getacl $mailbox</h3>
<p>Retrieves the access control list for $mailbox.</p> <h3>deleteacl $mailbox, $identifier</h3>
<p>Deletes all access control list entries for $identifier from $mailbox.</p> <h3>listrights $mailbox, $identifier</h3>
<p>List the rights available to $identifier for $mailbox.</p> <h3>myrights $mailbox</h3>
<p>List the rights the current user has for $mailbox.</p> <h2>QUOTA EXTENSION</h2>
<p>The following methods are available if the server advertises support for RFC2087 (IMAP4 Quota Extension). Refer to that RFC for additional information.</p> <h3>getquota $quotaroot</h3>
<p>Lists the resource usage and limits for $quotaroot.</p> <h3>setquota $quotaroot, @setquotalist</h3>
<p>Sets the resource limits for $quotaroot to @setquotalist.</p>
<p>Valid values for @setquotalist are server-dependant.</p> <h3>getquotaroot $mailbox</h3>
<p>Lists the quota roots for $mailbox.</p> <h2>UIDPLUS EXTENSION</h2>
<p>The following method is available if the server advertises support for RFC2359 (IMAP4 UIDPLUS Extension). Refer to that RFC for additional information.</p> <h3>uid_expunge $msgset</h3>
<p>A variant of &quot;expunge&quot; that allows the operation to be narrowed to the messages with UIDs specified in $msgset.</p>
<p>The $msgset parameter is described in the section describing &quot;fetch&quot;.</p> <h2>CALLBACKS</h2>
<p>Many of the command methods result in the server sending back response data. &quot;Net::IMAP&quot; processes each response by parsing the data, packages it in an appropriate object, and optionally calls a programmer-defined callback for the response. This callback mechanism is how programmers get access to the data retrieved from the server.</p> <h3>set_untagged_callback $item, $coderef</h3>
<p>Assigns a programmer-defined code reference to the associated untagged response. When an untagged response matching $item is received, $coderef is called, with the IMAP object and the associated response object passed as parameters.</p>
<p>The default callback for the &quot;ok&quot;, &quot;bye&quot;, &quot;bad&quot;, and &quot;no&quot; untagged responses includes code to output the text from &quot;alert&quot; responses to stderr, using &quot;carp&quot;. If you set your own callback for these responses, be sure to code handle &quot;alert&quot; codes. Per Section 7.1 of RFC2060, clients are required to clearly display &quot;alert&quot; messages to users.</p> <h2>RESPONSE OBJECTS</h2>
<p>As mention in the previous section, responses are parsed and packaged into response objects, which are then passed to callbacks. Each type of response has a corresponding object class. This section describes the various response objects provided.</p>
<p>All of the class names itemized below are prefixed with &quot;Net::IMAP&quot;.</p>
<p>As a general rule, IMAP &quot;nil&quot; items are set to &quot;undef&quot; in the parsed data, and IMAP parenthetical lists are converted to list references (of one form or another). In addition, atoms, quoted strings, and literals are presented as Perl strings.</p>
<p>The condition responses (&quot;ok&quot;, &quot;no&quot;, &quot;bad&quot;, &quot;bye&quot;, and &quot;preauth&quot;) can include a response code. Refer to Section 7.1 in RFC2060 for a description of each of the standard response codes.</p> <h2>Response</h2>
<p>This is the object class for completion responses.</p> <h3>is_tagged</h3>
<p>Returns a boolean value indicating whether the response is tagged. In the case of tagged completion responses, this value is always 1.</p> <h3>has_trycreate</h3>
<p>Returns a boolean value indicating whether the &quot;TRYCREATE&quot; response code is present in the response. This can be used after a failed &quot;append&quot; or &quot;copy&quot; command to determine whether the server thinks the operation would succeed if a &quot;create&quot; was issued for the associated mailbox.</p> <h2>UntaggedResponse</h2>
<p>This class is common to all untagged server responses.</p> <h3>tag</h3>
<p>Returns a string containing the tag associated with the response. In the case of untagged responses, this is always &quot;*&quot;.</p> <h3>is_tagged</h3>
<p>Returns a boolean value indicating whether the response is tagged. Obviously, in the case of untagged responses, this value is always 0.</p> <h3>parent</h3>
<p>Returns a reference to the parent IMAP object.</p> <h2>Ok</h2>
<p>This is a container for untagged &quot;ok&quot; responses from the server.</p> <h3>code</h3>
<p>Returns a list reference containing response code elements in the response. Returns &quot;undef&quot; if no response code is present.</p> <h3>name</h3>
<p>Returns the name of the response. In the case of &quot;Ok&quot;, this returns 'ok'. This method is provided as a convenience for end-programmers wanting to write one common subroutine for one or more of the responses &quot;Ok&quot;, &quot;No&quot;, &quot;Bad&quot;, and &quot;Bye&quot;.</p> <h2>No</h2>
<p>This is a container for untagged &quot;no&quot; responses from the server.</p> <h2>Bad</h2>
<p>This is a container for untagged &quot;bad&quot; responses from the server.</p> <h2>Bye</h2>
<p>This is a container for untagged &quot;bye&quot; responses from the server.</p> <h2>Expunge</h2>
<p>This is a container for &quot;expunge&quot; responses from the server.</p>
<p>The information returned by &quot;qty_messages&quot; is automatically updated when &quot;expunge&quot; responses are received.</p> <h3>msgnum</h3>
<p>Returns the message number specified in the &quot;expunge&quot; response.</p> <h2>Capability</h2>
<p>This is a container for &quot;capability&quot; responses.</p> <h3>capabilities</h3>
<p>Returns the list of capabilities supported by the server, minus the authentication capabilities. The list is not guaranteed to be in any specific order.</p> <h3>has_capability $capname</h3>
<p>Returns a boolean value indicating whether the server supports the specified capability.</p> <h3>authtypes</h3>
<p>Returns a list of authentication types supported by the server.</p> <h3>has_authtype $authname</h3>
<p>Returns a boolean value indicating whether the server supports the specified authentication type.</p> <h2>List</h2>
<p>This is a container for &quot;list&quot; responses.</p> <h3>mailbox</h3>
<p>Returns the name of the mailbox contained in the object.</p> <h3>delimiter</h3>
<p>Returns the hierarchy delimiter associated with the mailbox.</p> <h3>flags</h3>
<p>Returns a list of the flags associated with the mailbox.</p> <h3>has_flag $flag</h3>
<p>Returns a boolean value indicating whether the given $flag is defined for the mailbox.</p> <h2>List</h2>
<p>This is a container for &quot;lsub&quot; responses. It provides the same interface as the &quot;Net::IMAP::List&quot; class.</p> <h2>Fetch</h2>
<p>This is a container for &quot;fetch&quot; responses.</p>
<p>Responses for partial fetches bear special mention. While both the starting byte and quantity of bytes are specified when doing partial fetches with the &quot;fetch&quot; command, the corresponding response will only show the starting byte. In other words, the command &quot;$imap-&gt;fetch(1, 'body[]&lt;0.1024&gt;'&quot; will, if successful, result in a fetch response item of &quot;body[]&lt;0&gt;&quot; containing a 1024 octet value. To match a given response for a partial fetch, you might need to use &quot;length&quot; to match it up with the corresponding item specified in the &quot;fetch&quot; command.</p> <h3>msgnum</h3>
<p>Returns the message number identified in the response.</p> <h3>items</h3>
<p>Returns the list of data item names contained in the response. The list is not guaranteed to be in any specific order.</p> <h3>item $item</h3>
<p>Returns the data associated with the specified data item.</p>
<p>The following list enumerates the data types associated with each fetch item:</p>
<dl> 
<dt>envelope</dt> 
<dd>Net::IMAP::Envelope</dd> 
<dt>bodystructure</dt> 
<dd>Net::IMAP::BodyStructure</dd> 
<dt>body</dt> 
<dd>Net::IMAP::BodyStructure</dd> 
<dt>flags</dt> 
<dd>Net::IMAP::Flags</dd> 
<dt>UID</dt> 
<dd>Integer</dd> 
<dt>rfc822.size</dt> 
<dd>Integer</dd> 
<dt><i>default</i></dt> 
<dd>String</dd>
</dl> <h2>Status</h2>
<p>This is a container for &quot;status&quot; responses.</p> <h3>mailbox</h3>
<p>Returns a string containing the mailbox the status information is associated with.</p> <h3>items</h3>
<p>Returns the list of status items contains in the status response.</p> <h3>item $item</h3>
<p>Returns the value of the $item status item.</p> <h2>Search</h2>
<p>This is a container for &quot;search&quot; responses.</p> <h3>msgnums</h3>
<p>Returns the list of message numbers contained in the response.</p> <h2>Flags</h2>
<p>This is a container for &quot;flags&quot; responses.</p> <h3>flags</h3>
<p>Returns the list of flags contained in the response.</p> <h3>has_flag $flag</h3>
<p>Returns a boolean value indicating whether the specified flag is contained in the response.</p>
<p>As a convenience, the information from the &quot;flags&quot; response is also stored in the parent &quot;Net::IMAP&quot; object, and is available via &quot;Net::IMAP&quot; versions of the &quot;flags&quot; and &quot;has_flags&quot; methods.</p> <h2>Exists</h2>
<p>This is a container for &quot;exists&quot; responses.</p> <h3>exists</h3>
<p>Returns the quantity of messages in the currently selected mailbox.</p>
<p>This is information is also available in the &quot;qty_messages&quot; method in the &quot;Net::IMAP&quot; class.</p> <h2>Recent</h2>
<p>This is a container for &quot;recent&quot; responses.</p> <h3>recent</h3>
<p>Returns the number of messages with the &quot;\recent&quot; flag set.</p>
<p>This information is also available in the &quot;qty_recent&quot; method in the &quot;Net::IMAP&quot; class.</p> <h2>Namespace</h2>
<p>This is a container for &quot;namespace&quot; responses.</p> <h3>personal [$namespace]</h3>
<p>With no argument specified, returns a list of personal namespaces. If $namespace is specified, returns the delimiter character for the specific personal namespace.</p> <h3>other_users [$namespace]</h3>
<p>With no argument specified, returns a list of other users' namespaces. If $namespace is specified, returns the delimiter character for the specific other users' namespace.</p> <h3>shared [$namespace]</h3>
<p>With no argument specified, returns a list of shared namespaces. If $namespace is specified, returns the delimiter character for the specific shared namespace.</p> <h2>ACL</h2>
<p>This is a container for &quot;acl&quot; responses&gt;</p> <h3>mailbox</h3>
<p>Returns the name of the mailbox associated with the given ACL data.</p> <h3>identifiers</h3>
<p>Returns a list of identifiers contained in the ACL data.</p> <h3>identifier $identifier</h3> <h2>Listrights</h2>
<p>This is a container for &quot;listrights&quot; responses.</p> <h3>mailbox</h3>
<p>Returns the name of the mailbox associated with the given rights.</p> <h3>identifier</h3>
<p>Returns a string containing the identifier associated with the rights.</p> <h3>rights</h3>
<p>Returns a string containing the rights contained in the response.</p> <h2>Myrights</h2>
<p>This is a container for &quot;myrights&quot; responses</p> <h3>mailbox</h3>
<p>Returns the name of the mailbox associated with the given rights.</p> <h3>rights</h3>
<p>Returns a string containing the rights contained in the response.</p> <h2>Quota</h2>
<p>This is a container for &quot;quota&quot; responses.</p> <h3>quotaroot</h3>
<p>Returns a string containing the name of the quota root in the response.</p> <h3>quotas</h3>
<p>Returns a list of the quotas contained in the response.</p> <h3>usage $quota</h3>
<p>Returns the usage value associated with the given $quota. Returns &quot;undef&quot; is the given $quota is not present in the response.</p> <h3>limit $quota</h3>
<p>Returns the usage limit associated with the given $quota. Returns &quot;undef&quot; is the given $quota is not present in the response.</p> <h2>Quotaroot</h2>
<p>This is a container for &quot;quotaroot&quot; responses.</p> <h3>mailbox</h3>
<p>Returns the name of the mailbox associated with the quotaroot data.</p> <h3>quotaroots</h3>
<p>If called in an array context, returns the list of quotaroots associated with the mailbox. If called in a scalar context, returns a list reference.</p> <h2>MISC FETCH OBJECTS</h2>
<p>A &quot;fetch&quot; response can be relatively complicated. This section documents various classes and methods associated with the various pieces of information available in &quot;fetch&quot; responses.</p> <h2>BodyStructure</h2>
<p>This is a container for &quot;bodystructure&quot; items in &quot;fetch&quot; responses.</p> <h3>type</h3>
<p>Returns a string containing the MIME type of the message. This is the left-hand portion of a MIME media type. For example, the type of &quot;text/plain&quot; is &quot;text&quot;.</p> <h3>subtype</h3>
<p>Returns a string containing the MIME subtype of the message. This is the right-hand portion of a MIME media type. For example, the subtype of &quot;text/plain&quot; is &quot;plain&quot;.</p> <h3>parameters</h3>
<p>Returns a reference to a hash containing the key/value attribute pairs in the &quot;Content-Type&quot; field.</p>
<p>If, for example, the &quot;Content-Type&quot; field was:</p>

<pre>  Content-Type: text/plain; charset=us-ascii
</pre>
<p>The hash would contain one entry the a key of &quot;charset&quot;, and a value of &quot;us-ascii&quot;. The key is always forced to be lowercase, but the case of the value is retained from the server.</p> <h3>disposition</h3>
<p>Returns the disposition type in the &quot;Content-Disposition&quot; field. Returns &quot;undef&quot; if no such field exists.</p> <h3>disp_parameters</h3>
<p>Returns a reference to a hash containing the key/value attributer pairs in the &quot;Content-Disposition&quot; field. A reference to an empty hash is returned if no such field exists, or if there are no parameters in the field.</p> <h3>language</h3>
<p>Returns a reference to a list of the language tags present in the &quot;Content-Language&quot; field. Returns a reference to an empty hash if no such field is present.</p> <h2>Multipart</h2>
<p>This is a container for &quot;BodyStructure&quot; objects that are multipart entities.</p> <h3>parts</h3>
<p>Returns a list reference of the body parts contained in the multipart entity.</p> <h2>Bodypart</h2>
<p>This is a container for singlepart entities in &quot;BodyStructure&quot; and &quot;Multipart&quot; objects.</p> <h3>id</h3>
<p>Return a string containing the contents of the &quot;Content-ID&quot; field, if one is present, otherwise returns undef.</p> <h3>description</h3>
<p>Return a string containing the contents of the &quot;Content-Description&quot; field, if one is present, otherwise returns undef.</p> <h3>encoding</h3>
<p>Returns a string containing the contents of the &quot;Content-Transfer-Encoding&quot; field. Returns &quot;undef&quot; if no such field is in the entity.</p> <h3>size</h3>
<p>Returns the number of octets in the entity.</p> <h3>lines</h3>
<p>If the MIME content type is &quot;message/rfc822&quot; or the major type is &quot;text&quot;, returns the number of lines in the entity, else returns &quot;undef&quot;.</p> <h3>envelope</h3>
<p>If the MIME content type is &quot;message/rfc822&quot;, returns a &quot;Net::IMAP::Envelope&quot; object, otherwise returns undef.</p> <h3>bodystructure</h3>
<p>If the MIME content type is &quot;message/rfc822&quot;, returns a &quot;Net::IMAP::BodyStructure&quot; object, otherwise returns undef.</p> <h3>md5</h3>
<p>Returns a string containing the contents of the &quot;Content-MD5&quot; field. Returns &quot;undef&quot; if no such field is in the entity.</p> <h2>Envelope</h2>
<p>This is a container for envelope data in &quot;fetch&quot; responses.</p>
<p>For those familiar with SMTP, this is not the same type envelope. Rather, it is a composite structure containing key source, destination, and reference information in the message. When retrieved from the server, it is populated into a &quot;Net::IMAP::Envelope&quot; object. The following methods are available.</p> <h3>date</h3>
<p>Returns a string with the contents of the &quot;Date&quot; field.</p> <h3>subject</h3>
<p>Returns a string with the contents of the &quot;Subject&quot; field.</p> <h3>from</h3>
<p>Returns a list reference of &quot;Net::IMAP::Addr&quot; objects with the contents of the &quot;From&quot; field.</p> <h3>sender</h3>
<p>Returns a list reference of &quot;Net::IMAP::Addr&quot; objects with the contents of the &quot;Sender&quot; field. If no &quot;Sender&quot; field is present in the message, the server will default it to the contents of the &quot;From&quot; field.</p> <h3>reply_to</h3>
<p>Returns a list reference of &quot;Net::IMAP::Addr&quot; objects with the contents of the &quot;Reply-To&quot; field. If no &quot;Reply-To&quot; field is present in the message, the server will default it to the contents of the &quot;From&quot; field.</p> <h3>to</h3>
<p>Returns a list reference of &quot;Net::IMAP::Addr&quot; objects with the contents of the &quot;To&quot;field. Will return &quot;undef&quot; if no &quot;To&quot; field exists in the message.</p> <h3>cc</h3>
<p>Returns a list reference of &quot;Net::IMAP::Addr&quot; objects with the contents of the &quot;Cc&quot; field. Will return &quot;undef&quot; if no &quot;Cc&quot; field exists in the message.</p> <h3>bcc</h3>
<p>Returns a list reference of &quot;Net::IMAP::Addr&quot; objects with the contents of the &quot;Bcc&quot; field. Will return &quot;undef&quot; if no &quot;Bcc&quot; field exists in the message.</p> <h3>in_reply_to</h3>
<p>Returns a string with the contents of the &quot;In-Reply-To&quot; field. Returns &quot;undef&quot; if no such field is present in the message.</p> <h3>message_id</h3>
<p>Returns a string with the contents of the &quot;Date&quot; field. Returns &quot;undef&quot; if no such field is present in the message.</p> <h2>Addr</h2>
<p>This is a container for address structures in &quot;Envelope&quot; objects.</p> <h3>phrase</h3>
<p>Returns a string containing the phrase portion of the address, or &quot;undef&quot; if no phrase is present.</p> <h3>route</h3>
<p>Returns a string containing the route portion of the address, or &quot;undef&quot; if no route information is present.</p> <h3>localpart</h3>
<p>Returns a string containing the localpart portion of the address, or &quot;undef&quot; if no localpart is present.</p> <h3>domain</h3>
<p>Returns a string containing the domain portion of the address, or &quot;undef&quot; if no domain is present.</p> <h3>as_string</h3>
<p>Returns a string representation of the contents of the object.</p> <h2>CAVEATS</h2>
<p>Minimal testing has been done against the various IMAP server implementations. Refer to &quot;BUGS&quot; for known bugs/malfeatures.</p> <h2>AUTHOR</h2>
<p>Kevin Johnson &lt;<i>kjj@pobox.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-1999 Kevin Johnson &lt;kjj@pobox.com&gt;.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
