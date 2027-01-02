---
title: "Net::Telnet(3)"
name: "net-telnet"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-telnet/"
description: "Net::Telnet – interact with TELNET port or other TCP ports"
---

<p>Net::Telnet – interact with TELNET port or other TCP ports</p> <h2>SYNOPSIS</h2>
<p>"use Net::Telnet ();"</p><p>see METHODS or EXAMPLES sections below</p><h2>DESCRIPTION</h2>
<p>Net::Telnet allows you to make client connections to a TCP port and do network I/O, especially to a port using the TELNET protocol. Simple I/O methods such as print, get, and getline are provided. More sophisticated interactive features are provided because connecting to a TELNET port ultimately means communicating with a program designed for human interaction. These interactive features include the ability to specify a time-out and to wait for patterns to appear in the input stream, such as the prompt from a shell. IPv6 support is available when using perl 5.14 or later, see &quot;family()&quot;.</p>
<p>Other reasons to use this module than strictly with a TELNET port are:</p>
<ul> <li>You're not familiar with sockets and you want a simple way to make client connections to TCP services.</li> <li>You want to be able to specify your own time-out while connecting, reading, or writing.</li> <li>You're communicating with an interactive program at the other end of some socket or pipe and you want to wait for certain patterns to appear.</li>
</ul>
<p>Here's an example that prints who's logged-on to a remote host. In addition to a username and password, you must also know the user's shell prompt, which for this example is &quot;bash$ &quot;</p>

<pre>    use Net::Telnet ();
    $t = new Net::Telnet (Timeout =&gt; 10,
                          Prompt =&gt; '/bash\$ $/');
    $t-&gt;open($host);
    $t-&gt;login($username, $passwd);
    @lines = $t-&gt;cmd(&quot;who&quot;);
    print @lines;
</pre>
<p>See the <b>EXAMPLES</b> section below for more examples.</p>
<p>Usage questions should be directed to the perlmonks.org discussion group. Bugs can be viewed or reported at cpan.org on the Net::Telnet page.</p> <h3>What To Know Before Using</h3>
<ul> <li>All output is flushed while all input is buffered. Each object contains its own input buffer.</li> <li>The output record separator for &quot;print()&quot; and &quot;cmd()&quot; is set to &quot;\n&quot; by default, so that you don't have to append all your commands with a newline. To avoid printing a trailing &quot;\n&quot; use &quot;put()&quot; or set the <i>output_record_separator</i> to &quot;&quot;.</li> <li>The methods &quot;login()&quot; and &quot;cmd()&quot; use the <i>prompt</i> setting in the object to determine when a login or remote command is complete. Those methods will fail with a time-out if you don't set the prompt correctly.</li> <li>Use a combination of &quot;print()&quot; and &quot;waitfor()&quot; as an alternative to &quot;login()&quot; or &quot;cmd()&quot; when they don't do what you want.</li> <li>Errors such as timing-out are handled according to the error mode action. The default action is to print an error message to standard error and have the program die. See the &quot;errmode()&quot; method for more information.</li> <li>When constructing the match operator argument for &quot;prompt()&quot; or &quot;waitfor()&quot;, always use single quotes instead of double quotes to avoid unexpected backslash interpretation (e.g. '/bash\$ $/'). If you're constructing a DOS like file path, you'll need to use four backslashes to represent one (e.g. '/c:\\\\users\\\\bill&gt;$/i'). <p>Of course don't forget about regexp metacharacters like &quot;.&quot;, &quot;[&quot;, or &quot;$&quot;. You'll only need a single backslash to quote them. The anchor metacharacters &quot;^&quot; and &quot;$&quot; refer to positions in the input buffer. To avoid matching characters read that look like a prompt, it's a good idea to end your prompt pattern with the &quot;$&quot; anchor. That way the prompt will only match if it's the last thing read.</p> </li> <li>In the input stream, each sequence of <i>carriage return</i> and <i>line</i> <i>feed</i> (i.e. &quot;\015\012&quot; or CR LF) is converted to &quot;\n&quot;. In the output stream, each occurrence of &quot;\n&quot; is converted to a sequence of CR LF. See &quot;binmode()&quot; to change the behavior. TCP protocols typically use the ASCII sequence, carriage return and line feed to designate a newline.</li> <li>Timing-out while making a connection is disabled for machines that don't support the &quot;alarm()&quot; function. Most notably these include MS-Windows machines.</li> <li>You'll need to be running at least Perl version 5.002 to use this module. This module does not require any libraries that don't already come with a standard Perl distribution. <p>If you have the IO:: libraries installed (they come standard with perl5.004 and later) then IO::Socket::INET is used as a base class, otherwise FileHandle is used.</p> </li>
</ul> <h3>Debugging</h3>
<p>The typical usage bug causes a time-out error because you've made incorrect assumptions about what the remote side actually sends. The easiest way to reconcile what the remote side sends with your expectations is to use &quot;input_log()&quot; or &quot;dump_log()&quot;.</p>
<p>&quot;dump_log()&quot; allows you to see the data being sent from the remote side before any translation is done, while &quot;input_log()&quot; shows you the results after translation. The translation includes converting end of line characters, removing and responding to TELNET protocol commands in the data stream.</p> <h3>Style of Named Parameters</h3>
<p>Two different styles of named parameters are supported. This document only shows the IO:: style:</p>

<pre>    Net::Telnet-&gt;new(Timeout =&gt; 20);
</pre>
<p>however the dash-option style is also allowed:</p>

<pre>    Net::Telnet-&gt;new(-timeout =&gt; 20);
</pre> <h3>Connecting to a Remote MS-Windows Machine</h3>
<p>By default MS-Windows doesn't come with a TELNET server. However third party TELNET servers are available. Unfortunately many of these servers falsely claim to be a TELNET server. This is especially true of the so-called &quot;Microsoft Telnet Server&quot; that comes installed with some newer versions MS-Windows.</p>
<p>When a TELNET server first accepts a connection, it must use the ASCII control characters carriage-return and line-feed to start a new line (see RFC854). A server like the &quot;Microsoft Telnet Server&quot; that doesn't do this, isn't a TELNET server. These servers send ANSI terminal escape sequences to position to a column on a subsequent line and to even position while writing characters that are adjacent to each other. Worse, when sending output these servers resend previously sent command output in a misguided attempt to display an entire terminal screen.</p>
<p>Connecting Net::Telnet to one of these false TELNET servers makes your job of parsing command output very difficult. It's better to replace a false TELNET server with a real TELNET server. The better TELNET servers for MS-Windows allow you to avoid the ANSI escapes by turning off something some of them call <i>console mode</i>.</p> <h2>METHODS</h2>
<p>In the calling sequences below, square brackets <b>[]</b> represent optional parameters.</p>
<dl> 
<dt><b>new</b> - create a new Net::Telnet object</dt> 
<dd> <pre>    $obj = new Net::Telnet ([$host]);
    $obj = new Net::Telnet ([Binmode    =&gt; $mode,]
                            [Cmd_remove_mode =&gt; $mode,]
                            [Dump_Log   =&gt; $filename,]
                            [Errmode    =&gt; $errmode,]
                            [Family     =&gt; $family,]
                            [Fhopen     =&gt; $filehandle,]
                            [Host       =&gt; $host,]
                            [Input_log  =&gt; $file,]
                            [Input_record_separator =&gt; $chars,]
                            [Localfamily =&gt; $family,]
                            [Localhost   =&gt; $host,]
                            [Max_buffer_length =&gt; $len,]
                            [Ofs        =&gt; $chars,]
                            [Option_log =&gt; $file,]
                            [Ors        =&gt; $chars,]
                            [Output_field_separator =&gt; $chars,]
                            [Output_log =&gt; $file,]
                            [Output_record_separator =&gt; $chars,]
                            [Port       =&gt; $port,]
                            [Prompt     =&gt; $matchop,]
                            [Rs         =&gt; $chars,]
                            [Telnetmode =&gt; $mode,]
                            [Timeout    =&gt; $secs,]);
    </pre> <p>This is the constructor for Net::Telnet objects. A new object is returned on success, the error mode action is performed on failure - see &quot;errmode()&quot;. The optional arguments are short-cuts to methods of the same name.</p> <p>If the <i></i><i>$host</i><i></i> argument is given then the object is opened by connecting to TCP <i></i><i>$port</i><i></i> on <i></i><i>$host</i><i></i>. Also see &quot;open()&quot;. The new object returned is given the following defaults in the absence of corresponding named parameters:</p> </dd>
</dl> <ul> <li>The default <i>Host</i> is &quot;localhost&quot;</li> <li>The default <i>Port</i> is 23</li> <li>The default <i>Family</i> is &quot;ipv4&quot;</li> <li>The default <i>Prompt</i> is '/[\$%#&gt;] $/'</li> <li>The default <i>Timeout</i> is 10</li> <li>The default <i>Errmode</i> is &quot;die&quot;</li> <li>The default <i>Output_record_separator</i> is &quot;\n&quot;. Note that <i>Ors</i> is synonymous with <i>Output_record_separator</i>.</li> <li>The default <i>Input_record_separator</i> is &quot;\n&quot;. Note that <i>Rs</i> is synonymous with <i>Input_record_separator</i>.</li> <li>The default <i>Binmode</i> is 0, which means do newline translation.</li> <li>The default <i>Telnetmode</i> is 1, which means respond to TELNET commands in the data stream.</li> <li>The default <i>Cmd_remove_mode</i> is &quot;auto&quot;</li> <li>The defaults for <i>Dump_log</i>, <i>Input_log</i>, <i>Option_log</i>, and <i>Output_log</i> are &quot;&quot;, which means that logging is turned-off.</li> <li>The default <i>Max_buffer_length</i> is 1048576 bytes, i.e. 1 MiB.</li> <li>The default <i>Output_field_separator</i> is &quot;&quot;. Note that <i>Ofs</i> is synonymous with <i>Output_field_separator</i>.</li> <li>The default <i>Localhost</i> is &quot;&quot;</li> <li>The default <i>Localfamily</i> is &quot;ipv4&quot;</li>
</ul> 
<dl> 
<dt><b>binmode</b> - toggle newline translation</dt> 
<dd> <pre>    $mode = $obj-&gt;binmode;
    $prev = $obj-&gt;binmode($mode);
    </pre> <p>This method controls whether or not sequences of carriage returns and line feeds (CR LF or more specifically &quot;\015\012&quot;) are translated. By default they are translated (i.e. binmode is 0).</p> <p>If no argument is given, the current mode is returned.</p> <p>If <i></i><i>$mode</i><i></i> is 1 then binmode is <i>on</i> and newline translation is not done.</p> <p>If <i></i><i>$mode</i><i></i> is 0 then binmode is <i>off</i> and newline translation is done. In the input stream, each sequence of CR LF is converted to &quot;\n&quot; and in the output stream, each occurrence of &quot;\n&quot; is converted to a sequence of CR LF.</p> <p>Note that input is always buffered. Changing binmode doesn't effect what's already been read into the buffer. Output is not buffered and changing binmode will have an immediate effect.</p> </dd> 
<dt><b>break</b> - send TELNET break character</dt> 
<dd> <pre>    $ok = $obj-&gt;break;
    </pre> <p>This method sends the TELNET break character. This character is provided because it's a signal outside the ASCII character set which is currently given local meaning within many systems. It's intended to indicate that the Break Key or the Attention Key was hit.</p> <p>This method returns 1 on success, or performs the error mode action on failure.</p> </dd> 
<dt><b>buffer</b> - scalar reference to object's input buffer</dt> 
<dd> <pre>    $ref = $obj-&gt;buffer;
    </pre> <p>This method returns a scalar reference to the input buffer for <i></i><i>$obj</i><i></i>. Data in the input buffer is data that has been read from the remote side but has yet to be read by the user. Modifications to the input buffer are returned by a subsequent read.</p> </dd> 
<dt><b>buffer_empty</b> - discard all data in object's input buffer</dt> 
<dd> <pre>    $obj-&gt;buffer_empty;
    </pre> <p>This method removes all data in the input buffer for <i></i><i>$obj</i><i></i>.</p> </dd> 
<dt><b>close</b> - close object</dt> 
<dd> <pre>    $ok = $obj-&gt;close;
    </pre> <p>This method closes the socket, file, or pipe associated with the object. It always returns a value of 1.</p> </dd> 
<dt><b>cmd</b> - issue command and retrieve output</dt> 
<dd> <pre>    $ok = $obj-&gt;cmd($string);
    $ok = $obj-&gt;cmd(String   =&gt; $string,
                    [Output  =&gt; $ref,]
                    [Cmd_remove_mode =&gt; $mode,]
                    [Errmode =&gt; $mode,]
                    [Input_record_separator =&gt; $chars,]
                    [Ors     =&gt; $chars,]
                    [Output_record_separator =&gt; $chars,]
                    [Prompt  =&gt; $match,]
                    [Rs      =&gt; $chars,]
                    [Timeout =&gt; $secs,]);
    @output = $obj-&gt;cmd($string);
    @output = $obj-&gt;cmd(String   =&gt; $string,
                        [Output  =&gt; $ref,]
                        [Cmd_remove_mode =&gt; $mode,]
                        [Errmode =&gt; $mode,]
                        [Input_record_separator =&gt; $chars,]
                        [Ors     =&gt; $chars,]
                        [Output_record_separator =&gt; $chars,]
                        [Prompt  =&gt; $match,]
                        [Rs      =&gt; $chars,]
                        [Timeout =&gt; $secs,]);
    </pre> <p>This method sends the command <i></i><i>$string</i><i></i>, and reads the characters sent back by the command up until and including the matching prompt. It's assumed that the program to which you're sending is some kind of command prompting interpreter such as a shell.</p> <p>The command <i></i><i>$string</i><i></i> is automatically appended with the output_record_separator, by default it is &quot;\n&quot;. This is similar to someone typing a command and hitting the return key. Set the output_record_separator to change this behavior.</p> <p>In a scalar context, the characters read from the remote side are discarded and 1 is returned on success. On time-out, eof, or other failures, the error mode action is performed. See &quot;errmode()&quot;.</p> <p>In a list context, just the output generated by the command is returned, one line per element. In other words, all the characters in between the echoed back command string and the prompt are returned. If the command happens to return no output, a list containing one element, the empty string is returned. This is so the list will indicate true in a boolean context. On time-out, eof, or other failures, the error mode action is performed. See &quot;errmode()&quot;.</p> <p>The characters that matched the prompt may be retrieved using &quot;last_prompt()&quot;.</p> <p>Many command interpreters echo back the command sent. In most situations, this method removes the first line returned from the remote side (i.e. the echoed back command). See &quot;cmd_remove_mode()&quot; for more control over this feature.</p> <p>Use &quot;dump_log()&quot; to debug when this method keeps timing-out and you don't think it should.</p> <p>Consider using a combination of &quot;print()&quot; and &quot;waitfor()&quot; as an alternative to this method when it doesn't do what you want, e.g. the command you send prompts for input.</p> <p>The <i>Output</i> named parameter provides an alternative method of receiving command output. If you pass a scalar reference, all the output (even if it contains multiple lines) is returned in the referenced scalar. If you pass an array or hash reference, the lines of output are returned in the referenced array or hash. You can use &quot;input_record_separator()&quot; to change the notion of what separates a line.</p> <p>Optional named parameters are provided to override the current settings of cmd_remove_mode, errmode, input_record_separator, ors, output_record_separator, prompt, rs, and timeout. Rs is synonymous with input_record_separator and ors is synonymous with output_record_separator.</p> </dd> 
<dt><b>cmd_remove_mode</b> - toggle removal of echoed commands</dt> 
<dd> <pre>    $mode = $obj-&gt;cmd_remove_mode;
    $prev = $obj-&gt;cmd_remove_mode($mode);
    </pre> <p>This method controls how to deal with echoed back commands in the output returned by <b>cmd()</b>. Typically, when you send a command to the remote side, the first line of output returned is the command echoed back. Use this mode to remove the first line of output normally returned by <b>cmd()</b>.</p> <p>If no argument is given, the current mode is returned.</p> <p>If <i></i><i>$mode</i><i></i> is 0 then the command output returned from <b>cmd()</b> has no lines removed. If <i></i><i>$mode</i><i></i> is a positive integer, then the first <i></i><i>$mode</i><i></i> lines of command output are stripped.</p> <p>By default, <i></i><i>$mode</i><i></i> is set to &quot;auto&quot;. Auto means that whether or not the first line of command output is stripped, depends on whether or not the remote side offered to echo. By default, Net::Telnet always accepts an offer to echo by the remote side. You can change the default to reject such an offer using &quot;option_accept()&quot;.</p> <p>A warning is printed to STDERR when attempting to set this attribute to something that is not &quot;auto&quot; or a non-negative integer.</p> </dd> 
<dt><b>dump_log</b> - log all I/O in dump format</dt> 
<dd> <pre>    $fh = $obj-&gt;dump_log;
    $fh = $obj-&gt;dump_log($fh);
    $fh = $obj-&gt;dump_log($tiefh);
    $fh = $obj-&gt;dump_log($filename);
    </pre> <p>This method starts or stops dump format logging of all the object's input and output. The dump format shows the blocks read and written in a hexadecimal and printable character format. This method is useful when debugging, however you might want to first try &quot;input_log()&quot; as it's more readable.</p> <p>If no argument is given, the log filehandle is returned. A returned empty string indicates logging is off.</p> <p>To stop logging, use an empty string as an argument. The stopped filehandle is not closed.</p> <p>If an open filehandle is given, it is used for logging and returned. Otherwise, the argument is assumed to be the name of a file, the filename is opened for logging and a filehandle to it is returned. If the filehandle is not already opened or the filename can't be opened for writing, the error mode action is performed. The filehandle can be a tied filehandle.</p> </dd> 
<dt><b>eof</b> - end of file indicator</dt> 
<dd> <pre>    $eof = $obj-&gt;eof;
    </pre> <p>This method returns 1 if end of file has been read, otherwise it returns an empty string. Because the input is buffered this isn't the same thing as <i></i><i>$obj</i><i></i> has closed. In other words <i></i><i>$obj</i><i></i> can be closed but there still can be stuff in the buffer to be read. Under this condition you can still read but you won't be able to write.</p> </dd> 
<dt><b>errmode</b> - define action to be performed on error</dt> 
<dd> <pre>    $mode = $obj-&gt;errmode;
    $prev = $obj-&gt;errmode($mode);
    </pre> <p>This method gets or sets the action used when errors are encountered using the object. The first calling sequence returns the current error mode. The second calling sequence sets it to <i></i><i>$mode</i><i></i> and returns the previous mode. Valid values for <i></i><i>$mode</i><i></i> are &quot;die&quot; (the default), &quot;return&quot;, a <i>coderef</i>, or an <i>arrayref</i>.</p> <p>When mode is &quot;die&quot; and an error is encountered using the object, then an error message is printed to standard error and the program dies.</p> <p>When mode is &quot;return&quot; then the method generating the error places an error message in the object and returns an undefined value in a scalar context and an empty list in list context. The error message may be obtained using &quot;errmsg()&quot;.</p> <p>When mode is a <i>coderef</i>, then when an error is encountered <i>coderef</i> is called with the error message as its first argument. Using this mode you may have your own subroutine handle errors. If <i>coderef</i> itself returns then the method generating the error returns undefined or an empty list depending on context.</p> <p>When mode is an <i>arrayref</i>, the first element of the array must be a <i>coderef</i>. Any elements that follow are the arguments to <i>coderef</i>. When an error is encountered, the <i>coderef</i> is called with its arguments. Using this mode you may have your own subroutine handle errors. If the <i>coderef</i> itself returns then the method generating the error returns undefined or an empty list depending on context.</p> <p>A warning is printed to STDERR when attempting to set this attribute to something that is not &quot;die&quot;, &quot;return&quot;, a <i>coderef</i>, or an <i>arrayref</i> whose first element isn't a <i>coderef</i>.</p> </dd> 
<dt><b>errmsg</b> - most recent error message</dt> 
<dd> <pre>    $msg = $obj-&gt;errmsg;
    $prev = $obj-&gt;errmsg(@msgs);
    </pre> <p>The first calling sequence returns the error message associated with the object. The empty string is returned if no error has been encountered yet. The second calling sequence sets the error message for the object to the concatenation of <i></i><i>@msgs</i><i></i> and returns the previous error message. Normally, error messages are set internally by a method when an error is encountered.</p> </dd> 
<dt><b>error</b> - perform the error mode action</dt> 
<dd> <pre>    $obj-&gt;error(@msgs);
    </pre> <p>This method concatenates <i></i><i>@msgs</i><i></i> into a string and places it in the object as the error message. Also see &quot;errmsg()&quot;. It then performs the error mode action. Also see &quot;errmode()&quot;.</p> <p>If the error mode doesn't cause the program to die, then an undefined value or an empty list is returned depending on the context.</p> <p>This method is primarily used by this class or a sub-class to perform the user requested action when an error is encountered.</p> </dd> 
<dt><b>family</b> - IP address family for remote host</dt> 
<dd> <pre>    $family = $obj-&gt;family;
    $prev   = $obj-&gt;family($family);
    </pre> <p>This method designates which IP address family &quot;host()&quot; refers to, i.e. IPv4 or IPv6. IPv6 support is available when using perl 5.14 or later. With no argument it returns the current value set in the object. With an argument it sets the current address family to <i></i><i>$family</i><i></i> and returns the previous address family. Valid values are &quot;ipv4&quot;, &quot;ipv6&quot;, or &quot;any&quot;. When &quot;any&quot;, the &quot;host()&quot; can be a hostname or IP address for either IPv4 or IPv6. After connecting, you can use &quot;sockfamily()&quot; to determine which IP address family was used.</p> <p>The default value is &quot;ipv4&quot;.</p> <p>The error mode action is performed when attempting to set this attribute to something that isn't &quot;ipv4&quot;, &quot;ipv6&quot;, or &quot;any&quot;. It is also performed when attempting to set it to &quot;ipv6&quot; when the Socket module is less than version 1.94 or IPv6 is not supported in the OS as indicated by Socket::AF_INET6 not being defined.</p> </dd> 
<dt><b>fhopen</b> - use already open filehandle for I/O</dt> 
<dd> <pre>    $ok = $obj-&gt;fhopen($fh);
    </pre> <p>This method associates the open filehandle <i></i><i>$fh</i><i></i> with <i></i><i>$obj</i><i></i> for further I/O. Filehandle <i></i><i>$fh</i><i></i> must already be opened.</p> <p>Suppose you want to use the features of this module to do I/O to something other than a TCP port, for example STDIN or a filehandle opened to read from a process. Instead of opening the object for I/O to a TCP port by using &quot;open()&quot; or &quot;new()&quot;, call this method instead.</p> <p>The value 1 is returned success, the error mode action is performed on failure.</p> </dd> 
<dt><b>get</b> - read block of data</dt> 
<dd> <pre>    $data = $obj-&gt;get([Binmode    =&gt; $mode,]
                      [Errmode    =&gt; $errmode,]
                      [Telnetmode =&gt; $mode,]
                      [Timeout    =&gt; $secs,]);
    </pre> <p>This method reads a block of data from the object and returns it along with any buffered data. If no buffered data is available to return, it will wait for data to read using the timeout specified in the object. You can override that timeout using <i></i><i>$secs</i><i></i>. Also see &quot;timeout()&quot;. If buffered data is available to return, it also checks for a block of data that can be immediately read.</p> <p>On eof an undefined value is returned. On time-out or other failures, the error mode action is performed. To distinguish between eof or an error occurring when the error mode is not set to &quot;die&quot;, use &quot;eof()&quot;.</p> <p>Optional named parameters are provided to override the current settings of binmode, errmode, telnetmode, and timeout.</p> </dd> 
<dt><b>getline</b> - read next line</dt> 
<dd> <pre>    $line = $obj-&gt;getline([Binmode    =&gt; $mode,]
                          [Errmode    =&gt; $errmode,]
                          [Input_record_separator =&gt; $chars,]
                          [Rs         =&gt; $chars,]
                          [Telnetmode =&gt; $mode,]
                          [Timeout    =&gt; $secs,]);
    </pre> <p>This method reads and returns the next line of data from the object. You can use &quot;input_record_separator()&quot; to change the notion of what separates a line. The default is &quot;\n&quot;. If a line isn't immediately available, this method blocks waiting for a line or a time-out.</p> <p>On eof an undefined value is returned. On time-out or other failures, the error mode action is performed. To distinguish between eof or an error occurring when the error mode is not set to &quot;die&quot;, use &quot;eof()&quot;.</p> <p>Optional named parameters are provided to override the current settings of binmode, errmode, input_record_separator, rs, telnetmode, and timeout. Rs is synonymous with input_record_separator.</p> </dd> 
<dt><b>getlines</b> - read next lines</dt> 
<dd> <pre>    @lines = $obj-&gt;getlines([Binmode    =&gt; $mode,]
                            [Errmode    =&gt; $errmode,]
                            [Input_record_separator =&gt; $chars,]
                            [Rs         =&gt; $chars,]
                            [Telnetmode =&gt; $mode,]
                            [Timeout    =&gt; $secs,]
                            [All        =&gt; $boolean,]);
    </pre> <p>This method reads and returns all the lines of data from the object until end of file is read. You can use &quot;input_record_separator()&quot; to change the notion of what separates a line. The default is &quot;\n&quot;. A time-out error occurs if all the lines can't be read within the time-out interval. See &quot;timeout()&quot;.</p> <p>The behavior of this method was changed in version 3.03. Prior to version 3.03 this method returned just the lines available from the next read. To get that old behavior, use the optional named parameter <i>All</i> and set <i></i><i>$boolean</i><i></i> to &quot;&quot; or 0.</p> <p>If only eof is read then an empty list is returned. On time-out or other failures, the error mode action is performed. Use &quot;eof()&quot; to distinguish between reading only eof or an error occurring when the error mode is not set to &quot;die&quot;.</p> <p>Optional named parameters are provided to override the current settings of binmode, errmode, input_record_separator, rs, telnetmode, and timeout. Rs is synonymous with input_record_separator.</p> </dd> 
<dt><b>host</b> - name or IP address of remote host</dt> 
<dd> <pre>    $host = $obj-&gt;host;
    $prev = $obj-&gt;host($host);
    </pre> <p>This method designates the remote host for &quot;open()&quot;. It is either a hostname or an IP address. With no argument it returns the current value set in the object. With an argument it sets the current host name to <i></i><i>$host</i><i></i> and returns the previous value. Use &quot;family()&quot; to control which IP address family, IPv4 or IPv6, host refers to.</p> <p>The default value is &quot;localhost&quot;. It may also be set by &quot;open()&quot; or &quot;new()&quot;.</p> </dd> 
<dt><b>input_log</b> - log all input</dt> 
<dd> <pre>    $fh = $obj-&gt;input_log;
    $fh = $obj-&gt;input_log($fh);
    $fh = $obj-&gt;input_log($tiefh);
    $fh = $obj-&gt;input_log($filename);
    </pre> <p>This method starts or stops logging of input. This is useful when debugging. Also see &quot;dump_log()&quot;. Because most command interpreters echo back commands received, it's likely all your output will also be in this log. Note that input logging occurs after newline translation. See &quot;binmode()&quot; for details on newline translation.</p> <p>If no argument is given, the log filehandle is returned. A returned empty string indicates logging is off.</p> <p>To stop logging, use an empty string as an argument. The stopped filehandle is not closed.</p> <p>If an open filehandle is given, it is used for logging and returned. Otherwise, the argument is assumed to be the name of a file, the filename is opened for logging and a filehandle to it is returned. If the filehandle is not already opened or the filename can't be opened for writing, the error mode action is performed. The filehandle can be a tied filehandle.</p> </dd> 
<dt><b>input_record_separator</b> - input line delimiter</dt> 
<dd> <pre>    $chars = $obj-&gt;input_record_separator;
    $prev = $obj-&gt;input_record_separator($chars);
    </pre> <p>This method designates the line delimiter for input. It's used with &quot;getline()&quot;, &quot;getlines()&quot;, and &quot;cmd()&quot; to determine lines in the input.</p> <p>With no argument this method returns the current input record separator set in the object. With an argument it sets the input record separator to <i></i><i>$chars</i><i></i> and returns the previous value. Note that <i></i><i>$chars</i><i></i> must have length.</p> <p>A warning is printed to STDERR when attempting to set this attribute to a string with no length.</p> </dd> 
<dt><b>last_prompt</b> - last prompt read</dt> 
<dd> <pre>    $string = $obj-&gt;last_prompt;
    $prev = $obj-&gt;last_prompt($string);
    </pre> <p>With no argument this method returns the last prompt read by <b>cmd()</b> or <b>login()</b>. See &quot;prompt()&quot;. With an argument it sets the last prompt read to <i></i><i>$string</i><i></i> and returns the previous value. Normally, only internal methods set the last prompt.</p> </dd> 
<dt><b>lastline</b> - last line read</dt> 
<dd> <pre>    $line = $obj-&gt;lastline;
    $prev = $obj-&gt;lastline($line);
    </pre> <p>This method retrieves the last line read from the object. This may be a useful error message when the remote side abnormally closes the connection. Typically the remote side will print an error message before closing.</p> <p>With no argument this method returns the last line read from the object. With an argument it sets the last line read to <i></i><i>$line</i><i></i> and returns the previous value. Normally, only internal methods set the last line.</p> </dd> 
<dt><b>localfamily</b> - IP address family for local host</dt> 
<dd> <pre>    $localfamily = $obj-&gt;localfamily;
    $prev   = $obj-&gt;localfamily($family);
    </pre> <p>This method designates which IP address family &quot;localhost()&quot; refers to, i.e. IPv4 or IPv6. IPv6 support is available when using perl 5.14 or later. With no argument it returns the current value set in the object. With an argument it sets the current local address family to <i></i><i>$family</i><i></i> and returns the previous address family. Valid values are &quot;ipv4&quot;, &quot;ipv6&quot;, or &quot;any&quot;. When &quot;any&quot;, the &quot;localhost()&quot; can be a hostname or IP address for either IPv4 or IPv6.</p> <p>The default value is &quot;ipv4&quot;.</p> <p>The error mode action is performed when attempting to set this attribute to something that isn't &quot;ipv4&quot;, &quot;ipv6&quot;, or &quot;any&quot;. It is also performed when attempting to set it to &quot;ipv6&quot; when the Socket module is less than version 1.94 or IPv6 is not supported in the OS as indicated by Socket::AF_INET6 not being defined.</p> </dd> 
<dt><b>localhost</b> - bind local socket to a specific network interface</dt> 
<dd> <pre>    $localhost = $obj-&gt;localhost;
    $prev = $obj-&gt;localhost($host);
    </pre> <p>This method designates the local socket IP address for &quot;open()&quot;. It is either a hostname, an IP address, or a null string (i.e. &quot;&quot;). A null string disables this feature.</p> <p>Normally the OS picks which local network interface to use. This method is useful when the local machine has more than one network interface and you want to bind to a specific one. With no argument it returns the current value set in the object. With an argument it sets the current local host name to <i></i><i>$host</i><i></i> and returns the previous value. Use &quot;localfamily()&quot; to control which IP address family, IPv4 or IPv6, local host refers to.</p> <p>The default value is &quot;&quot;.</p> </dd> 
<dt><b>login</b> - perform standard login</dt> 
<dd> <pre>    $ok = $obj-&gt;login($username, $password);
    $ok = $obj-&gt;login(Name     =&gt; $username,
                      Password =&gt; $password,
                      [Errmode =&gt; $mode,]
                      [Prompt  =&gt; $match,]
                      [Timeout =&gt; $secs,]);
    </pre> <p>This method performs a standard login by waiting for a login prompt and responding with <i></i><i>$username</i><i></i>, then waiting for the password prompt and responding with <i></i><i>$password</i><i></i>, and then waiting for the command interpreter prompt. If any of those prompts sent by the remote side don't match what's expected, this method will time-out, unless timeout is turned off.</p> <p>Login prompt must match either of these case insensitive patterns:</p>  <pre>    /login[: ]*$/i
    /username[: ]*$/i
    </pre> <p>Password prompt must match this case insensitive pattern:</p>  <pre>    /password[: ]*$/i
    </pre> <p>The command interpreter prompt must match the current setting of prompt. See &quot;prompt()&quot;.</p> <p>Use &quot;dump_log()&quot; to debug when this method keeps timing-out and you don't think it should.</p> <p>Consider using a combination of &quot;print()&quot; and &quot;waitfor()&quot; as an alternative to this method when it doesn't do what you want, e.g. the remote host doesn't prompt for a username.</p> <p>On success, 1 is returned. On time out, eof, or other failures, the error mode action is performed. See &quot;errmode()&quot;.</p> <p>Optional named parameters are provided to override the current settings of errmode, prompt, and timeout.</p> </dd> 
<dt><b>max_buffer_length</b> - maximum size of input buffer</dt> 
<dd> <pre>    $len = $obj-&gt;max_buffer_length;
    $prev = $obj-&gt;max_buffer_length($len);
    </pre> <p>This method designates the maximum size of the input buffer. An error is generated when a read causes the buffer to exceed this limit. The default value is 1,048,576 bytes (1 MiB). The input buffer can grow much larger than the block size when you continuously read using &quot;getline()&quot; or &quot;waitfor()&quot; and the data stream contains no newlines or matching waitfor patterns.</p> <p>With no argument, this method returns the current maximum buffer length set in the object. With an argument it sets the maximum buffer length to <i></i><i>$len</i><i></i> and returns the previous value. Values of <i></i><i>$len</i><i></i> smaller than 512 will be adjusted to 512.</p> <p>A warning is printed to STDERR when attempting to set this attribute to something that isn't a positive integer.</p> </dd> 
<dt><b>ofs</b> - field separator for print</dt> 
<dd> <pre>    $chars = $obj-&gt;ofs
    $prev = $obj-&gt;ofs($chars);
    </pre> <p>This method is synonymous with &quot;output_field_separator()&quot;.</p> </dd> 
<dt><b>open</b> - connect to port on remote host</dt> 
<dd> <pre>    $ok = $obj-&gt;open($host);
    $ok = $obj-&gt;open([Host        =&gt; $host,]
                     [Port        =&gt; $port,]
                     [Family      =&gt; $family,]
                     [Errmode     =&gt; $mode,]
                     [Timeout     =&gt; $secs,]
                     [Localhost   =&gt; $host,]
                     [Localfamily =&gt; $family,]);
    </pre> <p>This method opens a TCP connection to <i></i><i>$port</i><i></i> on <i></i><i>$host</i><i></i> for the IP address <i></i><i>$family</i><i></i>. If any of those arguments are missing then the current attribute value for the object is used. Specifying <i>Host</i> sets that attribute for the object. Specifying any of the other optional named parameters overrides the current setting.</p> <p>The default IP address family is &quot;ipv4&quot;. <i></i><i>$family</i><i></i> may be set to &quot;ipv4&quot;, &quot;ipv6&quot;, or &quot;any&quot;. See &quot;family()&quot; for more details.</p> <p><i>Localhost</i> is used to bind to a specific local network interface.</p> <p>If the object is already open, it is closed before attempting a connection.</p> <p>On success 1 is returned. On time-out or other connection failures, the error mode action is performed. See &quot;errmode()&quot;.</p> <p>Time-outs don't work for this method on machines that don't implement SIGALRM - most notably MS-Windows machines. For those machines, an error is returned when the system reaches its own time-out while trying to connect.</p> <p>A side effect of this method is to reset the alarm interval associated with SIGALRM.</p> </dd> 
<dt><b>option_accept</b> - indicate willingness to accept a TELNET option</dt> 
<dd> <pre>    $fh = $obj-&gt;option_accept([Do   =&gt; $telopt,]
                              [Dont =&gt; $telopt,]
                              [Will =&gt; $telopt,]
                              [Wont =&gt; $telopt,]);
    </pre> <p>This method is used to indicate whether to accept or reject an offer to enable a TELNET option made by the remote side. If you're using <i>Do</i> or <i>Will</i> to indicate a willingness to enable, then a notification callback must have already been defined by a prior call to &quot;option_callback()&quot;. See &quot;option_callback()&quot; for details on receiving enable/disable notification of a TELNET option.</p> <p>You can give multiple <i>Do</i>, <i>Dont</i>, <i>Will</i>, or <i>Wont</i> arguments for different TELNET options in the same call to this method.</p> <p>The following example describes the meaning of the named parameters. A TELNET option, such as &quot;TELOPT_ECHO&quot; used below, is an integer constant that you can import from Net::Telnet. See the source in file Telnet.pm for the complete list.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i>Do</i> =&gt; &quot;TELOPT_ECHO&quot;</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>we'll accept an offer to enable the echo option on the local side</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><i>Dont</i> =&gt; &quot;TELOPT_ECHO&quot;</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>we'll reject an offer to enable the echo option on the local side</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><i>Will</i> =&gt; &quot;TELOPT_ECHO&quot;</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>we'll accept an offer to enable the echo option on the remote side</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><i>Wont</i> =&gt; &quot;TELOPT_ECHO&quot;</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>we'll reject an offer to enable the echo option on the remote side</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd>Use &quot;option_send()&quot; to send a request to the remote side to enable or disable a particular TELNET option.</dd>
</dl> 
<dl> 
<dt><b>option_callback</b> - define the option negotiation callback</dt> 
<dd> <pre>    $coderef = $obj-&gt;option_callback;
    $prev = $obj-&gt;option_callback($coderef);
    </pre> <p>This method defines the callback subroutine that is called when a TELNET option is enabled or disabled. Once defined, the <i>option_callback</i> may not be undefined. However, calling this method with a different <i></i><i>$coderef</i><i></i> changes it.</p> <p>A warning is printed to STDERR when attempting to set this attribute to something that isn't a coderef.</p> <p>Here are the circumstances that invoke <i></i><i>$coderef</i><i></i>:</p> </dd>
</dl> <ul> <li>An option becomes enabled because the remote side requested an enable and &quot;option_accept()&quot; had been used to arrange that it be accepted.</li> <li>The remote side arbitrarily decides to disable an option that is currently enabled. Note that Net::Telnet always accepts a request to disable from the remote side.</li> <li>&quot;option_send()&quot; was used to send a request to enable or disable an option and the response from the remote side has just been received. Note, that if a request to enable is rejected then <i></i><i>$coderef</i><i></i> is still invoked even though the option didn't change.</li> <li>Here are the arguments passed to <i>&amp;$coderef</i>:  <pre>    &amp;$coderef($obj, $option, $is_remote,
              $is_enabled, $was_enabled, $buf_position);
    </pre> </li>
</ul> <ul> <li>1. <i></i><i>$obj</i><i></i> is the Net::Telnet object</li> <li>2. <i></i><i>$option</i><i></i> is the TELNET option. Net::Telnet exports constants for the various TELNET options which just equate to an integer.</li> <li>3. <i></i><i>$is_remote</i><i></i> is a boolean indicating for which side the option applies.</li> <li>4. <i></i><i>$is_enabled</i><i></i> is a boolean indicating the option is enabled or disabled</li> <li>5. <i></i><i>$was_enabled</i><i></i> is a boolean indicating the option was previously enabled or disabled</li> <li>6. <i></i><i>$buf_position</i><i></i> is an integer indicating the position in the object's input buffer where the option takes effect. See &quot;buffer()&quot; to access the object's input buffer.</li>
</ul> 
<dl> 
<dt><b>option_log</b> - log all TELNET options sent or received</dt> 
<dd> <pre>    $fh = $obj-&gt;option_log;
    $fh = $obj-&gt;option_log($fh);
    $fh = $obj-&gt;option_log($tiefh);
    $fh = $obj-&gt;option_log($filename);
    </pre> <p>This method starts or stops logging of all TELNET options being sent or received. This is useful for debugging when you send options via &quot;option_send()&quot; or you arrange to accept option requests from the remote side via &quot;option_accept()&quot;. Also see &quot;dump_log()&quot;.</p> <p>If no argument is given, the log filehandle is returned. An empty string indicates logging is off.</p> <p>To stop logging, use an empty string as an argument. The stopped filehandle is not closed.</p> <p>If an open filehandle is given, it is used for logging and returned. Otherwise, the argument is assumed to be the name of a file, the filename is opened for logging and a filehandle to it is returned. If the filehandle is not already opened or the filename can't be opened for writing, the error mode action is performed. The filehandle can be a tied filehandle.</p> </dd> 
<dt><b>option_send</b> - send TELNET option negotiation request</dt> 
<dd> <pre>    $ok = $obj-&gt;option_send([Do    =&gt; $telopt,]
                            [Dont  =&gt; $telopt,]
                            [Will  =&gt; $telopt,]
                            [Wont  =&gt; $telopt,]
                            [Async =&gt; $boolean,]);
    </pre> <p>This method is not yet implemented. Look for it in a future version.</p> </dd> 
<dt><b>option_state</b> - get current state of a TELNET option</dt> 
<dd> <pre>    $hashref = $obj-&gt;option_state($telopt);
    </pre> <p>This method returns a hashref containing a copy of the current state of TELNET option <i></i><i>$telopt</i><i></i>.</p> <p>Here are the values returned in the hash:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><i></i><i>$hashref</i><i></i>-&gt;{remote_enabled}</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>boolean that indicates if the option is enabled on the remote side.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><i></i><i>$hashref</i><i></i>-&gt;{remote_enable_ok}</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>boolean that indicates if it's ok to accept an offer to enable this option on the remote side.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><i></i><i>$hashref</i><i></i>-&gt;{remote_state}</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>string used to hold the internal state of option negotiation for this option on the remote side.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><i></i><i>$hashref</i><i></i>-&gt;{local_enabled}</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>boolean that indicates if the option is enabled on the local side.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><i></i><i>$hashref</i><i></i>-&gt;{local_enable_ok}</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>boolean that indicates if it's ok to accept an offer to enable this option on the local side.</dd>
</dl> 
<dl> 
<dt>•</dt> 
<dd><i></i><i>$hashref</i><i></i>-&gt;{local_state}</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>string used to hold the internal state of option negotiation for this option on the local side.</dd>
</dl>  
<dl> 
<dt><b>ors</b> - output line delimiter</dt> 
<dd> <pre>    $chars = $obj-&gt;ors;
    $prev = $obj-&gt;ors($chars);
    </pre> <p>This method is synonymous with &quot;output_record_separator()&quot;.</p> </dd> 
<dt><b>output_field_separator</b> - field separator for print</dt> 
<dd> <pre>    $chars = $obj-&gt;output_field_separator;
    $prev = $obj-&gt;output_field_separator($chars);
    </pre> <p>This method designates the output field separator for &quot;print()&quot;. Ordinarily the print method simply prints out the comma separated fields you specify. Set this to specify what's printed between fields.</p> <p>With no argument this method returns the current output field separator set in the object. With an argument it sets the output field separator to <i></i><i>$chars</i><i></i> and returns the previous value.</p> <p>By default it's set to an empty string.</p> </dd> 
<dt><b>output_log</b> - log all output</dt> 
<dd> <pre>    $fh = $obj-&gt;output_log;
    $fh = $obj-&gt;output_log($fh);
    $fh = $obj-&gt;output_log($tiefh);
    $fh = $obj-&gt;output_log($filename);
    </pre> <p>This method starts or stops logging of output. This is useful when debugging. Also see &quot;dump_log()&quot;. Because most command interpreters echo back commands received, it's likely all your output would also be in an input log. See &quot;input_log()&quot;. Note that output logging occurs before newline translation. See &quot;binmode()&quot; for details on newline translation.</p> <p>If no argument is given, the log filehandle is returned. A returned empty string indicates logging is off.</p> <p>To stop logging, use an empty string as an argument. The stopped filehandle is not closed.</p> <p>If an open filehandle is given, it is used for logging and returned. Otherwise, the argument is assumed to be the name of a file, the filename is opened for logging and a filehandle to it is returned. If the filehandle is not already opened or the filename can't be opened for writing, the error mode action is performed. The filehandle can be a tied filehandle.</p> </dd> 
<dt><b>output_record_separator</b> - output line delimiter</dt> 
<dd> <pre>    $chars = $obj-&gt;output_record_separator;
    $prev = $obj-&gt;output_record_separator($chars);
    </pre> <p>This method designates the output line delimiter for &quot;print()&quot; and &quot;cmd()&quot;. Set this to specify what's printed at the end of &quot;print()&quot; and &quot;cmd()&quot;.</p> <p>The output record separator is set to &quot;\n&quot; by default, so there's no need to append all your commands with a newline. To avoid printing the output_record_separator use &quot;put()&quot; or set the output_record_separator to an empty string.</p> <p>With no argument this method returns the current output record separator set in the object. With an argument it sets the output record separator to <i></i><i>$chars</i><i></i> and returns the previous value.</p> </dd> 
<dt><b>peerhost</b> - IP address of the other end of the socket connection</dt> 
<dd> <pre>    $ipaddr = $obj-&gt;peerhost;
    </pre> <p>This method returns a string which is the IPv4 or IPv6 address the remote socket is bound to (i.e. it is the IP address of &quot;host()&quot;). It returns &quot;&quot; when not connected.</p> </dd> 
<dt><b>peerport</b> - TCP port of the other end of the socket connection</dt> 
<dd> <pre>    $port = $obj-&gt;peerport;
    </pre> <p>This method returns the port number which the remote socket is bound to. It is the same as the &quot;port()&quot; number when connected. It returns &quot;&quot; when not connected.</p> </dd> 
<dt><b>port</b> - remote port</dt> 
<dd> <pre>    $port = $obj-&gt;port;
    $prev = $obj-&gt;port($port);
    </pre> <p>This method designates the remote TCP port for &quot;open()&quot;. With no argument this method returns the current port number. With an argument it sets the current port number to <i></i><i>$port</i><i></i> and returns the previous port. If <i></i><i>$port</i><i></i> is a TCP service name, then it's first converted to a port number using the perl function &quot;getservbyname()&quot;.</p> <p>The default value is 23.</p> <p>The error mode action is performed when attempting to set this attribute to something that is not a positive integer or a valid TCP service name.</p> </dd> 
<dt><b>print</b> - write to object</dt> 
<dd> <pre>    $ok = $obj-&gt;print(@list);
    </pre> <p>This method writes <i></i><i>@list</i><i></i> followed by the <i>output_record_separator</i> to the open object and returns 1 if all data was successfully written. On time-out or other failures, the error mode action is performed. See &quot;errmode()&quot;.</p> <p>By default, the &quot;output_record_separator()&quot; is set to &quot;\n&quot; so all your commands automatically end with a newline. In most cases your output is being read by a command interpreter which won't accept a command until newline is read. This is similar to someone typing a command and hitting the return key. To avoid printing a trailing &quot;\n&quot; use &quot;put()&quot; instead or set the output_record_separator to an empty string.</p> <p>On failure, it's possible that some data was written. If you choose to try and recover from a print timing-out, use &quot;print_length()&quot; to determine how much was written before the error occurred.</p> <p>You may also use the output field separator to print a string between the list elements. See &quot;output_field_separator()&quot;.</p> </dd> 
<dt><b>print_length</b> - number of bytes written by print</dt> 
<dd> <pre>    $num = $obj-&gt;print_length;
    </pre> <p>This returns the number of bytes successfully written by the most recent &quot;print()&quot; or &quot;put()&quot;.</p> </dd> 
<dt><b>prompt</b> - pattern to match a prompt</dt> 
<dd> <pre>    $matchop = $obj-&gt;prompt;
    $prev = $obj-&gt;prompt($matchop);
    </pre> <p>This method sets the pattern used to find a prompt in the input stream. It must be a string representing a valid perl pattern match operator. The methods &quot;login()&quot; and &quot;cmd()&quot; try to read until matching the prompt. They will fail with a time-out error if the pattern you've chosen doesn't match what the remote side sends.</p> <p>With no argument this method returns the prompt set in the object. With an argument it sets the prompt to <i></i><i>$matchop</i><i></i> and returns the previous value.</p> <p>The default prompt is '/[\$%#&gt;] $/'</p> <p>Always use single quotes, instead of double quotes, to construct <i></i><i>$matchop</i><i></i> (e.g. '/bash\$ $/'). If you're constructing a DOS like file path, you'll need to use four backslashes to represent one (e.g. '/c:\\\\users\\\\bill&gt;$/i').</p> <p>Of course don't forget about regexp metacharacters like &quot;.&quot;, &quot;[&quot;, or &quot;$&quot;. You'll only need a single backslash to quote them. The anchor metacharacters &quot;^&quot; and &quot;$&quot; refer to positions in the input buffer.</p> <p>The error mode action is performed when attempting to set this attribute with a match operator missing its opening delimiter.</p> </dd> 
<dt><b>put</b> - write to object</dt> 
<dd> <pre>    $ok = $obj-&gt;put($string);
    $ok = $obj-&gt;put(String      =&gt; $string,
                    [Binmode    =&gt; $mode,]
                    [Errmode    =&gt; $errmode,]
                    [Telnetmode =&gt; $mode,]
                    [Timeout    =&gt; $secs,]);
    </pre> <p>This method writes <i></i><i>$string</i><i></i> to the opened object and returns 1 if all data was successfully written. This method is like &quot;print()&quot; except that it doesn't write the trailing output_record_separator (&quot;\n&quot; by default). On time-out or other failures, the error mode action is performed. See &quot;errmode()&quot;.</p> <p>On failure, it's possible that some data was written. If you choose to try and recover from a put timing-out, use &quot;print_length()&quot; to determine how much was written before the error occurred.</p> <p>Optional named parameters are provided to override the current settings of binmode, errmode, telnetmode, and timeout.</p> </dd> 
<dt><b>rs</b> - input line delimiter</dt> 
<dd> <pre>    $chars = $obj-&gt;rs;
    $prev = $obj-&gt;rs($chars);
    </pre> <p>This method is synonymous with &quot;input_record_separator()&quot;.</p> </dd> 
<dt><b>sockfamily</b> - IP address family of connected local socket</dt> 
<dd> <pre>    $sockfamily = $obj-&gt;sockfamily;
    </pre> <p>This method returns which IP address family &quot;open()&quot; used to successfully connect. It is most useful when the requested address &quot;family()&quot; for &quot;open()&quot; was &quot;any&quot;. Values returned may be &quot;ipv4&quot;, &quot;ipv6&quot;, or &quot;&quot; (when not connected).</p> </dd> 
<dt><b>sockhost</b> - IP address of this end of the socket connection</dt> 
<dd> <pre>    $ipaddr = $obj-&gt;sockhost;
    </pre> <p>This method returns a string which is the IPv4 or IPv6 address the local socket is bound to. It returns &quot;&quot; when not connected.</p> </dd> 
<dt><b>sockport</b> - TCP port of this end of the socket connection</dt> 
<dd> <pre>    $port = $obj-&gt;sockport;
    </pre> <p>This method returns the port number which the local socket is bound to. It returns &quot;&quot; when not connected.</p> </dd> 
<dt><b>telnetmode</b> - turn off/on telnet command interpretation</dt> 
<dd> <pre>    $mode = $obj-&gt;telnetmode;
    $prev = $obj-&gt;telnetmode($mode);
    </pre> <p>This method controls whether or not TELNET commands in the data stream are recognized and handled. The TELNET protocol uses certain character sequences sent in the data stream to control the session. If the port you're connecting to isn't using the TELNET protocol, then you should turn this mode off. The default is <i>on</i>.</p> <p>If no argument is given, the current mode is returned.</p> <p>If <i></i><i>$mode</i><i></i> is 0 then telnet mode is off. If <i></i><i>$mode</i><i></i> is 1 then telnet mode is on.</p> </dd> 
<dt><b>timed_out</b> - time-out indicator</dt> 
<dd> <pre>    $boolean = $obj-&gt;timed_out;
    $prev = $obj-&gt;timed_out($boolean);
    </pre> <p>This method indicates if a previous read, write, or open method timed-out. Remember that timing-out is itself an error. To be able to invoke &quot;timed_out()&quot; after a time-out error, you'd have to change the default error mode to something other than &quot;die&quot;. See &quot;errmode()&quot;.</p> <p>With no argument this method returns 1 if the previous method timed-out. With an argument it sets the indicator. Normally, only internal methods set this indicator.</p> </dd> 
<dt><b>timeout</b> - I/O time-out interval</dt> 
<dd> <pre>    $secs = $obj-&gt;timeout;
    $prev = $obj-&gt;timeout($secs);
    </pre> <p>This method sets the timeout interval used when performing I/O or connecting to a port. When a method doesn't complete within the timeout interval then it's an error and the error mode action is performed.</p> <p>A timeout may be expressed as a relative or absolute value. If <i></i><i>$secs</i><i></i> is greater than or equal to the time the program started, as determined by $^T, then it's an absolute time value for when time-out occurs. The perl function &quot;time()&quot; may be used to obtain an absolute time value. For a relative time-out value less than $^T, time-out happens <i></i><i>$secs</i><i></i> from when the method begins.</p> <p>If <i></i><i>$secs</i><i></i> is 0 then time-out occurs if the data cannot be immediately read or written. Use the undefined value to turn off timing-out completely.</p> <p>With no argument this method returns the timeout set in the object. With an argument it sets the timeout to <i></i><i>$secs</i><i></i> and returns the previous value. The default timeout value is 10 seconds.</p> <p>A warning is printed to STDERR when attempting to set this attribute to something that is not an &quot;undef&quot; or a non-negative integer.</p> </dd> 
<dt><b>waitfor</b> - wait for pattern in the input</dt> 
<dd> <pre>    $ok = $obj-&gt;waitfor($matchop);
    $ok = $obj-&gt;waitfor([Match      =&gt; $matchop,]
                        [String     =&gt; $string,]
                        [Binmode    =&gt; $mode,]
                        [Errmode    =&gt; $errmode,]
                        [Telnetmode =&gt; $mode,]
                        [Timeout    =&gt; $secs,]);
    ($prematch, $match) = $obj-&gt;waitfor($matchop);
    ($prematch, $match) = $obj-&gt;waitfor([Match      =&gt; $matchop,]
                                        [String     =&gt; $string,]
                                        [Binmode    =&gt; $mode,]
                                        [Errmode    =&gt; $errmode,]
                                        [Telnetmode =&gt; $mode,]
                                        [Timeout    =&gt; $secs,]);
    </pre> <p>This method reads until a pattern match or string is found in the input stream. All the characters before and including the match are removed from the input stream.</p> <p>In a list context the characters before the match and the matched characters are returned in <i></i><i>$prematch</i><i></i> and <i></i><i>$match</i><i></i>. In a scalar context, the matched characters and all characters before it are discarded and 1 is returned on success. On time-out, eof, or other failures, for both list and scalar context, the error mode action is performed. See &quot;errmode()&quot;.</p> <p>You can specify more than one pattern or string by simply providing multiple <i>Match</i> and/or <i>String</i> named parameters. A <i></i><i>$matchop</i><i></i> must be a string representing a valid Perl pattern match operator. The <i></i><i>$string</i><i></i> is just a substring to find in the input stream.</p> <p>Use &quot;dump_log()&quot; to debug when this method keeps timing-out and you don't think it should.</p> <p>An optional named parameter is provided to override the current setting of timeout.</p> <p>To avoid unexpected backslash interpretation, always use single quotes instead of double quotes to construct a match operator argument for &quot;prompt()&quot; and &quot;waitfor()&quot; (e.g. '/bash\$ $/'). If you're constructing a DOS like file path, you'll need to use four backslashes to represent one (e.g. '/c:\\\\users\\\\bill&gt;$/i').</p> <p>Of course don't forget about regexp metacharacters like &quot;.&quot;, &quot;[&quot;, or &quot;$&quot;. You'll only need a single backslash to quote them. The anchor metacharacters &quot;^&quot; and &quot;$&quot; refer to positions in the input buffer.</p> <p>Optional named parameters are provided to override the current settings of binmode, errmode, telnetmode, and timeout.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>RFC 854</dt> 
<dd>TELNET Protocol Specification <p>http://tools.ietf.org/html/rfc854</p> </dd> 
<dt>RFC 1143</dt> 
<dd>Q Method of Implementing TELNET Option Negotiation <p>http://tools.ietf.org/html/rfc1143</p> </dd> 
<dt>TELNET Option Assignments</dt> 
<dd>http://www.iana.org/assignments/telnet-options</dd>
</dl> <h2>EXAMPLES</h2>
<p>Setting &quot;prompt()&quot; to match a user's shell prompt can be tricky. This example logs in without knowing the shell prompt and then sets it to match &quot;prompt()&quot;. It requires /usr/bin/env and /bin/sh on the remote host.</p>

<pre>    my $host = 'your_destination_host_here';
    my $user = 'your_username_here';
    my $passwd = 'your_password_here';
    my ($t, @output);
    ## Create a Net::Telnet object.
    use Net::Telnet ();
    $t = new Net::Telnet (Timeout  =&gt; 10);
    ## Connect and login.
    $t-&gt;open($host);
    $t-&gt;waitfor('/login: ?$/i');
    $t-&gt;print($user);
    $t-&gt;waitfor('/password: ?$/i');
    $t-&gt;print($passwd);
    ## Switch to a known shell, using a known prompt.
    $t-&gt;prompt('/&lt;xPROMPTx&gt; $/');
    $t-&gt;errmode(&quot;return&quot;);
    $t-&gt;cmd(&quot;exec /usr/bin/env 'PS1=&lt;xPROMPTx&gt; ' /bin/sh -i&quot;)
        or die &quot;login failed to remote host $host&quot;;
    $t-&gt;errmode(&quot;die&quot;);
    ## Now you can do cmd() to your heart's content.
    @output = $t-&gt;cmd(&quot;uname -a&quot;);
    print @output;
    exit;
</pre>
<p>Usually you want the remote TERM environment variable to be set to something like &quot;dumb&quot; so you don't read escape sequences meant to be interpreted by a display terminal. It is best to set it via &quot;cmd()&quot;, or via &quot;waitfor()&quot; and &quot;print()&quot;. It is also possible to negotiate the terminal type via telnet. Here is how to do that.</p>

<pre>    ## Module import.
    use Net::Telnet qw(TELNET_IAC TELNET_SB TELNET_SE TELOPT_TTYPE);
    ## Global variables.
    my $Term;
    ## Main program.
    {
        my $host = &quot;your_destination_host_here&quot;;
        my $user = &quot;your_username_here&quot;;
        my $passwd = &quot;your_password_here&quot;;
        my $prompt = '/bash\$ $/';  # your regexp for shell prompt here
        my $t;
        $t = new Net::Telnet (Prompt =&gt; $prompt);
        ## Set up callbacks to negotiate terminal type.
        $t-&gt;option_callback(sub {});
        $t-&gt;suboption_callback(\&amp;subopt_callback);
        $t-&gt;option_accept(Do =&gt; TELOPT_TTYPE);
        ## Login and print value of TERM.
        $Term = &quot;dumb&quot;;
        $t-&gt;open($host);
        $t-&gt;login($user, $passwd);
        print $t-&gt;cmd('hostname');
        print &quot;TERM=&quot;, $t-&gt;cmd('echo $TERM');
        $t-&gt;close;
        exit;
    } # end main program
    sub subopt_callback {
        my ($t, $option, $parameters) = @_;
        my $telcmd;
        if ($option == TELOPT_TTYPE) {
            $telcmd = pack(&quot;C4 A* C2&quot;, TELNET_IAC, TELNET_SB, TELOPT_TTYPE, 0,
                           $Term, TELNET_IAC, TELNET_SE);
            $t-&gt;put(String =&gt; $telcmd,
                    Telnetmode =&gt; 0);
        }
        1;
    } # end sub subopt_callback
</pre>
<p>You can also use Net::Telnet to interact with local programs. This example changes a user's login password. It introduces the &quot;spawn()&quot; subroutine to start a program and associate a filehandle with its standard I/O. Because the passwd program always prompts for passwords on its controlling terminal, the IO::Pty module is used to create a new pseudo terminal for use by passwd. The Net::Telnet object reads and writes to that pseudo terminal. To use the code below, substitute &quot;changeme&quot; with the actual old and new passwords.</p>
<p>## Main program. { <br/> my ($pty, $passwd); <br/> my $oldpw = &quot;changeme&quot;; <br/> my $newpw = &quot;changeme&quot;;</p>

<pre>    ## Start passwd program.
    $pty = spawn(&quot;passwd&quot;);
    ## Create a Net::Telnet object to perform I/O on passwd's tty.
    use Net::Telnet;
    $passwd = new Net::Telnet (-fhopen =&gt; $pty,
                               -timeout =&gt; 2,
                               -output_record_separator =&gt; &quot;\r&quot;,
                               -telnetmode =&gt; 0,
                               -cmd_remove_mode =&gt; 1);
    $passwd-&gt;errmode(&quot;return&quot;);
    ## Send existing password.
    $passwd-&gt;waitfor('/password: ?$/i')
        or die &quot;no old password prompt: &quot;, $passwd-&gt;lastline;
    $passwd-&gt;print($oldpw);
    ## Send new password.
    $passwd-&gt;waitfor('/new (\w+\s)?password: ?$/i')
        or die &quot;bad old password: &quot;, $passwd-&gt;lastline;
    $passwd-&gt;print($newpw);
    ## Send new password verification.
    $passwd-&gt;waitfor('/new (\w+\s)?password: ?$/i')
        or die &quot;bad new password: &quot;, $passwd-&gt;lastline;
    $passwd-&gt;print($newpw);
    ## Display success or failure.
    $passwd-&gt;waitfor('/(changed|updated)/')
        or die &quot;bad new password: &quot;, $passwd-&gt;lastline;
    print $passwd-&gt;lastline;
    $passwd-&gt;close;
    exit;
} # end main program
</pre>
<p>sub spawn { <br/> my (@cmd) = @_; <br/> my ($pid, $pty, $tty, $tty_fd);</p>

<pre>    ## Create a new pseudo terminal.
    use IO::Pty ();
    $pty = new IO::Pty
        or die $!;
    ## Execute the program in another process.
    unless ($pid = fork) {  # child process
        die &quot;problem spawning program: $!\n&quot; unless defined $pid;
        ## Disassociate process from its controlling terminal.
        use POSIX ();
        POSIX::setsid()
            or die &quot;setsid failed: $!&quot;;
        ## Associate process with a new controlling terminal.
        $pty-&gt;make_slave_controlling_terminal;
        $tty = $pty-&gt;slave;
        $tty_fd = $tty-&gt;fileno;
        close $pty;
        ## Make standard I/O use the new controlling terminal.
        open STDIN, &quot;&lt;&amp;$tty_fd&quot; or die $!;
        open STDOUT, &quot;&gt;&amp;$tty_fd&quot; or die $!;
        open STDERR, &quot;&gt;&amp;STDOUT&quot; or die $!;
        close $tty;
        ## Execute requested program.
        exec @cmd
            or die &quot;problem executing $cmd[0]\n&quot;;
    } # end child process
    $pty;
} # end sub spawn
</pre>
<p>Here is an example that uses the openssh program to connect to a remote host. It uses the &quot;spawn()&quot; subroutine, from the password changing example above, to start the ssh program and then read and write to it via a Net::Telnet object. This example turns off ssh host key checking, which reduces your ability to know when someone on the network is impersonating the remote host. To use the code below, substitute &quot;changeme&quot; with the actual host, user, password, and command prompt.</p>

<pre>    ## Main program.
    {
        my $host = &quot;changeme&quot;;
        my $user = &quot;changeme&quot;;
        my $passwd = &quot;changeme&quot;;
        my $prompt = '/changeme\$ $/';
        my ($buf, $match, $pty, $ssh, @lines);
        ## Start ssh program.
        $pty = spawn(&quot;ssh&quot;,
                     &quot;-l&quot;, $user,
                     &quot;-e&quot;, &quot;none&quot;,
                     &quot;-F&quot;, &quot;/dev/null&quot;,
                     &quot;-o&quot;, &quot;PreferredAuthentications=password&quot;,
                     &quot;-o&quot;, &quot;NumberOfPasswordPrompts=1&quot;,
                     &quot;-o&quot;, &quot;StrictHostKeyChecking=no&quot;,
                     &quot;-o&quot;, &quot;UserKnownHostsFile=/dev/null&quot;,
                     $host);
        ## Create a Net::Telnet object to perform I/O on ssh's tty.
        use Net::Telnet;
        $ssh = new Net::Telnet (-fhopen =&gt; $pty,
                                -prompt =&gt; $prompt,
                                -telnetmode =&gt; 0,
                                -output_record_separator =&gt; &quot;\r&quot;,
                                -cmd_remove_mode =&gt; 1);
        ## Wait for the password prompt and send password.
        $ssh-&gt;waitfor(-match =&gt; '/password: ?$/i',
                      -errmode =&gt; &quot;return&quot;)
            or die &quot;problem connecting to \&quot;$host\&quot;: &quot;, $ssh-&gt;lastline;
        $ssh-&gt;print($passwd);
        ## Wait for the shell prompt.
        (undef, $match) = $ssh-&gt;waitfor(-match =&gt; $ssh-&gt;prompt,
                                        -match =&gt; '/^Permission denied/m',
                                        -errmode =&gt; &quot;return&quot;)
            or return $ssh-&gt;error(&quot;login failed: expected shell prompt &quot;,
                                  &quot;doesn't match actual\n&quot;);
        return $ssh-&gt;error(&quot;login failed: bad login-name or password\n&quot;)
            if $match =~ /^Permission denied/m;
        ## Run commands on remote host.
        print $ssh-&gt;cmd(&quot;hostname&quot;);
        print $ssh-&gt;cmd(&quot;uptime&quot;);
        $ssh-&gt;close;
        exit;
    } # end main program
</pre>
<p>Some shells have a rather restrictive 255 character line limit. If you run into this problem, here is an example for sending lines longer than 254 as a sequence of shorter lines.</p>

<pre>    ## Main program.
    {
        my $host = &quot;changeme&quot;;
        my $user = &quot;changeme&quot;;
        my $passwd = &quot;changeme&quot;;
        my $prompt = '/changeme\$ $/';
        my $cmd = join(&quot;&quot;, &quot;echo &quot;,
                       &quot;11111111112222222222333333333344444444445555555555&quot;,
                       &quot;66666666667777777777888888888899999999990000000000&quot;,
                       &quot;11111111112222222222333333333344444444445555555555&quot;,
                       &quot;66666666667777777777888888888899999999990000000000&quot;,
                       &quot;11111111112222222222333333333344444444445555555555&quot;,
                       &quot;66666666667777777777888888888899999999990000000000&quot;);
        use Net::Telnet ();
        my $t = new Net::Telnet (-prompt =&gt; $prompt);
        $t-&gt;open($host);
        $t-&gt;login($user, $passwd);
        my @output = cmd_unixlong($t, $cmd);
        print @output;
        exit;
    } # end main program
    sub cmd_unixlong {
        my ($obj, $cmd) = @_;
        my ($line, $pos);
        my $max_tty_line = 254;
        ## Start a Bourne shell.
        $obj-&gt;cmd(-string =&gt; &quot;/usr/bin/env &quot; .
                  &quot;'PS1=&lt;xPROMPTx&gt; ' 'PS2=&lt;xPROMPTx&gt; ' /bin/sh -i&quot;,
                  -prompt =&gt; '/&lt;xPROMPTx&gt; $/')
            or return;
        ## Break-up the one large command line and send as shorter lines.
        $pos = 0;
        while (1) {
            $line = substr $cmd, $pos, $max_tty_line;
            $pos += length $line;
            last unless $pos &lt; length $cmd;
            ## Send the line with continuation char.
            $obj-&gt;cmd(-string =&gt; &quot;$line\\&quot;,
                      -prompt =&gt; '/&lt;xPROMPTx&gt; $/')
                or return;
        }
        ## Send the last line and return the output.
        $obj-&gt;cmd(&quot;$line ; exit&quot;);
    } # end sub cmd_unixlong
</pre> <h2>AUTHOR</h2>
<p>Jay Rogers &lt;jay@rgrs.com&gt;</p> <h2>CREDITS</h2>
<p>Dave Martin, Dave Cardosi</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997, 2000, 2002, 2013, 2021 by Jay Rogers. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
