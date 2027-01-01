---
title: "imap4(3)"
name: "imap4"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imap4/"
description: "imap4 – imap client-side tcl implementation of imap protocol"
---

<p>imap4 – imap client-side tcl implementation of imap protocol</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require imap4 ?0.5.5?</p><p>::imap4::open hostname ?port?</p><p>::imap4::starttls chan</p><p>::imap4::login chan user pass</p><p>::imap4::folders chan ?-inline? ?mboxref? ?mboxname?</p><p>::imap4::select chan ?mailbox?</p><p>::imap4::examine chan ?mailbox?</p><p>::imap4::fetch chan range ?-inline? ?attr ...?</p><p>::imap4::noop chan</p><p>::imap4::check chan</p><p>::imap4::folderinfo chan ?info?</p><p>::imap4::msginfo chan msgid ?info? ?defval?</p><p>::imap4::mboxinfo chan ?info?</p><p>::imap4::isableto chan ?capability?</p><p>::imap4::create chan mailbox</p><p>::imap4::delete chan mailbox</p><p>::imap4::rename chan oldname newname</p><p>::imap4::subscribe chan mailbox</p><p>::imap4::unsubscribe chan mailbox</p><p>::imap4::search chan expr ?...?</p><p>::imap4::close chan</p><p>::imap4::cleanup chan</p><p>::imap4::debugmode chan ?errormsg?</p><p>::imap4::store chan range data flaglist</p><p>::imap4::expunge chan</p><p>::imap4::copy chan msgid mailbox</p><p>::imap4::logout chan</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>imap4</b> library package provides the client side of the <i>Internet Message Access Protocol</i> (IMAP) using standard sockets or secure connection via TLS/SSL. The package is fully implemented in Tcl.</p>
<p>This document describes the procedures and explains their usage.</p> <h2>PROCEDURES</h2>
<p>This package defines the following public procedures:</p>
<dl> 
<dt><b>::imap4::open</b> <i>hostname</i> ?<i>port</i>?</dt> 
<dd> <p>Open a new IMAP connection and initalize the handler, the imap communication channel (handler) is returned.</p> <p><i>hostname</i> - mail server</p> <p><i>port</i> - connection port, defaults to 143</p> <p>The namespace variable <b>::imap4::use_ssl</b> can be used to establish to a secure connection via TSL/SSL if set to true. In this case default connection port defaults to 993.</p> <p><i>Note:</i> For connecting via SSL the Tcl module <i>tls</i> must be already loaded otherwise an error is raised.</p> </dd>
</dl> <pre>    package require tls              ; # must be loaded for TLS/SSL
    set ::imap4::use_ssl 1           ; # request a secure connection
    set chan [::imap4::open $server] ; # default port is now 993</pre> <dl> 
<dt><b>::imap4::starttls</b> <i>chan</i></dt> 
<dd>Use this when tasked with connecting to an unsecure port which must be changed to a secure port prior to user login. This feature is known as <i>STARTTLS</i>.</dd> 
<dt><b>::imap4::login</b> <i>chan</i> <i>user</i> <i>pass</i></dt> 
<dd> <p>Login using the IMAP LOGIN command, 0 is returned on successful login.</p> <p><i>chan</i> - imap channel</p> <p><i>user</i> - username</p> <p><i>pass</i> - password</p> </dd> 
<dt><b>::imap4::folders</b> <i>chan</i> ?<i>-inline</i>? ?<i>mboxref</i>? ?<i>mboxname</i>?</dt> 
<dd> <p>Get list of matching folders, 0 is returned on success.</p> <p>Wildcards '*' as '%' are allowed for <i>mboxref</i> and <i>mboxname</i>, command <b>::imap4::folderinfo</b> can be used to retrieve folder information.</p> <p><i>chan</i> - imap channel</p> <p><i>mboxref</i> - mailbox reference, defaults to &quot;&quot;</p> <p><i>mboxname</i> - mailbox name, defaults to &quot;*&quot;</p> <p>If <b>-inline</b> is specified a compact folderlist is returned instead of the result code. All flags are converted to lowercase and leading special characters are removed.</p> </dd>
</dl> <pre>{{Arc08 noselect} {Arc08/Private {noinferiors unmarked}} {INBOX noinferiors}}</pre> <dl> 
<dt><b>::imap4::select</b> <i>chan</i> ?<i>mailbox</i>?</dt> 
<dd> <p>Select a mailbox, 0 is returned on success.</p> <p><i>chan</i> - imap channel</p> <p><i>mailbox</i> - Path of the mailbox, defaults to <i>INBOX</i></p> <p>Prior to examine/select an open mailbox must be closed - see: <b>::imap4::close</b>.</p> </dd> 
<dt><b>::imap4::examine</b> <i>chan</i> ?<i>mailbox</i>?</dt> 
<dd> <p>&quot;Examines&quot; a mailbox, read-only equivalent of <b>::imap4::select</b>.</p> <p><i>chan</i> - imap channel</p> <p><i>mailbox</i> - mailbox name or path to mailbox, defaults to <i>INBOX</i></p> <p>Prior to examine/select an open mailbox must be closed - see: <b>::imap4::close</b>.</p> </dd> 
<dt><b>::imap4::fetch</b> <i>chan</i> <i>range</i> ?<i>-inline</i>? ?<i>attr ...</i>?</dt> 
<dd> <p>Fetch attributes from messages.</p> <p>The attributes are fetched and stored in the internal state which can be retrieved with command <b>::imap4::msginfo</b>, 0 is returned on success. If <b>-inline</b> is specified, alle records are returned as list in order as defined in the <i>attr</i> argument.</p> <p><i>chan</i> - imap channel</p> <p><i>range</i> - message index in format <i>FROM</i>:<i>TO</i></p> <p><i>attr</i> - imap attributes to fetch</p> <p><i>Note:</i> If <i>FROM</i> is omitted, the 1st message is assumed, if <i>TO</i> is ommitted the last message is assumed. All message index ranges are 1-based.</p> </dd> 
<dt><b>::imap4::noop</b> <i>chan</i></dt> 
<dd>Send NOOP command to server. May get information as untagged data. <p><i>chan</i> - imap channel</p> </dd> 
<dt><b>::imap4::check</b> <i>chan</i></dt> 
<dd>Send CHECK command to server. Flush to disk. <p><i>chan</i> - imap channel</p> </dd> 
<dt><b>::imap4::folderinfo</b> <i>chan</i> ?<i>info</i>?</dt> 
<dd> <p>Get information on the recently selected folderlist. If the <i>info</i> argument is omitted or a null string, the full list of information available for the mailbox is returned.</p> <p>If the required information name is suffixed with a ? character, the command returns true if the information is available, or false if it is not.</p> <p><i>chan</i> - imap channel</p> <p><i>info</i> - folderlist options to retrieve</p> <p>Currently supported options: <i>delim</i> - hierarchy delimiter only, <i>match</i> - ref and mbox search patterns (see <b>::imap4::folders</b>), <i>names</i> - list of folder names only, <i>flags</i> - list of folder names with flags in format <i>{ {name {flags}} ... }</i> (see also compact format in function <b>::imap4::folders</b>).</p> </dd>
</dl> <pre>{{Arc08 {{\NoSelect}}} {Arc08/Private {{\NoInferiors} {\UnMarked}}} {INBOX {\NoInferiors}}}
</pre> <dl> 
<dt><b>::imap4::msginfo</b> <i>chan</i> <i>msgid</i> ?<i>info</i>? ?<i>defval</i>?</dt> 
<dd> <p>Get information (from previously collected using fetch) from a given <i>msgid</i>. If the 'info' argument is omitted or a null string, the list of available information options for the given message is returned.</p> <p>If the required information name is suffixed with a ? character, the command returns true if the information is available, or false if it is not.</p> <p><i>chan</i> - imap channel</p> <p><i>msgid</i> - message number</p> <p><i>info</i> - imap keyword to retrieve</p> <p><i>defval</i> - default value, returned if info is empty</p> <p><i>Note:</i> All message index ranges are 1-based.</p> </dd> 
<dt><b>::imap4::mboxinfo</b> <i>chan</i> ?<i>info</i>?</dt> 
<dd> <p>Get information on the currently selected mailbox. If the <i>info</i> argument is omitted or a null string, the list of available information options for the mailbox is returned.</p> <p>If the required information name is suffixed with a ? character, the command returns true if the information is available, or false if it is not.</p> <p><i>chan</i> - imap channel</p> <p><i>opt</i> - mailbox option to retrieve</p> <p>Currently supported options: <i>EXISTS</i> (noof msgs), <i>RECENT</i> (noof 'recent' flagged msgs), <i>FLAGS</i></p> <p>In conjunction with OK: <i>PERMFLAGS</i>, <i>UIDNEXT</i>, <i>UIDVAL</i>, <i>UNSEEN</i></p> <p>Div. states: <i>CURRENT</i>, <i>FOUND</i>, <i>PERM</i>.</p> </dd>
</dl> <pre>    ::imap4::select $chan INBOX
    puts &quot;[::imap4::mboxinfo $chan exists] mails in INBOX&quot;</pre> <dl> 
<dt><b>::imap4::isableto</b> <i>chan</i> ?<i>capability</i>?</dt> 
<dd> <p>Test for capability. It returns 1 if requested capability is supported, 0 otherwise. If <i>capability</i> is omitted all capability imap codes are retured as list.</p> <p><i>chan</i> - imap channel</p> <p><i>info</i> - imap keyword to retrieve</p> <p><i>Note:</i> Use the capability command to ask the server if not already done by the user.</p> </dd> 
<dt><b>::imap4::create</b> <i>chan</i> <i>mailbox</i></dt> 
<dd> <p>Create a new mailbox.</p> <p><i>chan</i> - imap channel</p> <p><i>mailbox</i> - mailbox name</p> </dd> 
<dt><b>::imap4::delete</b> <i>chan</i> <i>mailbox</i></dt> 
<dd> <p>Delete a new mailbox.</p> <p><i>chan</i> - imap channel</p> <p><i>mailbox</i> - mailbox name</p> </dd> 
<dt><b>::imap4::rename</b> <i>chan</i> <i>oldname</i> <i>newname</i></dt> 
<dd> <p>Rename a new mailbox.</p> <p><i>chan</i> - imap channel</p> <p><i>mailbox</i> - old mailbox name</p> <p><i>mailbox</i> - new mailbox name</p> </dd> 
<dt><b>::imap4::subscribe</b> <i>chan</i> <i>mailbox</i></dt> 
<dd> <p>Subscribe a new mailbox.</p> <p><i>chan</i> - imap channel</p> <p><i>mailbox</i> - mailbox name</p> </dd> 
<dt><b>::imap4::unsubscribe</b> <i>chan</i> <i>mailbox</i></dt> 
<dd> <p>Unsubscribe a new mailbox.</p> <p><i>chan</i> - imap channel</p> <p><i>mailbox</i> - mailbox name</p> </dd> 
<dt><b>::imap4::search</b> <i>chan</i> <i>expr</i> ?<i>...</i>?</dt> 
<dd> <p>Search for mails matching search criterions, 0 is returned on success.</p> <p><i>chan</i> - imap channel</p> <p><i>expr</i> - imap search expression</p> <p><i>Notes:</i> Currently the following search expressions are handled:</p> <p><i>Mail header flags:</i> all mail header entries (ending with a colon &quot;:&quot;), like &quot;From:&quot;, &quot;Bcc:&quot;, ...</p> <p><i>Imap message search flags:</i> ANSWERED, DELETED, DRAFT, FLAGGED, RECENT, SEEN, NEW, OLD, UNANSWERED, UNDELETED, UNDRAFT, UNFLAGGED, UNSEEN, ALL</p> <p><i>Imap header search flags:</i> BODY, CC, FROM, SUBJECT, TEXT, KEYWORD, BCC</p> <p><i>Imap conditional search flags:</i> SMALLER, LARGER, ON, SENTBEFORE, SENTON, SENTSINCE, SINCE, BEFORE (not implemented), UID (not implemented)</p> <p><i>Logical search conditions:</i> OR, NOT</p> </dd>
</dl> <pre>::imap4::search $chan larger 4000 seen
puts &quot;Found messages: [::imap4::mboxinfo $chan found]&quot;
Found messages: 1 3 6 7 8 9 13 14 15 19 20</pre> <dl> 
<dt><b>::imap4::close</b> <i>chan</i></dt> 
<dd> <p>Close the mailbox. Permanently removes \Deleted messages and return to the AUTH state.</p> <p><i>chan</i> - imap channel</p> </dd> 
<dt><b>::imap4::cleanup</b> <i>chan</i></dt> 
<dd> <p>Destroy an IMAP connection and free the used space. Close the mailbox. Permanently removes \Deleted messages and return to the AUTH state.</p> <p><i>chan</i> - imap channel</p> </dd> 
<dt><b>::imap4::debugmode</b> <i>chan</i> ?<i>errormsg</i>?</dt> 
<dd>Switch client into command line debug mode. <p>This is a developers mode only that pass the control to the programmer. Every line entered is sent verbatim to the server (after the addition of the request identifier). The ::imap4::debug variable is automatically set to '1' on enter.</p> <p>It's possible to execute Tcl commands starting the line with a slash.</p> <p><i>chan</i> - imap channel</p> <p><i>errormsg</i> - optional error message to display</p> </dd> 
<dt><b>::imap4::store</b> <i>chan</i> <i>range</i> <i>data</i> <i>flaglist</i></dt> 
<dd> <p>Alters data associated with a message in the selected mailbox.</p> <p><i>chan</i> - imap channel</p> <p><i>range</i> - message index in format <i>FROM</i>:<i>TO</i></p> <p><i>flaglist</i> - Flags the <i>data</i> operates on.</p> <p><i>data</i> - The currently defined <i>data</i> items that can be stored are shown below. <i>Note</i> that all of these data types may also be suffixed with &quot;.SILENT&quot; to suppress the untagged FETCH response.</p> </dd>
</dl> <dl> 
<dt>FLAGS</dt> 
<dd>Replace the flags for the message (other than \Recent) with the <i>flaglist</i>.</dd> 
<dt>+FLAGS</dt> 
<dd>Add the flags in <i>flaglist</i> to the existing flags for the message.</dd> 
<dt>-FLAGS</dt> 
<dd>Remove the flags in <i>flaglist</i> to the existing flags for the message.</dd>
<dd>For example:</dd></dl> <pre>	::imap4::store $chan $start_msgid:$end_msgid +FLAGS &quot;Deleted&quot;
</pre> <dl> 
<dt><b>::imap4::expunge</b> <i>chan</i></dt> 
<dd> <p>Permanently removes all messages that have the \Deleted flag set from the currently selected mailbox, without the need to close the connection.</p> <p><i>chan</i> - imap channel</p> </dd> 
<dt><b>::imap4::copy</b> <i>chan</i> <i>msgid</i> <i>mailbox</i></dt> 
<dd> <p>Copies the specified message (identified by its message number) to the named mailbox, i.e. imap folder.</p> <p><i>chan</i> - imap channel</p> <p><i>msgid</i> - message number</p> <p><i>mailbox</i> - mailbox name</p> </dd> 
<dt><b>::imap4::logout</b> <i>chan</i></dt> 
<dd> <p>Informs the server that the client is done with the connection and closes the network connection. Permanently removes \Deleted messages.</p> <p>A new connection will need to be established to login once more.</p> <p><i>chan</i> - imap channel</p> </dd>
</dl> <h2>EXAMPLES</h2> <pre>    set user myusername
    set pass xtremescrt
    set server imap.test.tld
    set FOLDER INBOX
    # Connect to server
    set imap [::imap4::open $server]
    ::imap4::login $imap $user $pass
    ::imap4::select $imap $FOLDER
    # Output all the information about that mailbox
    foreach info [::imap4::mboxinfo $imap] {
        puts &quot;$info -&gt; [::imap4::mboxinfo $imap $info]&quot;
    }
    # fetch 3 records inline
    set fields {from: to: subject: size}
    foreach rec [::imap4::fetch $imap :3 -inline {*}$fields] {
        puts -nonewline &quot;#[incr idx])&quot;
        for {set j 0} {$j&lt;[llength $fields]} {incr j} {
            puts &quot;\t[lindex $fields $j] [lindex $rec $j]&quot;
        }
    }
    # Show all the information available about the message ID 1
    puts &quot;Available info about message 1: [::imap4::msginfo $imap 1]&quot;
    # Use the capability stuff
    puts &quot;Capabilities: [::imap4::isableto $imap]&quot;
    puts &quot;Is able to imap4rev1? [::imap4::isableto $imap imap4rev1]&quot;
    # Cleanup
    ::imap4::cleanup $imap
</pre> <h2>TLS SECURITY CONSIDERATIONS</h2>
<p>This package uses the <b>TLS</b> package to handle the security for <b>https</b> urls and other socket connections.</p>
<p>Policy decisions like the set of protocols to support and what ciphers to use are not the responsibility of <b>TLS</b>, nor of this package itself however. Such decisions are the responsibility of whichever application is using the package, and are likely influenced by the set of servers the application will talk to as well.</p>
<p>For example, in light of the recent <i>POODLE attack</i> [http://googleonlinesecurity.blogspot.co.uk/2014/10/this-poodle-bites-exploiting-ssl-30.html] discovered by Google many servers will disable support for the SSLv3 protocol. To handle this change the applications using <b>TLS</b> must be patched, and not this package, nor <b>TLS</b> itself. Such a patch may be as simple as generally activating <b>tls1</b> support, as shown in the example below.</p> <pre>    package require tls
    tls::init -tls1 1 ;# forcibly activate support for the TLS1 protocol
    ... your own application code ...
</pre> <h2>REFERENCES</h2>
<p>Mark R. Crispin, &quot;INTERNET MESSAGE ACCESS PROTOCOL - VERSION 4rev1&quot;, RFC 3501, March 2003, <i>http://www.rfc-editor.org/rfc/rfc3501.txt</i></p>
<p>OpenSSL, <i>http://www.openssl.org/</i></p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>imap4</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar. Only a small part of rfc3501 implemented.</p> <h2>SEE ALSO</h2>
<p>ftp, http, imap, mime, pop3, tls</p> <h2>KEYWORDS</h2>
<p>email, imap, internet, mail, net, rfc3501, ssl, tls</p> <h2>CATEGORY</h2>
<p>Networking</p>
