---
title: "Net::Cmd(3)"
name: "net-cmd"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-cmd/"
description: "Net::Cmd – Network Command class (as used by FTP, SMTP etc)"
---

<p>Net::Cmd – Network Command class (as used by FTP, SMTP etc)</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::Cmd;
    @ISA = qw(Net::Cmd);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Net::Cmd&quot; is a collection of methods that can be inherited by a sub-class of &quot;IO::Socket::INET&quot;. These methods implement the functionality required for a command based protocol, for example FTP and SMTP.</p>
<p>If your sub-class does not also derive from &quot;IO::Socket::INET&quot; or similar (e.g. &quot;IO::Socket::IP&quot;, &quot;IO::Socket::INET6&quot; or &quot;IO::Socket::SSL&quot;) then you must provide the following methods by other means yourself: close() and timeout().</p> <h3>Public Methods</h3>
<p>These methods provide a user interface to the &quot;Net::Cmd&quot; object.</p>
<dl> 
<dt>debug($level)</dt> 
<dd>Set the level of debug information for this object. If $level is not given then the current state is returned. Otherwise the state is changed to $level and the previous state returned. <p>Different packages may implement different levels of debug but a non-zero value results in copies of all commands and responses also being sent to STDERR.</p> <p>If $level is &quot;undef&quot; then the debug level will be set to the default debug level for the class.</p> <p>This method can also be called as a <i>static</i> method to set/get the default debug level for a given class.</p> </dd> 
<dt>message()</dt> 
<dd>Returns the text message returned from the last command. In a scalar context it returns a single string, in a list context it will return each line as a separate element. (See &quot;PSEUDO RESPONSES&quot; below.)</dd> 
<dt>code()</dt> 
<dd>Returns the 3-digit code from the last command. If a command is pending then the value 0 is returned. (See &quot;PSEUDO RESPONSES&quot; below.)</dd> 
<dt>ok()</dt> 
<dd>Returns non-zero if the last code value was greater than zero and less than 400. This holds true for most command servers. Servers where this does not hold may override this method.</dd> 
<dt>status()</dt> 
<dd>Returns the most significant digit of the current status code. If a command is pending then &quot;CMD_PENDING&quot; is returned.</dd> 
<dt>datasend($data)</dt> 
<dd>Send data to the remote server, converting LF to CRLF. Any line starting with a '.' will be prefixed with another '.'. $data may be an array or a reference to an array. The $data passed in must be encoded by the caller to octets of whatever encoding is required, e.g. by using the Encode module's encode() function.</dd> 
<dt>dataend()</dt> 
<dd>End the sending of data to the remote server. This is done by ensuring that the data already sent ends with CRLF then sending '.CRLF' to end the transmission. Once this data has been sent &quot;dataend&quot; calls &quot;response&quot; and returns true if &quot;response&quot; returns CMD_OK.</dd>
</dl> <h3>Protected Methods</h3>
<p>These methods are not intended to be called by the user, but used or over-ridden by a sub-class of &quot;Net::Cmd&quot;</p>
<dl> 
<dt>&quot;debug_print($dir, $text)&quot;</dt> 
<dd>Print debugging information. $dir denotes the direction <i>true</i> being data being sent to the server. Calls &quot;debug_text&quot; before printing to STDERR.</dd> 
<dt>&quot;debug_text($dir, $text)&quot;</dt> 
<dd>This method is called to print debugging information. $text is the text being sent. The method should return the text to be printed. <p>This is primarily meant for the use of modules such as FTP where passwords are sent, but we do not want to display them in the debugging information.</p> </dd> 
<dt>&quot;command($cmd[, $args, ... ])&quot;</dt> 
<dd>Send a command to the command server. All arguments are first joined with a space character and CRLF is appended, this string is then sent to the command server. <p>Returns undef upon failure.</p> </dd> 
<dt>unsupported()</dt> 
<dd>Sets the status code to 580 and the response text to 'Unsupported command'. Returns zero.</dd> 
<dt>response()</dt> 
<dd>Obtain a response from the server. Upon success the most significant digit of the status code is returned. Upon failure, timeout etc., <i>CMD_ERROR</i> is returned.</dd> 
<dt>parse_response($text)</dt> 
<dd>This method is called by &quot;response&quot; as a method with one argument. It should return an array of 2 values, the 3-digit status code and a flag which is true when this is part of a multi-line response and this line is not the last.</dd> 
<dt>getline()</dt> 
<dd>Retrieve one line, delimited by CRLF, from the remote server. Returns <i>undef</i> upon failure. <p><b>NOTE</b>: If you do use this method for any reason, please remember to add some &quot;debug_print&quot; calls into your method.</p> </dd> 
<dt>ungetline($text)</dt> 
<dd>Unget a line of text from the server.</dd> 
<dt>rawdatasend($data)</dt> 
<dd>Send data to the remote server without performing any conversions. $data is a scalar. As with datasend(), the $data passed in must be encoded by the caller to octets of whatever encoding is required, e.g. by using the Encode module's encode() function.</dd> 
<dt>read_until_dot()</dt> 
<dd>Read data from the remote server until a line consisting of a single '.'. Any lines starting with '..' will have one of the '.'s removed. <p>Returns a reference to a list containing the lines, or <i>undef</i> upon failure.</p> </dd> 
<dt>tied_fh()</dt> 
<dd>Returns a filehandle tied to the Net::Cmd object. After issuing a command, you may read from this filehandle using <b>read()</b> or &lt;&gt;. The filehandle will return EOF when the final dot is encountered. Similarly, you may write to the filehandle in order to send data to the server after issuing a command that expects data to be written. <p>See the Net::POP3 and Net::SMTP modules for examples of this.</p> </dd>
</dl> <h3>Pseudo Responses</h3>
<p>Normally the values returned by message() and code() are obtained from the remote server, but in a few circumstances, as detailed below, &quot;Net::Cmd&quot; will return values that it sets. You can alter this behavior by overriding <b>DEF_REPLY_CODE()</b> to specify a different default reply code, or overriding one of the specific error handling methods below.</p>
<dl> 
<dt>Initial value</dt> 
<dd>Before any command has executed or if an unexpected error occurs code() will return &quot;421&quot; (temporary connection failure) and message() will return undef.</dd> 
<dt>Connection closed</dt> 
<dd>If the underlying &quot;IO::Handle&quot; is closed, or if there are any read or write failures, the file handle will be forced closed, and code() will return &quot;421&quot; (temporary connection failure) and message() will return &quot;[$pkg] Connection closed&quot; (where $pkg is the name of the class that subclassed &quot;Net::Cmd&quot;). The <b>_set_status_closed()</b> method can be overridden to set a different message (by calling <b>set_status()</b>) or otherwise trap this error.</dd> 
<dt>Timeout</dt> 
<dd>If there is a read or write timeout code() will return &quot;421&quot; (temporary connection failure) and message() will return &quot;[$pkg] Timeout&quot; (where $pkg is the name of the class that subclassed &quot;Net::Cmd&quot;). The <b>_set_status_timeout()</b> method can be overridden to set a different message (by calling <b>set_status()</b>) or otherwise trap this error.</dd>
</dl> <h2>EXPORTS</h2>
<p>The following symbols are, or can be, exported by this module:</p>
<dl> 
<dt>Default Exports</dt> 
<dd>&quot;CMD_INFO&quot;, &quot;CMD_OK&quot;, &quot;CMD_MORE&quot;, &quot;CMD_REJECT&quot;, &quot;CMD_ERROR&quot;, &quot;CMD_PENDING&quot;. <p>(These correspond to possible results of response() and status().)</p> </dd> 
<dt>Optional Exports</dt> 
<dd><i>None</i>.</dd> 
<dt>Export Tags</dt> 
<dd><i>None</i>.</dd>
</dl> <h2>KNOWN BUGS</h2>
<p>See &lt;https://rt.cpan.org/Dist/Display.html?Status=Active&amp;Queue=libnet&gt;.</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com &lt;mailto:gbarr@pobox.com&gt;&gt;.</p>
<p>Steve Hay &lt;shay@cpan.org &lt;mailto:shay@cpan.org&gt;&gt; is now maintaining libnet as of version 1.22_02.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1995-2006 Graham Barr. All rights reserved.</p>
<p>Copyright (C) 2013-2016, 2020, 2022 Steve Hay. All rights reserved.</p> <h2>LICENCE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself, i.e. under the terms of either the GNU General Public License or the Artistic License, as specified in the <i>LICENCE</i> file.</p> <h2>VERSION</h2>
<p>Version 3.15</p> <h2>DATE</h2>
<p>20 March 2023</p> <h2>HISTORY</h2>
<p>See the <i>Changes</i> file.</p>
