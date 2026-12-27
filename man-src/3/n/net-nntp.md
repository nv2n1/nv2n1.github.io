---
title: "Net::NNTP(3)"
name: "net-nntp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-nntp/"
description: "Net::NNTP – NNTP Client class"
---

<p>Net::NNTP – NNTP Client class</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::NNTP;
    $nntp = Net::NNTP-&gt;new("some.host.name");
    $nntp-&gt;quit;
    # start with SSL, e.g. nntps
    $nntp = Net::NNTP-&gt;new("some.host.name", SSL =&gt; 1);
    # start with plain and upgrade to SSL
    $nntp = Net::NNTP-&gt;new("some.host.name");
    $nntp-&gt;starttls;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::NNTP&quot; is a class implementing a simple NNTP client in Perl as described in RFC977 and RFC4642. With IO::Socket::SSL installed it also provides support for implicit and explicit TLS encryption, i.e. NNTPS or NNTP+STARTTLS.</p>
<p>The Net::NNTP class is a subclass of Net::Cmd and (depending on avaibility) of IO::Socket::IP, IO::Socket::INET6 or IO::Socket::INET.</p> <h3>Class Methods</h3>
<dl> 
<dt>&quot;new([$host][, %options])&quot;</dt> 
<dd>This is the constructor for a new Net::NNTP object. $host is the name of the remote host to which a NNTP connection is required. If not given then it may be passed as the &quot;Host&quot; option described below. If no host is passed then two environment variables are checked, first &quot;NNTPSERVER&quot; then &quot;NEWSHOST&quot;, then &quot;Net::Config&quot; is checked, and if a host is not found then &quot;news&quot; is used. <p>%options are passed in a hash like fashion, using key and value pairs. Possible options are:</p> <p><b>Host</b> - NNTP host to connect to. It may be a single scalar, as defined for the &quot;PeerAddr&quot; option in IO::Socket::INET, or a reference to an array with hosts to try in turn. The &quot;host&quot; method will return the value which was used to connect to the host.</p> <p><b>Port</b> - port to connect to. Default - 119 for plain NNTP and 563 for immediate SSL (nntps).</p> <p><b>SSL</b> - If the connection should be done from start with SSL, contrary to later upgrade with &quot;starttls&quot;. You can use SSL arguments as documented in IO::Socket::SSL, but it will usually use the right arguments already.</p> <p><b>Timeout</b> - Maximum time, in seconds, to wait for a response from the NNTP server, a value of zero will cause all IO operations to block. (default: 120)</p> <p><b>Debug</b> - Enable the printing of debugging information to STDERR</p> <p><b>Reader</b> - If the remote server is INN then initially the connection will be to innd, by default &quot;Net::NNTP&quot; will issue a &quot;MODE READER&quot; command so that the remote server becomes nnrpd. If the &quot;Reader&quot; option is given with a value of zero, then this command will not be sent and the connection will be left talking to innd.</p> <p><b>LocalAddr</b> and <b>LocalPort</b> - These parameters are passed directly to IO::Socket to allow binding the socket to a specific local address and port.</p> <p><b>Domain</b> - This parameter is passed directly to IO::Socket and makes it possible to enforce IPv4 connections even if IO::Socket::IP is used as super class. Alternatively <b>Family</b> can be used.</p> </dd>
</dl> <h3>Object Methods</h3>
<p>Unless otherwise stated all methods return either a <i>true</i> or <i>false</i> value, with <i>true</i> meaning that the operation was a success. When a method states that it returns a value, failure will be returned as <i>undef</i> or an empty list.</p>
<p>&quot;Net::NNTP&quot; inherits from &quot;Net::Cmd&quot; so methods defined in &quot;Net::Cmd&quot; may be used to send commands to the remote NNTP server in addition to the methods documented here.</p>
<dl> 
<dt>host()</dt> 
<dd>Returns the value used by the constructor, and passed to IO::Socket::INET, to connect to the host.</dd> 
<dt>starttls()</dt> 
<dd>Upgrade existing plain connection to SSL. Any arguments necessary for SSL must be given in &quot;new&quot; already.</dd> 
<dt>&quot;article([{$msgid|$msgnum}[, $fh]])&quot;</dt> 
<dd>Retrieve the header, a blank line, then the body (text) of the specified article. <p>If $fh is specified then it is expected to be a valid filehandle and the result will be printed to it, on success a true value will be returned. If $fh is not specified then the return value, on success, will be a reference to an array containing the article requested, each entry in the array will contain one line of the article.</p> <p>If no arguments are passed then the current article in the currently selected newsgroup is fetched.</p> <p>$msgnum is a numeric id of an article in the current newsgroup, and will change the current article pointer. $msgid is the message id of an article as shown in that article's header. It is anticipated that the client will obtain the $msgid from a list provided by the &quot;newnews&quot; command, from references contained within another article, or from the message-id provided in the response to some other commands.</p> <p>If there is an error then &quot;undef&quot; will be returned.</p> </dd> 
<dt>&quot;body([{$msgid|$msgnum}[, [$fh]])&quot;</dt> 
<dd>Like &quot;article&quot; but only fetches the body of the article.</dd> 
<dt>&quot;head([{$msgid|$msgnum}[, [$fh]])&quot;</dt> 
<dd>Like &quot;article&quot; but only fetches the headers for the article.</dd> 
<dt>articlefh([{$msgid|$msgnum}])</dt> 
 
<dt>bodyfh([{$msgid|$msgnum}])</dt> 
 
<dt>headfh([{$msgid|$msgnum}])</dt> 
<dd>These are similar to <b>article()</b>, <b>body()</b> and <b>head()</b>, but rather than returning the requested data directly, they return a tied filehandle from which to read the article.</dd> 
<dt>nntpstat([{$msgid|$msgnum}])</dt> 
<dd>The &quot;nntpstat&quot; command is similar to the &quot;article&quot; command except that no text is returned. When selecting by message number within a group, the &quot;nntpstat&quot; command serves to set the &quot;current article pointer&quot; without sending text. <p>Using the &quot;nntpstat&quot; command to select by message-id is valid but of questionable value, since a selection by message-id does <b>not</b> alter the &quot;current article pointer&quot;.</p> <p>Returns the message-id of the &quot;current article&quot;.</p> </dd> 
<dt>group([$group])</dt> 
<dd>Set and/or get the current group. If $group is not given then information is returned on the current group. <p>In a scalar context it returns the group name.</p> <p>In an array context the return value is a list containing, the number of articles in the group, the number of the first article, the number of the last article and the group name.</p> </dd> 
<dt>help()</dt> 
<dd>Request help text (a short summary of commands that are understood by this implementation) from the server. Returns the text or undef upon failure.</dd> 
<dt>&quot;ihave($msgid[, $message])&quot;</dt> 
<dd>The &quot;ihave&quot; command informs the server that the client has an article whose id is $msgid. If the server desires a copy of that article and $message has been given then it will be sent. <p>Returns <i>true</i> if the server desires the article and $message was successfully sent, if specified.</p> <p>If $message is not specified then the message must be sent using the &quot;datasend&quot; and &quot;dataend&quot; methods from Net::Cmd</p> <p>$message can be either an array of lines or a reference to an array and must be encoded by the caller to octets of whatever encoding is required, e.g. by using the Encode module's encode() function.</p> </dd> 
<dt>last()</dt> 
<dd>Set the &quot;current article pointer&quot; to the previous article in the current newsgroup. <p>Returns the message-id of the article.</p> </dd> 
<dt>date()</dt> 
<dd>Returns the date on the remote server. This date will be in a UNIX time format (seconds since 1970)</dd> 
<dt>postok()</dt> 
<dd>&quot;postok&quot; will return <i>true</i> if the servers initial response indicated that it will allow posting.</dd> 
<dt>&quot;authinfo($user, $pass)&quot;</dt> 
<dd>Authenticates to the server (using the original AUTHINFO USER / AUTHINFO PASS form, defined in RFC2980) using the supplied username and password. Please note that the password is sent in clear text to the server. This command should not be used with valuable passwords unless the connection to the server is somehow protected.</dd> 
<dt>&quot;authinfo_simple($user, $pass)&quot;</dt> 
<dd>Authenticates to the server (using the proposed NNTP V2 AUTHINFO SIMPLE form, defined and deprecated in RFC2980) using the supplied username and password. As with &quot;authinfo&quot; the password is sent in clear text.</dd> 
<dt>list()</dt> 
<dd>Obtain information about all the active newsgroups. The results is a reference to a hash where the key is a group name and each value is a reference to an array. The elements in this array are:- the last article number in the group, the first article number in the group and any information flags about the group.</dd> 
<dt>&quot;newgroups($since[, $distributions])&quot;</dt> 
<dd>$since is a time value and $distributions is either a distribution pattern or a reference to a list of distribution patterns. The result is the same as &quot;list&quot;, but the groups return will be limited to those created after $since and, if specified, in one of the distribution areas in $distributions.</dd> 
<dt>&quot;newnews($since[, $groups[, $distributions]])&quot;</dt> 
<dd>$since is a time value. $groups is either a group pattern or a reference to a list of group patterns. $distributions is either a distribution pattern or a reference to a list of distribution patterns. <p>Returns a reference to a list which contains the message-ids of all news posted after $since, that are in a groups which matched $groups and a distribution which matches $distributions.</p> </dd> 
<dt>next()</dt> 
<dd>Set the &quot;current article pointer&quot; to the next article in the current newsgroup. <p>Returns the message-id of the article.</p> </dd> 
<dt>post([$message])</dt> 
<dd>Post a new article to the news server. If $message is specified and posting is allowed then the message will be sent. <p>If $message is not specified then the message must be sent using the &quot;datasend&quot; and &quot;dataend&quot; methods from Net::Cmd</p> <p>$message can be either an array of lines or a reference to an array and must be encoded by the caller to octets of whatever encoding is required, e.g. by using the Encode module's encode() function.</p> <p>The message, either sent via &quot;datasend&quot; or as the $message parameter, must be in the format as described by RFC822 and must contain From:, Newsgroups: and Subject: headers.</p> </dd> 
<dt>postfh()</dt> 
<dd>Post a new article to the news server using a tied filehandle. If posting is allowed, this method will return a tied filehandle that you can <b>print()</b> the contents of the article to be posted. You must explicitly <b>close()</b> the filehandle when you are finished posting the article, and the return value from the <b>close()</b> call will indicate whether the message was successfully posted.</dd> 
<dt>slave()</dt> 
<dd>Tell the remote server that I am not a user client, but probably another news server.</dd> 
<dt>quit()</dt> 
<dd>Quit the remote server and close the socket connection.</dd> 
<dt>can_inet6()</dt> 
<dd>Returns whether we can use IPv6.</dd> 
<dt>can_ssl()</dt> 
<dd>Returns whether we can use SSL.</dd>
</dl> <h3>Extension Methods</h3>
<p>These methods use commands that are not part of the RFC977 documentation. Some servers may not support all of them.</p>
<dl> 
<dt>newsgroups([$pattern])</dt> 
<dd>Returns a reference to a hash where the keys are all the group names which match $pattern, or all of the groups if no pattern is specified, and each value contains the description text for the group.</dd> 
<dt>distributions()</dt> 
<dd>Returns a reference to a hash where the keys are all the possible distribution names and the values are the distribution descriptions.</dd> 
<dt>distribution_patterns()</dt> 
<dd>Returns a reference to an array where each element, itself an array reference, consists of the three fields of a line of the distrib.pats list maintained by some NNTP servers, namely: a weight, a wildmat and a value which the client may use to construct a Distribution header.</dd> 
<dt>subscriptions()</dt> 
<dd>Returns a reference to a list which contains a list of groups which are recommended for a new user to subscribe to.</dd> 
<dt>overview_fmt()</dt> 
<dd>Returns a reference to an array which contain the names of the fields returned by &quot;xover&quot;.</dd> 
<dt>active_times()</dt> 
<dd>Returns a reference to a hash where the keys are the group names and each value is a reference to an array containing the time the groups was created and an identifier, possibly an Email address, of the creator.</dd> 
<dt>active([$pattern])</dt> 
<dd>Similar to &quot;list&quot; but only active groups that match the pattern are returned. $pattern can be a group pattern.</dd> 
<dt>xgtitle($pattern)</dt> 
<dd>Returns a reference to a hash where the keys are all the group names which match $pattern and each value is the description text for the group.</dd> 
<dt>&quot;xhdr($header, $message_spec)&quot;</dt> 
<dd>Obtain the header field $header for all the messages specified. <p>The return value will be a reference to a hash where the keys are the message numbers and each value contains the text of the requested header for that message.</p> </dd> 
<dt>xover($message_spec)</dt> 
<dd>The return value will be a reference to a hash where the keys are the message numbers and each value contains a reference to an array which contains the overview fields for that message. <p>The names of the fields can be obtained by calling &quot;overview_fmt&quot;.</p> </dd> 
<dt>xpath($message_id)</dt> 
<dd>Returns the path name to the file on the server which contains the specified message.</dd> 
<dt>&quot;xpat($header, $pattern, $message_spec)&quot;</dt> 
<dd>The result is the same as &quot;xhdr&quot; except the is will be restricted to headers where the text of the header matches $pattern</dd> 
<dt>xrover($message_spec)</dt> 
<dd>The XROVER command returns reference information for the article(s) specified. <p>Returns a reference to a HASH where the keys are the message numbers and the values are the References: lines from the articles</p> </dd> 
<dt>listgroup([$group])</dt> 
<dd>Returns a reference to a list of all the active messages in $group, or the current group if $group is not specified.</dd> 
<dt>reader()</dt> 
<dd>Tell the server that you are a reader and not another server. <p>This is required by some servers. For example if you are connecting to an INN server and you have transfer permission your connection will be connected to the transfer daemon, not the NNTP daemon. Issuing this command will cause the transfer daemon to hand over control to the NNTP daemon.</p> <p>Some servers do not understand this command, but issuing it and ignoring the response is harmless.</p> </dd>
</dl> <h3>Unsupported</h3>
<p>The following NNTP command are unsupported by the package, and there are no plans to do so.</p>

<pre>    AUTHINFO GENERIC
    XTHREAD
    XSEARCH
    XINDEX
</pre> <h3>Definitions</h3>
<dl> 
<dt>$message_spec</dt> 
<dd>$message_spec is either a single message-id, a single message number, or a reference to a list of two message numbers. <p>If $message_spec is a reference to a list of two message numbers and the second number in a range is less than or equal to the first then the range represents all messages in the group after the first message number.</p> <p><b>NOTE</b> For compatibility reasons only with earlier versions of Net::NNTP a message spec can be passed as a list of two numbers, this is deprecated and a reference to the list should now be passed</p> </dd> 
<dt>$pattern</dt> 
<dd>The &quot;NNTP&quot; protocol uses the &quot;WILDMAT&quot; format for patterns. The WILDMAT format was first developed by Rich Salz based on the format used in the UNIX &quot;find&quot; command to articulate file names. It was developed to provide a uniform mechanism for matching patterns in the same manner that the UNIX shell matches filenames. <p>Patterns are implicitly anchored at the beginning and end of each string when testing for a match.</p> <p>There are five pattern matching operations other than a strict one-to-one match between the pattern and the source to be checked for a match.</p> <p>The first is an asterisk &quot;*&quot; to match any sequence of zero or more characters.</p> <p>The second is a question mark &quot;?&quot; to match any single character. The third specifies a specific set of characters.</p> <p>The set is specified as a list of characters, or as a range of characters where the beginning and end of the range are separated by a minus (or dash) character, or as any combination of lists and ranges. The dash can also be included in the set as a character it if is the beginning or end of the set. This set is enclosed in square brackets. The close square bracket &quot;]&quot; may be used in a set if it is the first character in the set.</p> <p>The fourth operation is the same as the logical not of the third operation and is specified the same way as the third with the addition of a caret character &quot;^&quot; at the beginning of the test string just inside the open square bracket.</p> <p>The final operation uses the backslash character to invalidate the special meaning of an open square bracket &quot;[&quot;, the asterisk, backslash or the question mark. Two backslashes in sequence will result in the evaluation of the backslash as a character with no special meaning.</p> </dd>
</dl> <dl> 
<dt>Examples</dt> 
 
<dt>&quot;[^]-]&quot;</dt> 
<dd>matches any single character other than a close square bracket or a minus sign/dash.</dd> 
<dt>*bdc</dt> 
<dd>matches any string that ends with the string &quot;bdc&quot; including the string &quot;bdc&quot; (without quotes).</dd> 
<dt>&quot;[0-9a-zA-Z]&quot;</dt> 
<dd>matches any single printable alphanumeric ASCII character.</dd> 
<dt>&quot;a??d&quot;</dt> 
<dd>matches any four character string which begins with a and ends with d.</dd>
</dl>  <h2>EXPORTS</h2>
<p><i>None</i>.</p> <h2>KNOWN BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=libnet&gt;.</p> <h2>SEE ALSO</h2>
<p>Net::Cmd, IO::Socket::SSL.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-1997 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2013-2016, 2020 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
