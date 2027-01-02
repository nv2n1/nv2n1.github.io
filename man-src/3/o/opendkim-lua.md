---
title: "opendkim-lua(3)"
name: "opendkim-lua"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opendkim-lua/"
description: "opendkim-lua – Programming the OpenDKIM filter using Lua scripts"
---

<p><b>opendkim-lua</b> - Programming the OpenDKIM filter using Lua scripts</p> <h2>DESCRIPTION</h2>
<p>The OpenDKIM filter has hooks to run user-provided scripts for making policy decisions regarding signatures to add on outbound messages or verification and acceptance of messages inbound. The hooks take the form of multiple Lua scripts which, if defined, are run at important points during processing of a message.</p>
<p>For a full description of the Lua language, consult Lua programming references (see below for a starting point). This man page only describes the use of Lua in the context of OpenDKIM, specifically the functions and global variables OpenDKIM provides for use in user-constructed scripts beyond what Lua provides by default.</p>
<p>Unless otherwise noted, all functions described below return a single result; on success they return the requested data, and on error they return the Lua constant &quot;nil&quot;.</p>
<p>Four scripting hooks are provided. They are as follows:</p>
<dl> 
<dt><i>setup</i></dt> 
<dd>The setup script is run after all headers for the message have been received but before any DKIM operations have started. At this point the user can examine the available header fields to decide whether the message should be signed or verified (or both) and, if signing, which key(s) should be used to add signatures and which signature features are desired.</dd> 
<dt><i>screen</i></dt> 
<dd>The screen script is run after the DKIM verification context has been established. The main purpose of this script is to give the user an opportunity to examine the message header fields compared to the available DKIM signatures and determine which, if any, should be ignored during verification. For example, the user might decide only signatures added by domains exactly matching that in the From: domain are acceptable, and the rest should be ignored.</dd> 
<dt><i>statistics</i></dt> 
<dd>The statistics script is run after all of the DKIM verification and signing work has been completed but before any final message handling is done. The main purpose of this script is to give the user an opportunity to examine the message or its signatures and make arbitrary additional statistical observations that should be recorded by the statistics module. (Experimental feature not enabled for this installation.)</dd> 
<dt><i>final</i></dt> 
<dd>The final script is run after all of the DKIM verification and signing work has been completed. The user has an opportunity to examine the results of all of the signature evaluations and make a decision about whether or not the message should be accepted, rejected, discarded, quarantined, etc. If the message is accepted, any signatures requested earlier will be added to the messages before it is released.</dd>
</dl> <h2>GLOBAL VARIABLES</h2>
<p>The following global variable(s) are provided for all user scripts:</p>
<dl> 
<dt><i>ctx</i></dt> 
<dd>This is a generic context pointer referring to the context in which the filtering operation is being performed. It represents a single message in progress, and the connection that accepted it.</dd>
</dl> <h2>SETUP SCRIPT FUNCTIONS</h2>
<p>These functions are made available to Lua for processing a message through the setup script:</p>
<dl> 
<dt><b>odkim.check_popauth(ctx)</b></dt> 
<dd>Returns 1 if the SMTP client represented by <i>ctx</i> is coming from an IP address found in the POPAUTH database (if enabled and configured), and 0 otherwise. Returns the Lua constant &quot;nil&quot; if the POPAUTH database is not enabled or not configured.</dd> 
<dt><b>odkim.db_check(db, string)</b></dt> 
<dd>Returns 1 if <i>db</i> refers to a valid database handle (see <b>odkim.get_dbhandle()</b> below) and <i>string</i> is found in that database, and 0 otherwise. If an error occurs, the Lua constant &quot;nil&quot; is returned.</dd> 
<dt><b>odkim.db_close(db)</b></dt> 
<dd>Closes the specified data set. Returns 1. The current implementation will conduct data set garbage collection when the script terminates, so this is not strictly necessary, but is recommended.</dd> 
<dt><b>odkim.db_open(name[, icase])</b></dt> 
<dd>Opens the data set specified by <i>name.</i> If <i>icase</i> is provided and is &quot;true&quot;, then queries into the database will be case-insensitive. See the <i>opendkim(8)</i> man page for information on specifying a data set. On success, returns a handle that can be passed to <b>odkim.db_check();</b> raises an exception on failure.</dd> 
<dt><b>odkim.export(ctx, name, value[, name2, value2[, ...]])</b></dt> 
<dd>Exports variables named with their corresponding values so that they will be available to later scripts.</dd> 
<dt><b>odkim.get_clienthost(ctx)</b></dt> 
<dd>Returns the name of the host on the other end of the SMTP connection sending the current message. This is usually a hostname, but might be an IP address in square brackets if the SMTP client's IP address does not have a name associated with it.</dd> 
<dt><b>odkim.get_clientip(ctx)</b></dt> 
<dd>Returns the IP address of the client on the other end of the SMTP connection sending the current message as a string. Both IPv4 and IPv6 addresses are supported.</dd> 
<dt><b>odkim.get_dbhandle(ctx, db)</b></dt> 
<dd>Returns a handle for the requested database that can be used in later queries. The value of <i>db</i> should be one of <i>DB_MTAS</i> (database of MTA names whose mail should be signed), <i>DB_MACROS</i> (database of MTA macro checks to be done when determining signing), <i>DB_DOMAINS</i> (database of domains to be signed), <i>DB_SIGNINGTABLE</i> (database of signing table entries), <i>DB_THIRDPARTY</i> (database of third party signatures to be trusted) and <i>DB_DONTSIGNTO</i> (database of recipients whose mail should not be signed). If the requested database is not set in the current configuration file, a Lua &quot;nil&quot; is returned.</dd> 
<dt><b>odkim.get_envfrom(ctx)</b></dt> 
<dd>Retrieves the SMTP envelope sender address for the message represented by <i>ctx.</i></dd> 
<dt><b>odkim.get_fromdomain(ctx)</b></dt> 
<dd>Retrieves the domain name of the sender of the message represented by <i>ctx.</i></dd> 
<dt><b>odkim.get_header(ctx, name, n)</b></dt> 
<dd>Retrieves the string contained in instance <i>n</i> of the header field called <i>name</i> from the message represented by <i>ctx,</i> or the Lua constant &quot;nil&quot; if there was no such header field. Header field numbering starts at 0, so use 0 for the first instance, 1 for the second, etc. For example: <p>fromaddr = odkim.get_header(ctx, &quot;From&quot;, 0)</p> <p>This will return the value of the first (and hopefully only) &quot;From&quot; header field. Negative values of <i>n</i> count backwards from the end of the set of header fields, so:</p> <p>rcvd = odkim.get_header(ctx, &quot;Received&quot;, -2)</p> <p>will retrieve the second-last Received: header field on the message.</p> </dd> 
<dt><b>odkim.get_mtasymbol(ctx, name)</b></dt> 
<dd>Retrieves the value of the symbol called <i>name</i> from the MTA connection represented by <i>ctx,</i> or the Lua constant &quot;nil&quot; if the requested symbol was not available at the time of the request.</dd> 
<dt><b>odkim.get_rcpt(ctx, n)</b></dt> 
<dd>Returns the <i>nth</i> envelope recipient for the message represented by <i>ctx.</i> Recipient numbering starts at 0, so for the first recipient, use 0 for <i>n.</i> If <i>n</i> references an out-of-range value, the Lua constant &quot;nil&quot; is returned.</dd> 
<dt><b>odkim.get_rcptarray(ctx)</b></dt> 
<dd>Returns the envelope recipients for the message represented by <i>ctx</i> in a single Lua array.</dd> 
<dt><b>odkim.internal_ip(ctx)</b></dt> 
<dd>Returns 1 if the SMTP client is coming from an internal IP address, and 0 otherwise.</dd> 
<dt><b>odkim.log(ctx, log)</b></dt> 
<dd>Logs the string <i>log</i> if the current configuration requested logging. (Checking current configuration is why the <i>ctx</i> parameter is required.)</dd> 
<dt><b>odkim.rcpt_count(ctx)</b></dt> 
<dd>Returns the count of envelope recipients on the message.</dd> 
<dt><b>odkim.replace_header(ctx, name, n, newval)</b></dt> 
<dd>Retrieves the value of in instance <i>n</i> of header field <i>name</i> in the message referenced by <i>ctx</i> and replaces it with the string in <i>newval.</i> See <i>odkim.get_header()</i> above for more information about possible parameter values for <i>n.</i> Note that this only changes the content of the header field used when generating or verifying the signature; the actual delivered message is not modified. This can be used to anticipate how an intermediate mail transfer agent might alter the message, thus correcting an avoidable signature invalidation.</dd> 
<dt><b>odkim.resign(ctx)</b></dt> 
<dd>Arranges that the arriving message will be verified and then re-signed in a single operation. Returns 1 on success or the Lua constant &quot;nil&quot; on failure.</dd> 
<dt><b>odkim.set_result(ctx, result)</b></dt> 
<dd>Arranges to have the MTA return a specific result code in response to the message represented by <i>ctx.</i> The value of <i>result</i> must be one of <i>SMFIS_TEMPFAIL</i> (temporary failure/rejection), <i>SMFIS_ACCEPT</i> (accept without further processing), <i>SMFIS_DISCARD</i> (accept but discard the message) and <i>SMFIS_REJECT</i> (permanent failure/rejection). Returns 1 on success or the Lua constant &quot;nil&quot; on failure. Note that returning any of these codes indicates a final message disposition; the MTA will be told immediately to take the specified action, and no further filter processing will occur.</dd> 
<dt><b>odkim.sign(ctx[, keyname[, signer[, signlen]]])</b></dt> 
<dd>Requests that the filter sign the message represented by <i>ctx</i> using the specified <i>keyname.</i> The key name will be translated into an actual domain, selector and private key via a query to the KeyTable (see the <i>opendkim.conf(5)</i> page for details). The <i>keyname</i> may be omitted if the KeyTable is not defined, meaning the single signing domain, selector and key should be used to sign. Returns 1 on success and 0 on failure. If a <i>signer</i> is specified, the string there will be included in the generated signature's &quot;i=&quot; tag. If a <i>signlen</i> is specified, the signature will cover that many bytes of the message body. The order of these last two parameters is interchangeable.</dd> 
<dt><b>odkim.signfor(ctx, address[, multi])</b></dt> 
<dd>Applies whatever signatures would be applied by default if the candidate message had the specified <i>address</i> in the message's From: field. The <i>multi</i> parameter, if &quot;true&quot; (default is &quot;false&quot;), allows the application of multiple signatures. Returns the number of signatures applied, which may be zero.</dd> 
<dt><b>odkim.spam(ctx)</b></dt> 
<dd>Tags the message as spam, for use in developing reputation about domains that signed the message. Returns nothing. (Experimental feature not enabled for this installation.)</dd> 
<dt><b>odkim.use_ltag(ctx)</b></dt> 
<dd>Requests that all signatures added to the message represented by <i>ctx</i> include &quot;l=&quot; (body length) tags. Always returns the Lua constant &quot;nil&quot;.</dd> 
<dt><b>odkim.verify(ctx)</b></dt> 
<dd>Requests that the message represented by <i>ctx</i> be subjected to DKIM signature verification. Returns the Lua constant &quot;nil&quot; on success, or an error string on failure.</dd> 
<dt><b>odkim.xtag(ctx, tag, value)</b></dt> 
<dd>Requests that all signatures added to the message represented by <i>ctx</i> include the named extension <i>tag</i> and <i>value.</i> Returns the number of signatures successfully modified, or -1 on error. An error can occur if the named tag is one already explicitly supported by the DKIM library, or if there is a syntax error in the tag or value.</dd>
</dl> <h2>SCREEN SCRIPT FUNCTIONS</h2>
<p>The screen script has the following functions available to it, whose descriptions can be found above: <b>odkim.db_check,</b> <b>odkim.db_close,</b> <b>odkim.db_open,</b> <b>odkim.export,</b> <b>odkim.get_dbhandle,</b> <b>odkim.get_envfrom,</b> <b>odkim.get_fromdomain,</b> <b>odkim.get_header,</b> <b>odkim.get_mtasymbol,</b> <b>odkim.get_rcpt,</b> <b>odkim.get_rcptarray,</b> <b>odkim.internal_ip,</b> <b>odkim.log,</b> <b>odkim.rcpt_count,</b> and <b>odkim.spam.</b></p>
<p>The following additional functions are provided for this script:</p>
<dl> 
<dt><b>odkim.get_sigarray(ctx)</b></dt> 
<dd>Returns the complete set of signature handles found in the message represented by <i>ctx,</i> as a Lua array, or the Lua constant &quot;nil&quot; in case of an error.</dd> 
<dt><b>odkim.get_sigcount(ctx)</b></dt> 
<dd>Returns the number of signatures found in the message represented by <i>ctx,</i> or the Lua constant &quot;nil&quot; in case of an error.</dd> 
<dt><b>odkim.get_sighandle(ctx, n)</b></dt> 
<dd>Returns a handle representing an internal copy of the <i>nth</i> signature found on the message represented by <i>ctx.</i> <i>n</i> must be a number greater than or equal to zero (representing the first signature) and less than the number of signatures on the message, which can be determined using <b>odkim.get_sigcount</b> above. The requested handle is returned on success, or the Lua constant &quot;nil&quot; is returned on failure.</dd> 
<dt><b>odkim.parse_field(string)</b></dt> 
<dd>Parses the contents of a header field, provided as <i>string,</i> into user and domain parts, discarding whitespace and comment components. Returns two strings, the user part and the domain part, or the Lua constant &quot;nil&quot; in case of a parsing error.</dd> 
<dt><b>odkim.sig_getdomain(sig)</b></dt> 
<dd>Returns the name of the domain in the signature handle specified by <i>sig,</i> previously returned by a call to <b>odkim.get_sighandle().</b> This is taken from the signature's &quot;d=&quot; tag.</dd> 
<dt><b>odkim.sig_getidentity(sig)</b></dt> 
<dd>Returns the identity of the agent adding the signature handle specified by <i>sig,</i> previously returned by a call to <b>odkim.get_sighandle().</b> This is taken from the signature's &quot;i=&quot; tag. This may be a default value and not one that was explicitly part of the signature. If the identity could not be determined, the Lua constant &quot;nil&quot; is returned.</dd> 
<dt><b>odkim.sig_ignore(sig)</b></dt> 
<dd>Instructs the verification code to ignore completely the signature specified by <i>sig,</i> previously returned by a call to <b>odkim.get_sighandle().</b> Any pending verification of the message will act as if that signature was not present on the message. Always returns the Lua constant &quot;nil&quot;.</dd>
</dl> <h2>STATISTICS SCRIPT FUNCTIONS</h2>
<p>The statistics script has the following functions available to it, whose descriptions can be found above: <b>odkim.export,</b> <b>odkim.get_envfrom,</b> <b>odkim.get_header,</b> <b>odkim.get_mtasymbol,</b> <b>odkim.get_rcpt,</b> <b>odkim.get_rcptarray,</b> <b>odkim.get_sigarray,</b> <b>odkim.get_sigcount,</b> <b>odkim.get_sighandle,</b> <b>odkim.internal_ip,</b> <b>odkim.log,</b> <b>odkim.parse_field,</b> <b>odkim.rcpt_count,</b> <b>odkim.sig_getdomain,</b> <b>odkim.sig_getidentity,</b> and <b>odkim.spam.</b></p>
<p>The following functions are also available, defined in the next section: <b>odkim.rbl_check,</b> <b>odkim.rcpt_count,</b> <b>odkim.sig_bhresult,</b> <b>odkim.sig_bodylength,</b> <b>odkim.sig_canonlength,</b> and <b>odkim.sig_result.</b></p>
<p>The following additional function is provided for this script:</p>
<dl> 
<dt><b>odkim.stats(ctx, name, value)</b></dt> 
<dd>Records the additional statistic called <i>name</i> with its associated <i>value</i> for the message represented by <i>ctx.</i></dd>
</dl> <h2>FINAL SCRIPT FUNCTIONS</h2>
<p>The final script has the following functions available to it, whose descriptions can be found above: <b>odkim.get_clienthost,</b> <b>odkim.get_clientip,</b> <b>odkim.get_envfrom,</b> <b>odkim.get_fromdomain,</b> <b>odkim.get_header,</b> <b>odkim.get_mtasymbol,</b> <b>odkim.get_rcpt,</b> <b>odkim.get_rcptarray,</b> <b>odkim.get_sigarray,</b> <b>odkim.get_sigcount,</b> <b>odkim.get_sighandle,</b> <b>odkim.internal_ip,</b> <b>odkim.log,</b> <b>odkim.parse_field,</b> <b>odkim.rcpt_count,</b> <b>odkim.set_result,</b> <b>odkim.sig_getdomain,</b> <b>odkim.sig_getidentity,</b> <b>odkim.spam,</b> and <b>odkim.xtags.</b></p>
<p>The following additional functions are provided for this script:</p>
<dl> 
<dt><b>odkim.add_header(ctx, name, value)</b></dt> 
<dd>Adds a new header field called <i>name</i> with the specified <i>value</i> to the message represented by <i>ctx.</i> Returns 1 on success, or the Lua constant &quot;nil&quot; on failure.</dd> 
<dt><b>odkim.add_rcpt(ctx, addr)</b></dt> 
<dd>Adds <i>addr</i> as an envelope recipient to the message represented by <i>ctx.</i> Returns 1 on success, or the Lua constant &quot;nil&quot; on failure.</dd> 
<dt><b>odkim.del_header(ctx, name, n)</b></dt> 
<dd>Deletes the <i>nth</i> instance (starting from 0) of the header field called <i>name</i> from the message represented by <i>ctx.</i> Returns 1 on success, or the Lua constant &quot;nil&quot; on failure.</dd> 
<dt><b>odkim.del_rcpt(ctx, addr)</b></dt> 
<dd>Deletes <i>addr</i> from the list of envelope recipients on the message represented by <i>ctx,</i> and adds a new X-Original-Recipient: header field containing the deleted address. Returns 1 on success, or the Lua constant &quot;nil&quot; on failure.</dd> 
<dt><b>odkim.quarantine(ctx, reason)</b></dt> 
<dd>Asks the MTA to quarantine the message represented by <i>ctx</i> using <i>reason</i> as a text string indicating the reason for the request. Returns 1 on success or the Lua constant &quot;nil&quot; on failure.</dd> 
<dt><b>odkim.rbl_check(ctx, query, qroot[, timeout])</b></dt> 
<dd>Makes an RBL query. The root of the RBL is assumed to be at <i>qroot</i> and the subject of the query is <i>query,</i> so the query performed will be <i>query.qroot .</i> The context handle <i>ctx</i> must also be provided as it contains a handle to the established DNS service. The optional <i>timeout</i> parameter is the timeout to use, in seconds. Returns &quot;nil&quot; on error, no values if the requested record was not present in the RBL, or the four octets of the RBL entry if it was. The octets are returned in big-endian order. (Note: Feature is experimental.)</dd> 
<dt><b>odkim.set_reply(ctx, rcode, xcode, message)</b></dt> 
<dd>Instructs the MTA to return the specified SMTP reply to the client sending the message represented by <i>ctx.</i> <i>rcode</i> must be a three-digit SMTP reply code starting with 4 or 5 (for temporary or permanent failures, respectively); <i>xcode</i> must be the empty string or a valid extended reply code (see RFC2034) matching <i>rcode;</i> and <i>message</i> must be the text portion of the SMTP reply to be sent. Returns 1 on success or the Lua constant &quot;nil&quot; on failure.</dd> 
<dt><b>odkim.sig_bhresult(sig)</b></dt> 
<dd>Returns the result code corresponding to the body hash evaluation of the signature handled specified by <i>sig,</i> previously returned by a call to <b>odkim.get_sighandle().</b> Valid values are the DKIM_SIGBH_* constants defined in the <b>libopendkim</b> header file <i>dkim.h.</i></dd> 
<dt><b>odkim.sig_bodylength(sig)</b></dt> 
<dd>Returns the total length of the message signed by <i>sig,</i> previously returned by a call to <b>odkim.get_sighandle(),</b> or the Lua constant &quot;nil&quot; if this value could not be determined.</dd> 
<dt><b>odkim.sig_canonlength(sig)</b></dt> 
<dd>Returns the canonicalized length of the message signed by <i>sig,</i> previously returned by a call to <b>odkim.get_sighandle(),</b> or the Lua constant &quot;nil&quot; if this value could not be determined. Note that this may be less than the value returned by <b>odkim.get_bodylength()</b> if the signature only covered part of the message.</dd> 
<dt><b>odkim.sig_result(sig)</b></dt> 
<dd>Returns the result code corresponding to the signature handled specified by <i>sig,</i> previously returned by a call to <b>odkim.get_sighandle().</b> Valid values are the constants with DKIM_SIGERROR_ prefixes as defined in the <b>libopendkim</b> header file <i>dkim.h.</i></dd>
</dl> <h2>VERSION</h2>
<p>This man page covers version 2.11.0 of <i>OpenDKIM.</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2015, The Trusted Domain Project. All rights reserved.</p> <h2>SEE ALSO</h2>
<p><i>opendkim(8),</i> <i>opendkim.conf(5)</i></p>
<p>Lua -- http://www.lua.org</p>
