---
title: "Net::xAP(3)"
name: "net-xap"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-xap/"
description: "Net::xAP – A base class for protocols such as IMAP, ACAP, IMSP, and ICAP."
---

<p>Net::xAP – A base class for protocols such as IMAP, ACAP, IMSP, and ICAP.</p> <h2>SYNOPSIS</h2>
<p>"use Net::xAP;"</p><p>WARNING: This code is in alpha release. Expect the interface to change from release to release.</p><h2>DESCRIPTION</h2>
<p>This base class implements the substrate common across the IMAP, ACAP, IMSP, and ICAP protocols. It provides the interface to the network calls and implements a small amount of glue to assist in implementing interfaces to this protocol family.</p> <h2>END-PROGRAMMER METHODS</h2>
<p>The following methods are potentially useful for end-programmers.</p> <h3>last_command_time</h3>
<p>Return what time the most recent command was sent to the server. The return value is a &quot;time&quot; integer.</p> <h3>connection</h3>
<p>Returns the connection object being used by the object.</p> <h2>PROTOCOL-DEVELOPER METHODS</h2>
<p>The following methods are probably only useful to protocol developers.</p> <h3>new $host, $peerport [, %options]</h3>
<p>Create a new instance of Net::xAP, connects to $host, and returns a reference to the object.</p>
<p>The $host parameter is the name of the host to contact. If $host starts with a &quot;/&quot; character, the parameter is assumed to contain the name of a program and the given program is spawned as a child process. This is useful for driving programs that can be operated interactively from the command-line, such as UW-imapd.</p>
<p>The $peerport parameter specifies the TCP port used for the network connection. The parameter should be in the syntax understood by &quot;IO::Socket::INET-&gt;new&quot;. This parameter is ignored if a child process is spawned.</p>
<p>The %options parameter specifies any options to use. The following list enumerates the options, and their default values, currently understood by &quot;Net::xAP&quot;:</p>
<dl> 
<dt>&quot;Synchronous =&gt; 1&quot;</dt> 
<dd>Setting this option causes &quot;Net::xAP&quot; to issue a &quot;response&quot; method immediately after sending the command to the server. Currently, this option should always be left on. Non-synchronous command/response processing has not been tested. <p>One down-side to Synchronous mode is that commands cannot be sent to the server from within a callback. Instead, the results should be saved, and the commands should be sent after the current command has completed.</p> </dd> 
<dt>&quot;NonSyncLits =&gt; 0&quot;</dt> 
<dd>Setting this option causes &quot;Net::xAP&quot; to use non-synchronizing literals. This should only be enabled if the protocol and server this feature.</dd> 
<dt>&quot;Debug =&gt; 0&quot;</dt> 
<dd>Setting this option causes debug output to be written to &quot;stderr&quot;. See the &quot;debug_print&quot; method for a description of the output format.</dd> 
<dt>&quot;InternetDraft =&gt; 0&quot;</dt> 
<dd>Setting this option adds support for various extensions that are still in Internet Draft. This option is only intended to be used by protocol developers. Most bug reports related to this feature will be ignored.</dd>
</dl>
<p>All options are also passed to the internal call to &quot;IO::Socket::INET-&gt;new&quot;, unless a child IMAP process is spawned.</p> <h3>command $callback, $command [, @args]</h3>
<p>The &quot;command&quot; is used to send commands to the server.</p>
<p>The $callback parameter should be a reference to a subroutine. It will be called when a response is received from the server.</p>
<p>@args is a list of $type-$value pairs. The $type indicates what type of data type to use for $value. This is used to control the encoding necessary to pass the command arguments to the server.</p>
<p>The following $types are understood:</p>
<dl> 
<dt>&quot;ATOM&quot;</dt> 
<dd>The data will sent raw to the server.</dd> 
<dt>&quot;ASTRING&quot;</dt> 
<dd>The data will be sent to the server as an atom, a quoted string, or a literal depending on the content of $value.</dd> 
<dt>&quot;PARENS&quot;</dt> 
<dd>The data in $value will be interpreted as an array reference and be sent inside a pair of parentheses.</dd> 
<dt>&quot;STRING&quot;</dt> 
<dd>The data will be sent to the server as either a quoted string or literal depending on the content of $value.</dd> 
<dt>&quot;QSTRING&quot;</dt> 
<dd>The data will be sent to the server as a quoted string.</dd>
</dl>
<p>If the &quot;Synchronous&quot; option is set this method will return a response object, otherwise it will return the sequence number associated with the command just sent to the server.</p> <h3>parse_fields $str</h3>
<p>Splits the specified $str into fields. A list reference is returned contain the individual fields. Parenthetical clauses are represented as nested list references of arbitrary depth. Quoted strings are stripped of their surrounding quotes and escaped &quot;\\&quot; and &quot;\&quot;&quot; characters are unescaped.</p> <h3>response</h3>
<p>Reads response lines from the server until one of the lines is a completion response. For each response, the appropriate callbacks are triggered. This is automatically called if the &quot;Synchronous&quot; option is on.</p> <h3>getline</h3>
<p>Get one 'line' of data from the server, including any literal payloads.</p> <h3>close_connection</h3>
<p>Closes the connection to the server, returning the results of the operation.</p> <h3>sequence</h3>
<p>Returns the sequence number of the last command issued to the server.</p> <h3>next_sequence</h3>
<p>Returns the sequence number that will be assigned to the next command issued.</p> <h3>pending</h3>
<p>Returns a list of sequence numbers for the commands that are still awaiting a complete response from the server.</p>
<p>The list is sorted numerically.</p> <h3>debug [$boolean]</h3>
<p>Returns the value of the debug option for the object.</p>
<p>If $boolean is specified, the debug state is set to the given value.</p> <h3>debug_print $direction, $text</h3>
<p>Prints $text to &quot;STDERR&quot;, preceded by an indication of traffic direction, the object reference, and a timestamp. The parameter $direction is used to indicate the direction of the traffic related to the debug call. Use 0 for data being sent to the server, or 1 for data coming from the server.</p> <h3>debug_text $text</h3>
<p>A stub method intended to be overridden by subclasses. It provides subclasses with the ability to make alterations to $text before being output by &quot;debug_print&quot; method. The base class version does no alteration of $text.</p> <h2>RESPONSE OBJECTS</h2>
<p>A response object is the data type returned by the &quot;response&quot; method. A few convenience routines are provided at the Net::xAP level that are likely to be common across several protocols.</p> <h3>new</h3>
<p>Creates a new response object.</p> <h3>tag</h3>
<p>Returns the tag associated with the response object.</p> <h3>status</h3>
<p>Returns the command status associated with the response object. This will be &quot;OK&quot;, &quot;NO&quot;, or &quot;BAD&quot;.</p> <h3>text</h3>
<p>Returns the human readable text associated with the status of the response object.</p>
<p>This will typically be overridden by a subclass of the &quot;xAP&quot; class to handle things like status codes.</p> <h3>status_code</h3>
<p>Returns a list reference containing the response code portion of the server response.</p> <h2>CAVEATS</h2>
<p>With only a few exceptions, the methods provided in this class are intended for use by developers adding support for additional protocols. Don't muck with this level, unless you know what you're doing.</p> <h2>AUTHOR</h2>
<p>Kevin Johnson &lt;<i>kjj@pobox.com</i>&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-1999 Kevin Johnson &lt;kjj@pobox.com&gt;.</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
