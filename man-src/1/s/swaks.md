---

title: "swaks(1)"
name: "swaks"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swaks/"
description: "Swaks – Swiss Army Knife SMTP, the all-purpose SMTP transaction tester"
---

<p>Swaks – Swiss Army Knife SMTP, the all-purpose SMTP transaction tester</p> <h2>DESCRIPTION</h2>
<p>Swaks' primary design goal is to be a flexible, scriptable, transaction-oriented SMTP test tool. It handles SMTP features and extensions such as TLS, authentication, and pipelining; multiple version of the SMTP protocol including SMTP, ESMTP, and LMTP; and multiple transport methods including UNIX-domain sockets, internet-domain sockets, and pipes to spawned processes. Options can be specified in environment variables, configuration files, and the command line allowing maximum configurability and ease of use for operators and scripters.</p> <h2>QUICK START</h2>
<p>Deliver a standard test email to user@example.com on port 25 of test-server.example.net:</p>

<pre> swaks --to user@example.com --server test-server.example.net
</pre>
<p>Deliver a standard test email, requiring CRAM-MD5 authentication as user me@example.com. An &quot;X-Test&quot; header will be added to the email body. The authentication password will be prompted for if it cannot be obtained from your .netrc file.</p>

<pre> swaks --to user@example.com --from me@example.com --auth CRAM-MD5 --auth-user me@example.com --header-X-Test &quot;test email&quot;
</pre>
<p>Test a virus scanner using EICAR in an attachment. Don't show the message DATA part.:</p>

<pre> swaks -t user@example.com --attach - --server test-server.example.com --suppress-data &lt;/path/to/eicar.txt
</pre>
<p>Test a spam scanner using GTUBE in the body of an email, routed via the MX records for example.com:</p>

<pre> swaks --to user@example.com --body @/path/to/gtube/file
</pre>
<p>Deliver a standard test email to user@example.com using the LMTP protocol via a UNIX domain socket file</p>

<pre> swaks --to user@example.com --socket /var/lda.sock --protocol LMTP
</pre>
<p>Report all the recipients in a text file that are non-verifiable on a test server:</p>

<pre> for E in `cat /path/to/email/file`
 do
     swaks --to $E --server test-server.example.com --quit-after RCPT --hide-all
     [ $? -ne 0 ] &amp;&amp; echo $E
 done
</pre> <h2>TERMS AND CONVENTIONS</h2>
<p>This document tries to be consistent and specific in its use of the following terms to reduce confusion.</p>
<dl> 
<dt>Target</dt> 
<dd>The target of a transaction is the thing that Swaks connects to. This generic term is used throughout the documentation because most other terms improperly imply something about the transport being used.</dd> 
<dt>Transport</dt> 
<dd>The transport is the underlying method used to connect to the target.</dd> 
<dt>Transaction</dt> 
<dd>A transaction is the opening of a connection over a transport to a target and using a messaging protocol to attempt to deliver a message.</dd> 
<dt>Protocol</dt> 
<dd>The protocol is the application language used to communicate with the target. This document uses SMTP to speak generically of all three supported protocols unless it states that it is speaking of the specific 'SMTP' protocol and excluding the others.</dd> 
<dt>Message</dt> 
<dd>SMTP protocols exist to transfer messages, a set of bytes in an agreed-upon format that has a sender and a recipient.</dd> 
<dt>Envelope</dt> 
<dd>A message's envelope contains the &quot;true&quot; sender and receiver of a message. It can also be referred to as its components, envelope-sender and envelope-recipients. It is important to note that a messages envelope does not have to match its &quot;To:&quot; and &quot;From:&quot; headers.</dd> 
<dt>DATA</dt> 
<dd>The DATA portion of an SMTP transaction is the actual message that is being transported. It consists of both the message's headers and its body. DATA and body are sometimes used synonymously, but they are always two distinct things in this document.</dd> 
<dt>Headers</dt> 
<dd>A message's headers are defined as all the lines in the message's DATA section before the first blank line. They contain information about the email that will be displayed to the recipient such as &quot;To:&quot;, &quot;From:&quot;, &quot;Subject:&quot;, etc. In this document headers will always be written with a capitalized first letter and a trailing colon.</dd> 
<dt>Body</dt> 
<dd>A message's body is the portion of its DATA section following the first blank line.</dd> 
<dt>Option</dt> 
<dd>An option is a flag which changes Swaks' behavior. Always called an option regardless of how it is provided. For instance, &quot;--no-data-fixup&quot; is an option.</dd> 
<dt>Argument</dt> 
<dd>When an option takes addition data beside the option itself, that additional data is called an argument. In &quot;--quit-after &lt;stop-point&gt;'&quot;, &quot;&lt;stop-point&gt;&quot; is the argument to the &quot;--quit-after&quot; option.</dd> 
<dt>&lt;literal-string&gt;</dt> 
<dd>When used in the definition of an option, text that is inside of angle brackets (&quot;&lt;&gt;&quot;) indicates a descriptive label for a value that the user should provide. For instance, &quot;--quit-after &lt;stop-point&gt;&quot; indicates that &quot;&lt;stop-point&gt;&quot; should be replaced with a valid stop-point value.</dd> 
<dt>[&lt;optional-value&gt;]</dt> 
<dd>When used in the definition of an option, text inside of square brackets ([]) indicates that the value is optional and can be omitted. For instance, &quot;--to [&lt;recipient&gt;]&quot; indicates that the &quot;--to&quot; option can be used with or without a specified &quot;&lt;recipient&gt;&quot;.</dd>
</dl> <h2>OPTION PROCESSING</h2>
<p>To prevent potential confusion in this document a flag to Swaks is always referred to as an &quot;option&quot;. If the option takes additional data, that additional data is referred to as an argument to the option. For example, &quot;--from fred@example.com&quot; might be provided to Swaks on the command line, with &quot;--from&quot; being the option and &quot;fred@example.com&quot; being &quot;--from&quot;'s argument.</p>
<p>Options and arguments are the only way to provide information to Swaks. If Swaks finds data during option processing that is neither an option nor an option's argument, it will error and exit. For instance, if &quot;--no-data-fixup 1&quot; were found on the command line, this would result in an error because &quot;--no-data-fixup&quot; does not take an argument and therefore Swaks would not know what to do with 1.</p>
<p>Options can be given to Swaks in three ways. They can be specified in a configuration file, in environment variables, and on the command line. Depending on the specific option and whether an argument is given to it, Swaks may prompt the user for the argument.</p>
<p>When Swaks evaluates its options, it first looks for a configuration file (either in a default location or specified with &quot;--config&quot;). Then it evaluates any options in environment variables. Finally, it evaluates command line options. At each round of processing, any options set earlier will be overridden. Additionally, any option can be prefixed with &quot;no-&quot; to cause Swaks to forget that the variable had previously been set (either in an earlier round, or earlier in the same round). This capability is necessary because many options treat defined-but-no-argument differently than not-defined.</p>
<p>As a general rule, if the same option is given multiple time, the last time it is given is the one that will be used. This applies to both intra-method (if &quot;--from user1@example.com --from user2@example.com&quot; is given, &quot;user2@example.com&quot; will be used) and inter-method (if &quot;from user1@example.com&quot; is given in a config file and &quot;--from user2@example.com&quot; is given on the command line, &quot;user2@example.com&quot; will be used)</p>
<p>Each option definition ends with a parenthetical synopsis of how the option behaves. The following codes can be used</p>
<dl> 
<dt>Arg-None, Arg-Optional, Arg-Required</dt> 
<dd>These three codes are mutually exclusive and describe whether or not the option takes an argument. Note that this does not necessarily describe whether the argument is required to be specified directly, but rather whether an argument is required eventually. For instance, &quot;--to&quot; is labeled as Arg-Required, but it is legal to specify &quot;--to&quot; on the command line without an argument. This is because Swaks can prompt for the required argument if it is not directly provided.</dd> 
<dt>From-Prompt</dt> 
<dd>An option labeled with From-Prompt will prompt the user interactively for the argument if none is provided.</dd> 
<dt>From-File</dt> 
<dd>An option labeled with From-File will handle arguments as files in certain situations. <p>If the initial argument is &quot;-&quot;, the final argument is the contents of &quot;STDIN&quot;. Multiple options can all specify &quot;STDIN&quot;, but the same content will be used for each of them.</p> <p>If the initial argument is prefixed with &quot;@&quot;, the argument will be treated as a path to a file. The file will be opened and the contents will be used as the final argument. If the contents of the file can't be read, Swaks will exit. To specify a literal string value starting with an &quot;@&quot;, use two &quot;@&quot; symbols. The first will be stripped. It is not possible to include an unqualified file which starts with an &quot;@&quot; sign (like &quot;--attach @file.txt&quot; or &quot;--attach @@file.txt&quot;), but if you include a path to the file which splits up the two &quot;@&quot; signs, that will work (eg &quot;--attach @./@file.txt&quot; will include the contents of the file @file.txt).</p> </dd> 
<dt>Sensitive</dt> 
<dd>If an option marked Sensitive attempts to prompt the user for an argument and the &quot;--protect-prompt&quot; option is set, Swaks will attempt to mask the user input from being echoed on the terminal. Swaks tries to mask the input in several ways, but if none of them work program flow will continue with unmasked input.</dd> 
<dt>Deprecated</dt> 
<dd>An option labeled Deprecated has been officially deprecated and will be removed in a future release. See the &quot;DEPRECATIONS&quot; section of this documentation for details about the deprecations.</dd>
</dl>
<p>The exact mechanism and format for using each of the types is listed below.</p>
<dl> 
<dt>CONFIGURATION FILES</dt> 
<dd>A configuration file can be used to set commonly-used or abnormally verbose options. By default, Swaks looks in order for <i>$SWAKS_HOME</i><i>/.swaksrc</i>, <i></i><i>$HOME</i><i>/.swaksrc</i>, and <i></i><i>$LOGDIR</i><i>/.swaksrc</i>. If one of those is found to exist (and &quot;--config&quot; has not been used) that file is used as the configuration file. <p>Additionally, a configuration file in a non-default location can be specified using &quot;--config&quot;. If this is set and not given an argument Swaks will not use any configuration file, including any default file. If &quot;--config&quot; points to a readable file, it is used as the configuration file, overriding any default that may exist. If it points to a non-readable file an error will be shown and Swaks will exit.</p> <p>A set of &quot;portable&quot; defaults can also be created by adding options to the end of the Swaks program file. As distributed, the last line of Swaks should be &quot;__END__&quot;. Any lines added after &quot;__END__&quot; will be treated as the contents of a configuration file. This allows a set of user preferences to be automatically copied from server to server in a single file.</p> <p>If configuration files have not been explicitly turned off, the &quot;__END__&quot; config is always read. Only one other configuration file will ever be used per single invocation of Swaks, even if multiple configuration files are specified. If the &quot;__END__&quot; config and another config are to be read, the &quot;__END__&quot; config will be processed first. Specifying the &quot;--config&quot; option with no argument turns off the processing of both the &quot;__END__&quot; config and any actual config files.</p> <p>In a configuration file lines beginning with a hash (&quot;#&quot;) are ignored. All other lines are assumed to be an option to Swaks, with the leading dash or dashes optional. Everything after an option line's first space is assumed to be the option's argument and is not shell processed. Therefore, quoting is usually unneeded and will be included literally in the argument.</p> <p>There is a subtle difference between providing an option with no argument and providing an option with an empty argument. If an option line does not have a space, the entire line is treated as an option and there is no argument. If the line ends in a single space, it will be processed as an option with an empty argument. So, &quot;apt&quot; will be treated as &quot;--apt&quot;, but &quot;apt &quot; will be treated as &quot;--apt ''&quot;.</p> <p>Here is an example of the contents of a configuration file:</p>  <pre>    # always use this sender, no matter server or logged in user
    --from fred@example.com
    # I prefer my test emails have a pretty from header.  Note
    # the lack of dashes on option and lack of quotes around
    # entire argument.
    h-From: &quot;Fred Example&quot; &lt;fred@example.com&gt;
    </pre> <p>Options specific to configuration file:</p> </dd>
</dl> <dl> 
<dt>--config [&lt;config-file&gt;]</dt> 
<dd>This option provides a path to a specific configuration file to be used. If specified with no argument, no automatically-found configuration file (via $HOME, etc, or &quot;__END__&quot;) will be processed. If the argument is a valid file, that file will be used as the configuration file (after &quot;__END__&quot; config). If argument is not a valid, readable file, Swaks will error and exit. This option can be specified multiple times, but only the first time it is specified (in environment variable and the command line search order) will be used. (Arg-Optional)</dd>
</dl> 
<dl> 
<dt>CONFIGURATION ENVIRONMENT VARIABLES</dt> 
<dd>Options can be supplied via environment variables. The variables are in the form $SWAKS_OPT_name, where &quot;name&quot; is the name of the option that would be specified on the command line. Because dashes aren't allowed in environment variable names in most UNIX-ish shells, no leading dashes should be used and any dashes inside the option's name should be replaced with underscores. The following would create the same options shown in the configuration file example:  <pre>    $ SWAKS_OPT_from='fred@example.com'
    $ SWAKS_OPT_h_From='&quot;Fred Example&quot; &lt;fred@example.com&gt;'
    </pre> <p>Setting a variable to an empty value is the same as specifying it on the command line with no argument. For instance, setting &lt;SWAKS_OPT_server=&quot;&quot;&gt; would cause Swaks to prompt the user for the server to which to connect at each invocation. On Windows, it is not possible to set empty environment variables. The behavior can be simulated by setting the environment variable to &quot;&lt;&gt;&quot; instead. Additionally, embedding the header name in the header option via environment variable is not allowed on Windows (eg &quot;SWAKS_OPT_header_Foo=bar&quot; will result in an error, but &quot;SWAKS_OPT_header=&quot;Foo: bar&quot;&quot; will work.)</p> <p>Because there is no inherent order in options provided by setting environment variables, the options are sorted before being processed. This is not a great solution, but it at least defines the behavior, which would be otherwise undefined. As an example, if both $SWAKS_OPT_from and $SWAKS_OPT_f were set, the value from $SWAKS_OPT_from would be used, because it sorts after $SWAKS_OPT_f. Also as a result of not having an inherent order in environment processing, unsetting options with the &quot;no-&quot; prefix is unreliable. It works if the option being turned off sorts before &quot;no-&quot;, but fails if it sorts after. Because &quot;no-&quot; is primarily meant to operate between config types (for instance, unsetting from the command line an option that was set in a config file), this is not likely to be a problem.</p> <p>In addition to setting the equivalent of command line options, $SWAKS_HOME can be set to a directory containing the default <i>.swaksrc</i> to be used.</p> </dd> 
<dt>COMMAND LINE OPTIONS</dt> 
<dd>The final method of supplying options to Swaks is via the command line. The options behave in a manner consistent with most UNIX-ish command line programs. Many options have both a short and long form (for instance &quot;-s&quot; and &quot;--server&quot;). By convention short options are specified with a single dash and long options are specified with a double-dash. This is only a convention and either prefix will work with either type. <p>The following demonstrates the example shown in the configuration file and environment variable sections:</p>  <pre>    $ swaks --from fred@example.com --h-From: '&quot;Fred Example&quot; &lt;fred@example.com&gt;'
    </pre> </dd>
</dl> <h2>TRANSPORTS</h2>
<p>Swaks can connect to a target via UNIX pipes (&quot;pipes&quot;), UNIX domain sockets (&quot;UNIX sockets&quot;), or internet domain sockets (&quot;network sockets&quot;). Connecting via network sockets is the default behavior. Because of the singular nature of the transport used, each set of options in the following section is mutually exclusive. Specifying more than one of &quot;--server&quot;, &quot;--pipe&quot;, or &quot;--socket&quot; will result in an error. Mixing other options between transport types will only result in the irrelevant options being ignored. Below is a brief description of each type of transport and the options that are specific to that transport type.</p>
<dl> 
<dt>NETWORK SOCKETS</dt> 
<dd>This transport attempts to deliver a message via TCP/IP, the standard method for delivering SMTP. This is the default transport for Swaks. If none of &quot;--server&quot;, &quot;--pipe&quot;, or &quot;--socket&quot; are given then this transport is used and the target server is determined from the recipient's domain (see &quot;--server&quot; below for more details). <p>This transport requires the IO::Socket::IP module for both IPv4 and IPv6 sockets. If this module is not loadable, Swaks will attempt to use the IO::Socket library for IPv4 and IO::Socket::INET6 for IPv6 support. Attempting to use this transport with none of those libraries available will result in an error and program termination.</p> <p>The fall back to IO::Socket and IO::Socket::INET6 is deprecated and will be removed in a future release. See DEPRECATIONS below</p> </dd>
</dl> <dl> 
<dt>-s, --server [&lt;target-server&gt;[:&lt;port&gt;]]</dt> 
<dd>Explicitly tell Swaks to use network sockets and specify the hostname or IP address to which to connect, or prompt if no argument is given. If this option is not given and no other transport option is given, the target mail server is determined from the appropriate DNS records for the domain of the recipient email address using the Net::DNS module. If Net::DNS is not available Swaks will attempt to connect to localhost to deliver. The target port can optionally be set here. Supported formats for this include SERVER:PORT (supporting names and IPv4 addresses); [SERVER]:PORT and SERVER/PORT (supporting names, IPv4 and IPv6 addresses). A port set via this option will only be used if the &quot;--port&quot; option is not used. See also &quot;--copy-routing&quot;. (Arg-Required, From-Prompt)</dd> 
<dt>-p, --port [&lt;port&gt;]</dt> 
<dd>Specify which TCP port on the target is to be used, or prompt if no argument is listed. The argument can be a service name (as retrieved by <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3)) or a port number. The default port is smtp/25 unless influenced by the &quot;--protocol&quot; or &quot;--tls-on-connect&quot; options. (Arg-Required, From-Prompt)</dd> 
<dt>-li, --local-interface [&lt;local-interface&gt;[:&lt;port&gt;]]</dt> 
<dd>Use argument as the local interface for the outgoing SMTP connection, or prompt user if no argument given. Argument can be an IP address or a hostname. Default action is to let the operating system choose the local interface. See &quot;--server&quot; for additional comments on :&lt;port&gt; format. A port set via this option will only be used if the &quot;--port&quot; option is not used. (Arg-Required, From-Prompt)</dd> 
<dt>-lp, --local-port, --lport [&lt;port&gt;]</dt> 
<dd>Specify the outgoing port from which to originate the transaction. The argument can be a service name (as retrieved by <b><a href="/docs/linux/man/3-getservbyname/">getservbyname</a></b>(3)) or a port number. If this option is not specified the system will pick an ephemeral port. Note that regular users cannot specify some ports. (Arg-Required, From-Prompt)</dd> 
<dt>--copy-routing &lt;domain&gt;</dt> 
<dd>The argument is interpreted as the domain part of an email address and it is used to find the target server using the same logic that would be used to look up the target server for a recipient email address. See &quot;--to&quot; option for more details on how the target is determined from the email domain. (Arg-Required)</dd> 
<dt>-4, -6</dt> 
<dd>Force IPv4 or IPv6. (Arg-None)</dd>
</dl> 
<dl> 
<dt>UNIX SOCKETS</dt> 
<dd>This transport method attempts to deliver messages via a UNIX-domain socket file. This is useful for testing MTA/MDAs that listen on socket files (for instance, testing LMTP delivery to Cyrus). This transport requires the IO::Socket::UNIX module which is part of the standard Perl distribution. If this module is not loadable, attempting to use this transport will result in an error and program termination.</dd>
</dl> <dl> 
<dt>--socket [&lt;socket-file&gt;]</dt> 
<dd>This option takes as its argument a UNIX-domain socket file. If Swaks is unable to open this socket it will display an error and exit. (Arg-Required, From-Prompt)</dd>
</dl> 
<dl> 
<dt>PIPES</dt> 
<dd>This transport attempts to spawn a process and communicate with it via pipes. The spawned program must be prepared to behave as a mail server over &quot;STDIN&quot;/&quot;STDOUT&quot;. Any MTA designed to operate from inet/xinet should support this. In addition, some MTAs provide testing modes that can be communicated with via &quot;STDIN&quot;/&quot;STDOUT&quot;. This transport can be used to automate that testing. For example, if you implemented DNSBL checking with Exim and you wanted to make sure it was working, you could run &quot;swaks --pipe &quot;exim -bh 127.0.0.2&quot;&quot;. Ideally, the process you are talking to should behave exactly like an SMTP server on &quot;STDIN&quot; and &quot;STDOUT&quot;. Any debugging should be sent to &quot;STDERR&quot;, which will be directed to your terminal. In practice, Swaks can generally handle some debug on the child's &quot;STDOUT&quot;, but there are no guarantees on how much it can handle. <p>This transport requires the IPC::Open2 module which is part of the standard Perl distribution. If this module is not loadable, attempting to use this transport will result in an error and program termination.</p> </dd>
</dl> <dl> 
<dt>--pipe [&lt;command-and-arguments&gt;]</dt> 
<dd>Provide a process name and arguments to the process. Swaks will attempt to spawn the process and communicate with it via pipes. If the argument is not an executable Swaks will display an error and exit. (Arg-Required, From-Prompt)</dd>
</dl>  <h2>PROTOCOL OPTIONS</h2>
<p>These options are related to the protocol layer.</p>
<dl> 
<dt>-t, --to [&lt;email-address&gt;[,&lt;email-address&gt;[,...]]]</dt> 
 
<dt>--cc [&lt;email-address&gt;[,&lt;email-address&gt;[,...]]]</dt> 
 
<dt>--bcc [&lt;email-address&gt;[,&lt;email-address&gt;[,...]]]</dt> 
<dd>These options all tell Swaks to use the argument(s) as the envelope-recipient for the email. There are subtle differences between these three options, detailed below. If any option is specified but with no arguments, Swaks will prompt the user for an argument. <p>&quot;--to&quot; is special in that it is the only option required by Swaks. There is no default value for this option. If no recipients are provided via any means, user will be prompted to provide one interactively. The only exception to this is if a &quot;--quit-after&quot; value is provided which will cause the SMTP transaction to be terminated before the recipient is needed. If multiple recipients are provided and the recipient domain is needed to determine routing, the domain of the last recipient in the &quot;--to&quot; argument list is used.</p> <p>The primary distinction between these options is how their arguments are treated when generating the DATA portion of the email. They each have their own replacement tokens (&quot;%TO_ADDRESS%&quot;, &quot;%CC_ADDRESS%&quot;, and &quot;%BCC_ADDRESS%&quot; respectively) which can be used by anyone crafting a custom DATA. In Swaks' default message, &quot;%TO_ADDRESS%&quot; will be used for the To: header and, if it is populated, &quot;%CC_HEADER%&quot; will be used for a Cc: header. &quot;%BCC_ADDRESS%&quot; is not used in the default DATA. (Arg-Required, From-Prompt)</p> </dd> 
<dt>-f, --from [&lt;email-address&gt;]</dt> 
<dd>Use argument as envelope-sender for email, or prompt user if no argument specified. The string &quot;&lt;&gt;&quot; can be supplied to mean the null sender. If user does not specify a sender address a default value is used. The domain-part of the default sender is a best guess at the fully-qualified domain name of the local host. The method of determining the local-part varies. If the $LOGNAME environment variable is set, it will be used as the local-part. Otherwise the value from Win32::LoginName() will be used on Windows and <b><a href="/docs/linux/man/3-getpwuid/">getpwuid</a></b>(3) on UNIX-ish platforms. See also &quot;--force-getpwuid&quot;. If Swaks cannot determine a local hostname and the sender address is needed for the transaction, Swaks will error and exit. In this case, a valid string must be provided via this option. (Arg-Required, From-Prompt)</dd> 
<dt>--ehlo, --lhlo, -h, --helo [&lt;helo-string&gt;]</dt> 
<dd>String to use as argument to HELO/EHLO/LHLO command, or prompt user if no argument is specified. If this option is not used a best guess at the fully-qualified domain name of the local host is used. If Swaks cannot determine a local hostname and the helo string is needed for the transaction, Swaks will error and exit. In this case, a valid string must be provided via this option. (Arg-Required, From-Prompt)</dd> 
<dt>-q, --quit, --quit-after &lt;stop-point&gt;</dt> 
<dd>Point at which the transaction should be stopped. When the requested stopping point is reached in the transaction, and provided that Swaks has not errored out prior to reaching it, Swaks will send &quot;QUIT&quot; and attempt to close the connection cleanly. These are the valid arguments and notes about their meaning. (Arg-Required)</dd>
</dl> <dl> 
<dt>PROXY</dt> 
<dd>Quit after the server sends a response to a PROXY request. Note that if there is not an error negotiating proxy, this will be synonymous with CONNECT.</dd> 
<dt>CONNECT, BANNER</dt> 
<dd>Terminate the session after receiving the greeting banner from the target.</dd> 
<dt>FIRST-HELO, FIRST-EHLO, FIRST-LHLO</dt> 
<dd>In a STARTTLS (but not tls-on-connect) session, terminate the transaction after the first of two HELOs. In a non-STARTTLS transaction, behaves the same as HELO (see below).</dd> 
<dt>XCLIENT</dt> 
<dd>Quit after XCLIENT is negotiation. This always quits after the point where XCLIENT would have been negotiated, regardless of whether it was attempted.</dd> 
<dt>XCLIENT-HELO</dt> 
<dd>Quit after the HELO that XCLIENT negotiation triggers. This differs from HELO and FIRST-HELO because XCLIENT negotiation can happen at multiple points in the SMTP transaction and it is impossible to specifically refer to the XCLIENT-triggered HELO using the HELO or FIRST-HELO stop-points. This always quits after the point where the XCLIENT-triggered HELO would have occurred, regardless of whether it was attempted.</dd> 
<dt>STARTTLS, TLS</dt> 
<dd>Quit the transaction immediately following TLS negotiation. Note that this happens in different places depending on whether STARTTLS or tls-on-connect are used. This always quits after the point where TLS would have been negotiated, regardless of whether it was attempted.</dd> 
<dt>HELO, EHLO, LHLO</dt> 
<dd>In a STARTTLS or XCLIENT session, quit after the second HELO. Otherwise quit after the first and only HELO.</dd> 
<dt>AUTH</dt> 
<dd>Quit after authentication. This always quits after the point where authentication would have been negotiated, regardless of whether it was attempted.</dd> 
<dt>MAIL, FROM</dt> 
<dd>Quit after MAIL FROM: is sent.</dd> 
<dt>RCPT, TO</dt> 
<dd>Quit after RCPT TO: is sent.</dd>
</dl> 
<dl> 
<dt>--da, --drop-after &lt;stop-point&gt;</dt> 
<dd>The option is similar to &quot;--quit-after&quot;, but instead of trying to cleanly shut down the session it simply terminates the session. This option accepts the same stop-points as &quot;--quit-after&quot; and additionally accepts DATA and DOT, detailed below. (Arg-Required)</dd>
</dl> <dl> 
<dt>DATA</dt> 
<dd>Drop the connection after DATA is sent by server.</dd> 
<dt>DOT</dt> 
<dd>Drop the connection after the final '.' of the message is sent by server.</dd>
</dl> 
<dl> 
<dt>--das, --drop-after-send &lt;stop-point&gt;</dt> 
<dd>This option is similar to &quot;--drop-after&quot;, but instead of dropping the connection after reading a response to the stop-point, it drops the connection immediately after sending stop-point. It accepts the same stop-points as &quot;--drop-after&quot;. If the stop-point is for an optional part of the transaction which is not actually sent (for instance STARTTLS or AUTH), this option will behave identically to &quot;--drop-after&quot;. See below for specific details. (Arg-Required)</dd>
</dl> <dl> 
<dt>CONNECT</dt> 
<dd>Connect to the server and then drops the connection before receiving the server's banner.</dd> 
<dt>STARTTLS, TLS</dt> 
<dd>Behaves identically to &quot;--drop-after&quot;.</dd> 
<dt>HELO, EHLO, LHLO</dt> 
<dd>Doesn't necessarily work as expected. If it appears to read the HELO response incorrectly, use FIRST-HELO instead.</dd>
</dl> 
<dl> 
<dt>--timeout [&lt;time&gt;]</dt> 
<dd>Use argument as the SMTP transaction timeout, or prompt user if no argument given. Argument can either be a pure digit, which will be interpreted as seconds, or can have a specifier s, m, or h (5s = 5 seconds, 3m = 180 seconds, 1h = 3600 seconds). As a special case, 0 means don't timeout the transactions. Default value is 30s. (Arg-Required, From-Prompt)</dd> 
<dt>--protocol &lt;protocol&gt;</dt> 
<dd>Specify which protocol to use in the transaction. Valid options are shown in the table below. Currently the 'core' protocols are SMTP, ESMTP, and LMTP. By using variations of these protocol types one can tersely specify default ports, whether authentication should be attempted, and the type of TLS connection that should be attempted. The default protocol is ESMTP. The following table demonstrates the available arguments to &quot;--protocol&quot; and the options each sets as a side effect. (Arg-Required)</dd>
</dl> <dl> 
<dt>SMTP</dt> 
<dd>HELO, &quot;-p 25&quot;</dd> 
<dt>SSMTP</dt> 
<dd>EHLO-&gt;HELO, &quot;-tlsc -p 465&quot;</dd> 
<dt>SSMTPA</dt> 
<dd>EHLO-&gt;HELO, &quot;-a -tlsc -p 465&quot;</dd> 
<dt>SMTPS</dt> 
<dd>HELO, &quot;-tlsc -p 465&quot;</dd> 
<dt>ESMTP</dt> 
<dd>EHLO-&gt;HELO, &quot;-p 25&quot;</dd> 
<dt>ESMTPA</dt> 
<dd>EHLO-&gt;HELO, &quot;-a -p 25&quot;</dd> 
<dt>ESMTPS</dt> 
<dd>EHLO-&gt;HELO, &quot;-tls -p 25&quot;</dd> 
<dt>ESMTPSA</dt> 
<dd>EHLO-&gt;HELO, &quot;-a -tls -p 25&quot;</dd> 
<dt>LMTP</dt> 
<dd>LHLO, &quot;-p 24&quot;</dd> 
<dt>LMTPA</dt> 
<dd>LHLO, &quot;-a -p 24&quot;</dd> 
<dt>LMTPS</dt> 
<dd>LHLO, &quot;-tls -p 24&quot;</dd> 
<dt>LMTPSA</dt> 
<dd>LHLO, &quot;-a -tls -p 24&quot;</dd>
</dl> 
<dl> 
<dt>--pipeline</dt> 
<dd>If the remote server supports it, attempt SMTP PIPELINING (RFC 2920). (Arg-None)</dd> 
<dt>--prdr</dt> 
<dd>If the server supports it, attempt Per-Recipient Data Response (PRDR) (&lt;https://tools.ietf.org/html/draft-hall-prdr-00.txt&gt;). PRDR is not yet standardized, but MTAs have begun implementing the proposal. (Arg-None)</dd> 
<dt>--force-getpwuid</dt> 
<dd>Tell Swaks to use the system-default method of determining the current user's username for the default sender local-part instead of trying $LOGNAME first. Despite the UNIX-ish-specific option name, this option also works on Windows. (Arg-None)</dd>
</dl> <h2>TLS / ENCRYPTION</h2>
<p>These are options related to encrypting the transaction. These have been tested and confirmed to work with all three transport methods. The Net::SSLeay module is used to perform encryption when it is requested. If this module is not loadable Swaks will either ignore the TLS request or error out, depending on whether the request was optional. STARTTLS is defined as an extension in the ESMTP protocol and will be unavailable if &quot;--protocol&quot; is set to a variation of plain SMTP. Because it is not defined in the protocol itself, &quot;--tls-on-connect&quot; is available for any protocol type if the target supports it.</p>
<p>A local certificate is not required for a TLS connection to be negotiated. However, some servers use client certificate checking to verify that the client is allowed to connect. Swaks can be told to use a specific local certificate using the &quot;--tls-cert&quot; and &quot;--tls-key&quot; options, and optionally to use a certificate chain using the &quot;--tls-chain&quot; option.</p>
<dl> 
<dt>-tls</dt> 
<dd>Require connection to use STARTTLS. Exit if TLS not available for any reason (not advertised, negotiations failed, etc). (Arg-None)</dd> 
<dt>-tlso, --tls-optional</dt> 
<dd>Attempt to use STARTTLS if available, continue with normal transaction if TLS was unable to be negotiated for any reason. Note that this is a semi-useless option as currently implemented because after a negotiation failure the state of the connection is unknown. In some cases, like a version mismatch, the connection should be left as plaintext. In others, like a verification failure, the server-side may think that it should continue speaking TLS while the client thinks it is plaintext. There may be an attempt to add more granular state detection in the future, but for now just be aware that odd things may happen with this option if the TLS negotiation is attempted and fails. (Arg-None)</dd> 
<dt>-tlsos, --tls-optional-strict</dt> 
<dd>Attempt to use STARTTLS if available. Proceed with transaction if TLS is negotiated successfully or STARTTLS not advertised. If STARTTLS is advertised but TLS negotiations fail, treat as an error and abort transaction. Due to the caveat noted above, this is a much saner option than &quot;--tls-optional&quot;. (Arg-None)</dd> 
<dt>-tlsc, --tls-on-connect</dt> 
<dd>Initiate a TLS connection immediately on connection. Following common convention, if this option is specified the default port changes from 25 to 465, though this can still be overridden with the --port option. (Arg-None)</dd> 
<dt>-tlsp, --tls-protocol &lt;tls-version-specification&gt;</dt> 
<dd>Specify which protocols to use (or not use) when negotiating TLS. At the time of this writing, the available protocols are sslv2, sslv3, tlsv1, tlsv1_1, tlsv1_2, and tlsv1_3. The availability of these protocols is dependent on your underlying OpenSSL library, so not all of these may be available. The list of available protocols is shown in the output of &quot;--dump&quot; (assuming TLS is available at all). <p>The specification string is a comma-delimited list of protocols that can be used or not used. For instance 'tlsv1,tlsv1_1' will only succeed if one of those two protocols is available on both the client and the server. Conversely, 'no_sslv2,no_sslv3' will attempt to negotiate any protocol except sslv2 and sslv3. The two forms of specification cannot be mixed. (Arg-Required)</p> </dd> 
<dt>--tls-cipher &lt;cipher-string&gt;</dt> 
<dd>The argument to this option is passed to the underlying OpenSSL library to set the list of acceptable ciphers to the be used for the connection. The format of this string is opaque to Swaks and is defined in &lt;https://www.openssl.org/docs/manmaster/man1/openssl-ciphers.html#CIPHER-LIST-FORMAT&gt;. A brief example would be &quot;--tls-cipher '3DES:+RSA'&quot;. (Arg-Required)</dd> 
<dt>--tls-verify</dt> 
<dd>Tell Swaks to attempt to verify the server's certificate. This option is identical to specifying both the &quot;--tls-verify-ca&quot; and &quot;--tls-verify-host&quot; options. See those options for detailed descriptions of how to fine-tune each type of verification. <p>By default, TLS verification is not required. If TLS verification is required by &quot;--tls-verify&quot;, &quot;--tls-verify-ca&quot;, or &quot;--tls-verify-host&quot; and the requested type of verification fails, TLS negotiation will not succeed. (Arg-None)</p> </dd> 
<dt>--tls-verify-ca</dt> 
<dd>Require that the server's certificate be signed by a known certificate authority and not be expired. By default the list of known CAs will be whatever is available via the client Swaks is running on. To provide a custom CA, see &quot;--tls-ca-path&quot;. (Arg-None)</dd> 
<dt>--tls-verify-host</dt> 
<dd>Require that the target of the current connection be listed in the server certificate's Subject Alternative Name (SAN) or Subject CommonName (CN). <p>The target that Swaks uses for verification will vary. It can be a hostname, either provided directly via the &quot;--server&quot; option or looked up via MX records. In this case, verification performs as expected. If the target is an IP, the IP will be looked up in the certificate, which is possible but unusual. If the transport is &quot;--pipe&quot; or &quot;--socket&quot;, there will not be a meaningful target to verify in the certificate and verification will fail. In this situation it's better to use only &quot;--tls-verify-ca&quot; or to override the target used for verification with the &quot;--tls-verify-target&quot; option. (Arg-None)</p> </dd> 
<dt>--tls-verify-target &lt;verification-string&gt;</dt> 
<dd>When set, the argument to this option will be used as the host to be verified for &quot;--tls-verify-host&quot;. This is necessary when using &quot;--tls-verify-host&quot; with either the &quot;--pipe&quot; or &quot;--socket&quot; transports, which do not have a verifiable target by default. It can also be used to override the default target lookup when using the &quot;--server&quot; transport. For instance, it can be used to verify that the certificate of a server explicitly connect to via IP contains a specific certificate. (Arg-Required)</dd> 
<dt>--tls-ca-path &lt;ca-location&gt;</dt> 
<dd>Specify an alternate location for CA information for verifying server certificates. The argument can point to a file or directory. The default behavior is to use the underlying OpenSSL library's default information. (Arg-Required)</dd> 
<dt>--tls-cert &lt;cert-file&gt;</dt> 
<dd>Provide a path to a file containing the local certificate Swaks should use if TLS is negotiated. If a certificate chain needs to be provided, it can be provided via this file or via a separate file with &quot;--tls-chain&quot;. The file path argument is required. As currently implemented the certificate in the file must be in PEM format. Contact the author if there's a compelling need for ASN1. If this option is set, &quot;--tls-key&quot; is also required. (Arg-Required)</dd> 
<dt>--tls-key &lt;key-file&gt;</dt> 
<dd>Provide a path to a file containing the local private key Swaks should use if TLS is negotiated. The file path argument is required. As currently implemented the certificate in the file must be in PEM format. Contact the author if there's a compelling need for ASN1. If this option is set, &quot;--tls-cert&quot; is also required. (Arg-Required)</dd> 
<dt>--tls-chain &lt;chain-file&gt;</dt> 
<dd>Provide a path to a file containing the local certificate chain Swaks should use if TLS is negotiated. The file path argument is required. As currently implemented the certificate in the file must be in PEM format. Contact the author if there's a compelling need for ASN1. If this option is set, &quot;--tls-cert&quot; and &quot;--tls-key&quot; are also required. (Arg-Required)</dd> 
<dt>--tls-get-peer-cert [&lt;output-file&gt;]</dt> 
<dd>Get a copy of the TLS peer's certificate. If no argument is given, it will be displayed to &quot;STDOUT&quot;. If an argument is given it is assumed to be a filesystem path specifying where the certificate should be written. The saved certificate can then be examined using standard tools such as the openssl command. If a file is specified its contents will be overwritten. This option will only ever return one certificate. In order to get every certificate sent by the server, see &quot;--tls-get-peer-chain&quot;. (Arg-Optional)</dd> 
<dt>--tls-get-peer-chain [&lt;output-file&gt;]</dt> 
<dd>Get a copy of the TLS certificate chain sent by the server. If no argument is given, it will be displayed to &quot;STDOUT&quot;. If an argument is given it is assumed to be a filesystem path specifying where the certificate should be written. The saved chain can then be examined using standard tools such as the openssl command. If a file is specified its contents will be overwritten. See also &quot;--tls-get-peer-cert&quot;. (Arg-Optional)</dd> 
<dt>--tls-sni &lt;sni-string&gt;</dt> 
<dd>Specify the Server Name Indication field to send when the TLS connection is initiated. (Arg-Required)</dd>
</dl> <h2>AUTHENTICATION</h2>
<p>Swaks will attempt to authenticate to the target mail server if instructed to do so. This section details available authentication types, requirements, options and their interactions, and other fine points in authentication usage. Because authentication is defined as an extension in the ESMTP protocol it will be unavailable if &quot;--protocol&quot; is set to a variation of SMTP.</p>
<p>All authentication methods require base64 encoding. If the MIME::Base64 Perl module is loadable Swaks attempts to use it to perform these encodings. If MIME::Base64 is not available Swaks will use its own onboard base64 routines. These are slower than the MIME::Base64 routines and less reviewed, though they have been tested thoroughly. Using the MIME::Base64 module is encouraged.</p>
<p>If authentication is required (see options below for when it is and isn't required) and the requirements aren't met for the authentication type available, Swaks displays an error and exits. Two ways this can happen include forcing Swaks to use a specific authentication type that Swaks can't use due to missing requirements, or allowing Swaks to use any authentication type, but the server only advertises types Swaks can't support. In the former case Swaks errors out at option processing time since it knows up front it won't be able to authenticate. In the latter case Swaks will error out at the authentication stage of the SMTP transaction since Swaks will not be aware that it will not be able to authenticate until that point.</p>
<p>Following are the supported authentication types including any individual notes and requirements.</p>
<p>The following options affect Swaks' use of authentication. These options are all inter-related. For instance, specifying &quot;--auth-user&quot; implies &quot;--auth&quot; and &quot;--auth-password&quot;. Specifying &quot;--auth-optional&quot; implies &quot;--auth-user&quot; and &quot;--auth-password&quot;, etc.</p>
<dl> 
<dt>-a, --auth [&lt;auth-type&gt;[,&lt;auth-type&gt;[,...]]]</dt> 
<dd>Require Swaks to authenticate. If no argument is given, any supported auth-types advertised by the server are tried until one succeeds or all fail. If one or more auth-types are specified as an argument, each that the server also supports is tried in order until one succeeds or all fail. This option requires Swaks to authenticate, so if no common auth-types are found or no credentials succeed, Swaks displays an error and exits. (Arg-Optional) <p>The following tables lists the valid auth-types</p> </dd>
</dl> <dl> 
<dt>LOGIN, PLAIN</dt> 
<dd>These basic authentication types are fully supported and tested and have no additional requirements</dd> 
<dt>CRAM-MD5</dt> 
<dd>The CRAM-MD5 authenticator requires the Digest::MD5 module. It is fully tested and believed to work against any server that implements it.</dd> 
<dt>DIGEST-MD5</dt> 
<dd>The DIGEST-MD5 authenticator (RFC2831) requires the Authen::SASL module. Version 20100211.0 and earlier used Authen::DigestMD5 which had some protocol level errors which prevented it from working with some servers. Authen::SASL's DIGEST-MD5 handling is much more robust. <p>The DIGEST-MD5 implementation in Swaks is fairly immature. It currently supports only the &quot;auth&quot; qop type, for instance. If you have DIGEST-MD5 experience and would like to help Swaks support DIGEST-MD5 better, please get in touch with me.</p> <p>The DIGEST-MD5 protocol's &quot;realm&quot; value can be set using the &quot;--auth-extra&quot; &quot;realm&quot; keyword. If no realm is given, a reasonable default will be used.</p> <p>The DIGEST-MD5 protocol's &quot;digest-uri&quot; values can be set using the &quot;--auth-extra&quot; option. For instance, you could create the digest-uri-value of &quot;lmtp/mail.example.com/example.com&quot; with the option &quot;--auth-extra dmd5-serv-type=lmtp,dmd5-host=mail.example.com,dmd5-serv-name=example.com&quot;. The &quot;digest-uri-value&quot; string and its components is defined in RFC2831. If none of these values are given, reasonable defaults will be used.</p> </dd> 
<dt>CRAM-SHA1</dt> 
<dd>The CRAM-SHA1 authenticator requires the Digest::SHA module. This type has only been tested against a non-standard implementation on an Exim server and may therefore have some implementation deficiencies.</dd> 
<dt>NTLM/SPA/MSN</dt> 
<dd>These authenticators require the Authen::NTLM module. This type has been tested against Exim, Communigate, and Exchange 2007. <p>In addition to the standard username and password, this authentication type can also recognize a &quot;domain&quot;. The domain can be set using the &quot;--auth-extra&quot; &quot;domain&quot; keyword. Note that this has never been tested with a mail server that doesn't ignore DOMAIN so this may be implemented incorrectly.</p> </dd>
</dl> 
<dl> 
<dt>-ao, --auth-optional [&lt;auth-type&gt;[,&lt;auth-type&gt;[,...]]]</dt> 
<dd>This option behaves identically to &quot;--auth&quot; except that it requests authentication rather than requiring it. If no common auth-types are found or no credentials succeed, Swaks proceeds as if authentication had not been requested. (Arg-Optional)</dd> 
<dt>-aos, --auth-optional-strict [&lt;auth-type&gt;[,&lt;auth-type&gt;[,...]]]</dt> 
<dd>This option is a compromise between &quot;--auth&quot; and &quot;--auth-optional&quot;. If authentication is never attempted (server doesn't advertise authentication or no common authentication types are found), it behaves like &quot;--auth-optional&quot; and the smtp transaction continues. If authentication is attempted but fails, it behaves like &quot;--auth&quot; and exits with an error. (Arg-Optional)</dd> 
<dt>-au, --auth-user [&lt;username&gt;]</dt> 
<dd>Provide the username to be used for authentication. If no username is provided, indicate that Swaks should attempt to find the username via <i>.netrc</i> (requires the Net::Netrc module). If no username is provided and cannot be found via <i>.netrc</i>, the user will be prompted to provide one. The string &quot;&lt;&gt;&quot; can be supplied to mean an empty username. (Arg-Required, From-Prompt)</dd> 
<dt>-ap, --auth-password [&lt;password&gt;]</dt> 
<dd>Provide the password to be used for authentication. If no password is provided, indicate that Swaks should attempt to find the password via <i>.netrc</i> (requires the Net::Netrc module). If no password is provided and cannot be found via <i>.netrc</i>, the user will be prompted to provide one. The string &quot;&lt;&gt;&quot; can be supplied to mean an empty password. (Arg-Required, From-Prompt, Sensitive)</dd> 
<dt>-ae, --auth-extra &lt;key-value-pair&gt;[,&lt;key-value-pair&gt;[,...]]</dt> 
<dd>Some of the authentication types allow extra information to be included in the authentication process. Rather than add a new option for every nook and cranny of each authenticator, the &quot;--auth-extra&quot; option allows this information to be supplied. The format for &lt;key-value-pair&gt; is KEYWORD=VALUE. (Arg-Required) <p>The following table lists the currently recognized keywords and the authenticators that use them</p> </dd>
</dl> <dl> 
<dt>realm, domain</dt> 
<dd>The realm and domain keywords are synonymous. Using either will set the &quot;domain&quot; option in NTLM/MSN/SPA and the &quot;realm&quot; option in DIGEST-MD5</dd> 
<dt>dmd5-serv-type</dt> 
<dd>The dmd5-serv-type keyword is used by the DIGEST-MD5 authenticator and is used, in part, to build the digest-uri-value string (see RFC2831)</dd> 
<dt>dmd5-host</dt> 
<dd>The dmd5-host keyword is used by the DIGEST-MD5 authenticator and is used, in part, to build the digest-uri-value string (see RFC2831)</dd> 
<dt>dmd5-serv-name</dt> 
<dd>The dmd5-serv-name keyword is used by the DIGEST-MD5 authenticator and is used, in part, to build the digest-uri-value string (see RFC2831)</dd>
</dl> 
<dl> 
<dt>-am, --auth-map &lt;key-value-pair&gt;[,&lt;key-value-pair&gt;[,...]]</dt> 
<dd>Provides a way to map alternate names onto base authentication types. Useful for any sites that use alternate names for common types. The format for &lt;key-value-pair&gt; is AUTH-ALIAS=AUTH-TYPE. This functionality is actually used internally to map types SPA and MSN onto the base type NTLM. The command line argument to simulate this would be &quot;--auth-map SPA=NTLM,MSN=NTLM&quot;. All of the auth-types listed above are valid targets for mapping except SPA and MSN. (Arg-Required)</dd> 
<dt>-apt, --auth-plaintext</dt> 
<dd>Instead of showing AUTH strings base64 encoded as they are transmitted, translate them to plaintext before printing on screen. (Arg-None)</dd> 
<dt>-ahp, --auth-hide-password [&lt;replacement-string&gt;]</dt> 
<dd>If this option is specified, any time a readable password would be printed to the terminal (specifically AUTH PLAIN and AUTH LOGIN) the password is replaced with the string 'PROVIDED_BUT_REMOVED' (or the contents of &lt;replacement-string&gt; if provided). The dummy string may or may not be base64 encoded, contingent on the &quot;--auth-plaintext&quot; option. <p>Note that &quot;--auth-hide-password&quot; is similar, but not identical, to the &quot;--protect-prompt&quot; option. The former protects passwords from being displayed in the SMTP transaction regardless of how they are entered. The latter protects sensitive strings when the user types them at the terminal, regardless of how the string would be used. (Arg-Optional)</p> </dd>
</dl> <h2>XCLIENT OPTIONS</h2>
<p>XCLIENT is an SMTP extension introduced by the Postfix project. XCLIENT allows a (properly-authorized) client to tell a server to use alternate information, such as IP address or hostname, for the client. This allows much easier paths for testing mail server configurations. Full details on the protocol are available at &lt;http://www.postfix.org/XCLIENT_README.html&gt;.</p>
<p>The XCLIENT verb can be passed to the server multiple times per SMTP session with different attributes. For instance, HELO and PROTO might be passed in one call and NAME and ADDR passed in a second. Because it can be useful for testing, Swaks exposes some control over how the attributes are grouped and in what order they are passed to the server. The different options attempt to expose simplicity for those using Swaks as a client, and complexity for those using Swaks to test installs.</p>
<dl> 
<dt>--xclient-addr [&lt;string&gt;]</dt> 
 
<dt>--xclient-name [&lt;string&gt;]</dt> 
 
<dt>--xclient-port [&lt;string&gt;]</dt> 
 
<dt>--xclient-proto [&lt;string&gt;]</dt> 
 
<dt>--xclient-destaddr [&lt;string&gt;]</dt> 
 
<dt>--xclient-destport [&lt;string&gt;]</dt> 
 
<dt>--xclient-helo [&lt;string&gt;]</dt> 
 
<dt>--xclient-login [&lt;string&gt;]</dt> 
 
<dt>--xclient-reverse-name [&lt;string&gt;]</dt> 
<dd>These options specify XCLIENT attributes that should be sent to the target server. If &lt;string&gt; is not provided, Swaks will prompt and read the value on &quot;STDIN&quot;. See &lt;http://www.postfix.org/XCLIENT_README.html&gt; for official documentation for what the attributes mean and their possible values, including the special &quot;[UNAVAILABLE]&quot; and &quot;[TEMPUNAVAIL]&quot; values. <p>By way of simple example, setting &quot;--xclient-name foo.example.com --xclient-addr 192.168.1.1&quot; will cause Swaks to send the SMTP command &quot;XCLIENT NAME=foo.example.com ADDR=192.168.1.1&quot;.</p> <p>Note that the &quot;REVERSE_NAME&quot; attribute doesn't seem to appear in the official documentation. There is a mailing list thread that documents it, viewable at &lt;http://comments.gmane.org/gmane.mail.postfix.user/192623&gt;.</p> <p>These options can all be mixed with each other, and can be mixed with the &quot;--xclient&quot; option (see below). By default all attributes will be combined into one XCLIENT call, but see &quot;--xclient-delim&quot;. (Arg-Required, From-Prompt)</p> </dd> 
<dt>--xclient-delim</dt> 
<dd>When this option is specified, it indicates a break in XCLIENT attributes to be sent. For instance, setting &quot;--xclient-helo 'helo string' --xclient-delim --xclient-name foo.example.com --xclient-addr 192.168.1.1&quot; will cause Swaks to send two XCLIENT calls, &quot;XCLIENT HELO=helo+20string&quot; and &quot;XCLIENT NAME=foo.example.com ADDR=192.168.1.1&quot;. This option is ignored where it doesn't make sense (at the start or end of XCLIENT options, by itself, consecutively, etc). (Arg-None)</dd> 
<dt>--xclient [&lt;string&gt;]</dt> 
<dd>This is the &quot;free form&quot; XCLIENT option. Whatever value is provided for &lt;string&gt; will be sent verbatim as the argument to the XCLIENT SMTP command. For example, if &quot;--xclient 'NAME= ADDR=192.168.1.1 FOO=bar'&quot; is used, Swaks will send the SMTP command &quot;XCLIENT NAME= ADDR=192.168.1.1 FOO=bar&quot;. If no argument is passed on command line, Swaks will prompt and read the value on STDIN. <p>The primary advantage to this over the more specific options above is that there is no XCLIENT syntax validation here. This allows you to send invalid XCLIENT to the target server for testing. Additionally, at least one MTA (Message Systems' Momentum, formerly ecelerity) implements XCLIENT without advertising supported attributes. The &quot;--xclient&quot; option allows you to skip the &quot;supported attributes&quot; check when communicating with this type of MTA (though see also &quot;--xclient-no-verify&quot;).</p> <p>The &quot;--xclient&quot; option can be mixed freely with the &quot;--xclient-*&quot; options above. The argument to &quot;--xclient&quot; will be sent in its own command group. For instance, if &quot;--xclient-addr 192.168.0.1 --xclient-port 26 --xclient 'FOO=bar NAME=wind'&quot; is given to Swaks, &quot;XCLIENT ADDR=192.168.0.1 PORT=26&quot; and &quot;XCLIENT FOO=bar NAME=wind&quot; will both be sent to the target server. (Arg-Required, From-Prompt)</p> </dd> 
<dt>--xclient-no-verify</dt> 
<dd>Do not enforce the requirement that an XCLIENT attribute must be advertised by the server in order for Swaks to send it in an XCLIENT command. This is to support servers which don't advertise the attributes but still support them. (Arg-None)</dd> 
<dt>--xclient-before-starttls</dt> 
<dd>If Swaks is configured to attempt both XCLIENT and STARTTLS, it will do STARTTLS first. If this option is specified it will attempt XCLIENT first. (Arg-None)</dd> 
<dt>--xclient-optional</dt> 
 
<dt>--xclient-optional-strict</dt> 
<dd>In normal operation, setting one of the &quot;--xclient*&quot; options will require a successful XCLIENT transaction to take place in order to proceed (that is, XCLIENT needs to be advertised, all the user-requested attributes need to have been advertised, and the server needs to have accepted Swaks' XCLIENT request). These options change that behavior. &quot;--xclient-optional&quot; tells Swaks to proceed unconditionally past the XCLIENT stage of the SMTP transaction, regardless of whether it was successful. &quot;--xclient-optional-strict&quot; is similar but more granular. The strict version will continue to XCLIENT was not advertised, but will fail if XCLIENT was attempted but did not succeed. (Arg-None)</dd>
</dl> <h2>PROXY OPTIONS</h2>
<p>Swaks implements the Proxy protocol as defined in &lt;http://www.haproxy.org/download/1.5/doc/proxy-protocol.txt&gt;. Proxy allows an application load balancer, such as HAProxy, to be used in front of an MTA while still allowing the MTA access to the originating host information. Proxy support in Swaks allows direct testing of an MTA configured to expect requests from a proxy, bypassing the proxy itself during testing.</p>
<p>Swaks makes no effort to ensure that the Proxy options used are internally consistent. For instance, &quot;--proxy-family&quot; (in version 1) is expected to be one of &quot;TCP4&quot; or &quot;TCP6&quot;. While it will likely not make sense to the target server, Swaks makes no attempt to ensure that &quot;--proxy-source&quot; and &quot;--proxy-dest&quot; are in the same protocol family as &quot;--proxy-family&quot; or each other.</p>
<p>The &quot;--proxy&quot; option is mutually exclusive with all other &quot;--proxy-*&quot; options except &quot;--proxy-version&quot;.</p>
<p>When &quot;--proxy&quot; is not used, all of &quot;--proxy-family&quot;, &quot;--proxy-source&quot;, &quot;--proxy-source-port&quot;, &quot;--proxy-dest&quot;, and &quot;--proxy-dest-port&quot; are required. Additionally, when &quot;--proxy-version&quot; is 2, &quot;--proxy-protocol&quot; and &quot;--proxy-command&quot; are optional.</p>
<dl> 
<dt>--proxy-version [ 1 | 2 ]</dt> 
<dd>Whether to use version 1 (human readable) or version 2 (binary) of the Proxy protocol. Version 1 is the default. Version 2 is only implemented through the &quot;address block&quot;, and is roughly on par with the information provided in version 1. (Arg-Required, From-Prompt)</dd> 
<dt>--proxy [&lt;string&gt;]</dt> 
<dd>This option provides the raw proxy string which will be sent to the server. The protocol prefix (&quot;PROXY &quot; for version 1, the 12-byte protocol header for version 2) can be present or not in the argument. This option allows sending incomplete or malformed Proxy strings to a target server for testing. This option is mutually exclusive with all other &quot;--proxy-*&quot; options which provide granular proxy information. <p>Because version 2 of the Proxy protocol is a binary protocol, there are multiple ways to provide the argument to this option. If the argument starts with &quot;base64:&quot;, that prefix is stripped and the rest of the string is base64 decoded before use. If the argument starts with &quot;@&quot; it will be treated as a filename and the proxy value will be read from the file. Any other value is assumed to be the literal value for the proxy string. (Arg-Required, From-Prompt, From-File)</p> </dd> 
<dt>--proxy-family [&lt;string&gt;]</dt> 
<dd>For version 1, specifies both the address family and transport protocol. The protocol defines TCP4 and TCP6. <p>For version 2, specifies only the address family. The protocol defines AF_UNSPEC, AF_INET, AF_INET6, and AF_UNIX. (Arg-Required, From-Prompt)</p> </dd> 
<dt>--proxy-protocol [&lt;string&gt;]</dt> 
<dd>For version 2, specifies the transport protocol. The protocol defines UNSPEC, STREAM, and DGRAM. The default is STREAM. This option is unused in version 1. (Arg-Required, From-Prompt)</dd> 
<dt>--proxy-command [&lt;string&gt;]</dt> 
<dd>For version 2, specifies the transport protocol. The protocol defines LOCAL and PROXY. The default is PROXY. This option is unused in version 1. (Arg-Required, From-Prompt)</dd> 
<dt>--proxy-source [&lt;string&gt;]</dt> 
<dd>Specify the source address of the proxied connection. (Arg-Required, From-Prompt)</dd> 
<dt>--proxy-source-port [&lt;string&gt;]</dt> 
<dd>Specify the source port of the proxied connection. (Arg-Required, From-Prompt)</dd> 
<dt>--proxy-dest [&lt;string&gt;]</dt> 
<dd>Specify the destination address of the proxied connection. (Arg-Required, From-Prompt)</dd> 
<dt>--proxy-dest-port [&lt;string&gt;]</dt> 
<dd>Specify the destination port of the proxied connection. (Arg-Required, From-Prompt)</dd>
</dl> <h2>DATA OPTIONS</h2>
<p>These options pertain to the contents for the DATA portion of the SMTP transaction. By default a very simple message is sent. If the &quot;--attach&quot; or &quot;--attach-body&quot; options are used, Swaks attempts to upgrade to a MIME message.</p>
<dl> 
<dt>-d, --data [&lt;data-portion&gt;]</dt> 
<dd>Use argument as the entire contents of DATA. <p>If no argument is provided, user will be prompted to supply value.</p> <p>If the argument &quot;-&quot; is provided the data will be read from &quot;STDIN&quot; with no prompt.</p> <p>If the argument starts with &quot;@&quot; it will be treated as a filename. If you would like to pass in an argument that starts with &quot;@&quot; and isn't a filename, prefix the argument with an additional &quot;@&quot;. For example, &quot;@file.txt&quot; will force processing of <i>file.txt</i>. @@data will use the string '@data'.</p> <p>If the argument does not contain any literal (0x0a) or representative (0x5c, 0x6e or %NEWLINE%) newline characters, it will be treated as a filename. If the file is open-able, the contents of the file will be used as the data portion. If the file cannot be opened, Swaks will error and exit. The entire behavior described in this paragraph is deprecated and will be removed in a future release. Instead use a leading &quot;@&quot; to explicitly set that the argument is a filename.</p> <p>Any other argument will be used as the DATA contents.</p> <p>The value can be on one single line, with &quot;\n&quot; (ASCII 0x5c, 0x6e) representing where line breaks should be placed. Leading dots will be quoted. Closing dot is not required but is allowed. The default value for this option is &quot;Date: %DATE%\nTo: %TO_ADDRESS%\nFrom: %FROM_ADDRESS%\nSubject: test %DATE%\nMessage-Id: &lt;%MESSAGEID%&gt;\nX-Mailer: swaks v%SWAKS_VERSION% jetmore.org/john/code/swaks/\n%NEW_HEADERS%\n%BODY%\n&quot;.</p> <p>Very basic token parsing is performed on the DATA portion. The following table shows the recognized tokens and their replacement values. (Arg-Required, From-Prompt, From-File)</p> </dd>
</dl> <dl> 
<dt>%FROM_ADDRESS%, ..FROM_ADDRESS..</dt> 
<dd>Replaced with the envelope-sender.</dd> 
<dt>%TO_ADDRESS%, ..TO_ADDRESS..</dt> 
<dd>Replaced with the envelope-recipient(s) set by the &quot;--to&quot; option.</dd> 
<dt>%CC_ADDRESS%, ..CC_ADDRESS..</dt> 
<dd>Replaced with the envelope-recipient(s) set by the &quot;--cc&quot; option.</dd> 
<dt>%BCC_ADDRESS%, ..BCC_ADDRESS..</dt> 
<dd>Replaced with the envelope-recipient(s) set by the &quot;--bcc&quot; option.</dd> 
<dt>%DATE%, ..DATE..</dt> 
<dd>Replaced with the current time in a format suitable for inclusion in the Date: header. Note this attempts to use the standard module POSIX for timezone calculations. If this module is unavailable or the current environment doesn't support the %z strftime format token (as on Windows) the date string will be in GMT.</dd> 
<dt>%MESSAGEID%, ..MESSAGEID..</dt> 
<dd>Replaced with a message ID string suitable for use in a Message-Id header. The value for this token will remain consistent for the life of the process.</dd> 
<dt>%SWAKS_VERSION%, ..SWAKS_VERSION..</dt> 
<dd>Replaced with the version of the currently-running Swaks process.</dd> 
<dt>%NEW_HEADERS%, ..NEW_HEADERS..</dt> 
<dd>Replaced with the contents of the &quot;--add-header&quot; option. If &quot;--add-header&quot; is not specified this token is simply removed.</dd> 
<dt>%BODY%, ..BODY..</dt> 
<dd>Replaced with the value specified by the &quot;--body&quot; option. See &quot;--body&quot; for default.</dd> 
<dt>%NEWLINE%, ..BODY..</dt> 
<dd>Replaced with carriage return, newline (0x0d, 0x0a). This is identical to using &quot;\n&quot; (0x5c, 0x6e), but doesn't have the escaping concerns that the backslash can cause on the newline.</dd>
</dl> 
<dl> 
<dt>-dab, --dump-as-body [&lt;section&gt;[,&lt;section&gt;[,...]]]</dt> 
<dd>If &quot;--dump-as-body&quot; is used and no other option is used to change the default body of the message, the body is replaced with output similar to the output of what is provided by &quot;--dump&quot;. &quot;--dump&quot;'s initial program capability stanza is not displayed, and the &quot;data&quot; section is not included. Additionally, &quot;--dump&quot; always includes passwords. By default &quot;--dump-as-body&quot; does not include passwords, though this can be changed with &quot;--dump-as-body-shows-password&quot;. &quot;--dump-as-body&quot; takes the same arguments as &quot;--dump&quot; except the SUPPORT and DATA arguments are not supported. (Arg-Optional)</dd> 
<dt>-dabsp, --dump-as-body-shows-password</dt> 
<dd>Cause &quot;--dump-as-body&quot; to include plaintext passwords. This option is not recommended. This option implies &quot;--dump-as-body&quot;. (Arg-None)</dd> 
<dt>--body [&lt;body-specification&gt;]</dt> 
<dd>Specify the body of the email. The default is &quot;This is a test mailing&quot;. If no argument to &quot;--body&quot; is given, prompt to supply one interactively. If &quot;-&quot; is supplied, the body will be read from standard input. Arguments beginning with &quot;@&quot; will be treated as filenames containing the body data to use (see &quot;--data&quot; for more detail). <p>If, after the above processing, the argument represents an open-able file, the content of that file is used as the body. This is deprecated behavior and will be removed in a future release. Instead use a leading &quot;@&quot; to explicitly set that the argument is a filename.</p> <p>If the message is forced to MIME format (see &quot;--attach&quot;) &quot;--body 'body text'&quot; is the same as &quot;--attach-type text/plain --attach-body 'body text'&quot;. See &quot;--attach-body&quot; for details on creating a multipart/alternative body. (Arg-Required, From-Prompt, From-File)</p> </dd> 
<dt>--attach [&lt;attachment-specification&gt;]</dt> 
<dd>When one or more &quot;--attach&quot; option is supplied, the message is changed into a multipart/mixed MIME message. The arguments to &quot;--attach&quot; are processed the same as &quot;--body&quot; with respect to &quot;STDIN&quot;, file contents, etc. &quot;--attach&quot; can be supplied multiple times to create multiple attachments. By default, each attachment is attached as an application/octet-stream file. See &quot;--attach-type&quot; for changing this behavior. <p>If the contents of the attachment are provided via a file name, the MIME encoding will include that file name. See &quot;--attach-name&quot; for more detail on file naming.</p> <p>It is legal for &quot;-&quot; (&quot;STDIN&quot;) to be specified as an argument multiple times (once for &quot;--body&quot; and multiple times for &quot;--attach&quot;). In this case, the same content will be attached each time it is specified. This is useful for attaching the same content with multiple MIME types. (Arg-Required, From-File)</p> </dd> 
<dt>--attach-body [&lt;body-specification&gt;]</dt> 
<dd>This is a variation on &quot;--attach&quot; that is specifically for the body part of the email. It behaves identically to &quot;--attach&quot; in that it takes the same arguments and forces the creation of a MIME message. However, it is different in that the argument will always be the first MIME part in the message, no matter where in option processing order it is encountered. Additionally, &quot;--attach-body&quot; options stack to allow creation of multipart/alternative bodies. For example, &quot;--attach-type text/plain --attach-body 'plain text body' --attach-type text/html --attach-body 'html body'&quot; would create a multipart/alternative message body. (Arg-Required, From-File)</dd> 
<dt>--attach-type &lt;mime-type&gt;</dt> 
<dd>By default, content that gets MIME attached to a message with the &quot;--attach&quot; option is encoded as application/octet-stream (except for the body, which is text/plain by default). &quot;--attach-type&quot; changes the mime type for every &quot;--attach&quot; option which follows it. It can be specified multiple times. The current MIME type gets reset to application/octet-stream between processing body parts and other parts. (Arg-Required)</dd> 
<dt>--attach-name [&lt;name&gt;]</dt> 
<dd>This option sets the filename that will be included in the MIME part created for the next &quot;--attach&quot; option. If no argument is set for this option, it causes no filename information to be included for the next MIME part, even if Swaks could generate it from the local file name. (Arg-Optional)</dd> 
<dt>-ah, --add-header &lt;header&gt;</dt> 
<dd>This option allows headers to be added to the DATA. If &quot;%NEW_HEADERS%&quot; is present in the DATA it is replaced with the argument to this option. If &quot;%NEW_HEADERS%&quot; is not present, the argument is inserted between the first two consecutive newlines in the DATA (that is, it is inserted at the end of the existing headers). <p>The option can either be specified multiple times or a single time with multiple headers separated by a literal &quot;\n&quot; string. So, &quot;--add-header 'Foo: bar' --add-header 'Baz: foo'&quot; and &quot;--add-header 'Foo: bar\nBaz: foo'&quot; end up adding the same two headers. (Arg-Required)</p> </dd> 
<dt>--header &lt;header-and-data&gt;, --h-&lt;header&gt; &lt;data&gt;</dt> 
<dd>These options allow a way to change headers that already exist in the DATA. &quot;--header 'Subject: foo'&quot; and &quot;--h-Subject foo&quot; are equivalent. If the header does not already exist in the data then this argument behaves identically to &quot;--add-header&quot;. However, if the header already exists it is replaced with the one specified. Negating the version of this option with the header name in the option (eg &quot;--no-header-Subject&quot;) will remove all previously processed &quot;--header&quot; options, not just the ones used for 'Subject'. Embedding the header name in the option via environment variable is not supported on Windows and will result in an error. (Arg-Required)</dd> 
<dt>-g</dt> 
<dd>This option is a direct alias to &quot;--data -&quot; (read DATA from &quot;STDIN&quot;). It is totally secondary to &quot;--data&quot;. Any occurrence of &quot;--data&quot; will cause &quot;-g&quot; to be ignored. This option cannot be negated with the &quot;no-&quot; prefix. This option is deprecated and will be removed in a future version of Swaks. (Arg-None, Deprecated)</dd> 
<dt>--no-data-fixup, -ndf</dt> 
<dd>This option forces Swaks to do no massaging of the DATA portion of the email. This includes token replacement, From_ stripping, trailing-dot addition, &quot;--body&quot;/attachment inclusion, and any header additions. This option is only useful when used with &quot;--data&quot;, since the internal default DATA portion uses tokens. (Arg-None)</dd> 
<dt>--no-strip-from, -nsf</dt> 
<dd>Don't strip the From_ line from the DATA portion, if present. (Arg-None)</dd>
</dl> <h2>OUTPUT OPTIONS</h2>
<p>Swaks provides a transcript of its transactions to its caller (&quot;STDOUT&quot;/&quot;STDERR&quot;) by default. This transcript aims to be as faithful a representation as possible of the transaction though it does modify this output by adding informational prefixes to lines and by providing plaintext versions of TLS transactions</p>
<p>The &quot;informational prefixes&quot; are referred to as transaction hints. These hints are initially composed of those marking lines that are output of Swaks itself, either informational or error messages, and those that indicate a line of data actually sent or received in a transaction. This table indicates the hints and their meanings:</p>
<dl> 
<dt>&quot;===&quot;</dt> 
<dd>Indicates an informational line generated by Swaks.</dd> 
<dt>&quot;***&quot;</dt> 
<dd>Indicates an error generated within Swaks.</dd> 
<dt>&quot; -&gt;&quot;</dt> 
<dd>Indicates an expected line sent by Swaks to target server.</dd> 
<dt>&quot; ~&gt;&quot;</dt> 
<dd>Indicates a TLS-encrypted, expected line sent by Swaks to target server.</dd> 
<dt>&quot;**&gt;&quot;</dt> 
<dd>Indicates an unexpected line sent by Swaks to the target server.</dd> 
<dt>&quot;*~&gt;&quot;</dt> 
<dd>Indicates a TLS-encrypted, unexpected line sent by Swaks to target server.</dd> 
<dt>&quot;  &gt;&quot;</dt> 
<dd>Indicates a raw chunk of text sent by Swaks to a target server (see &quot;--show-raw-text&quot;). There is no concept of &quot;expected&quot; or &quot;unexpected&quot; at this level.</dd> 
<dt>&quot;&lt;- &quot;</dt> 
<dd>Indicates an expected line sent by target server to Swaks.</dd> 
<dt>&quot;&lt;~ &quot;</dt> 
<dd>Indicates a TLS-encrypted, expected line sent by target server to Swaks.</dd> 
<dt>&quot;&lt;**&quot;</dt> 
<dd>Indicates an unexpected line sent by target server to Swaks.</dd> 
<dt>&quot;&lt;~*&quot;</dt> 
<dd>Indicates a TLS-encrypted, unexpected line sent by target server to Swaks.</dd> 
<dt>&quot;&lt;  &quot;</dt> 
<dd>Indicates a raw chunk of text received by Swaks from a target server (see &quot;--show-raw-text&quot;). There is no concept of &quot;expected&quot; or &quot;unexpected&quot; at this level.</dd>
</dl>
<p>The following options control what and how output is displayed to the caller.</p>
<dl> 
<dt>-n, --suppress-data</dt> 
<dd>Summarizes the DATA portion of the SMTP transaction instead of printing every line. This option is very helpful, bordering on required, when using Swaks to send certain test emails. Emails with attachments, for instance, will quickly overwhelm a terminal if the DATA is not suppressed. (Arg-None)</dd> 
<dt>-stl, --show-time-lapse [i]</dt> 
<dd>Display time lapse between send/receive pairs. This option is most useful when Time::HiRes is available, in which case the time lapse will be displayed in thousandths of a second. If Time::HiRes is unavailable or &quot;i&quot; is given as an argument the lapse will be displayed in integer seconds only. (Arg-Optional) <p>Don't display the transaction hint for informational transactions. This is most useful when needing to copy some portion of the informational lines, for instance the certificate output from &quot;--tls-get-peer-cert&quot;. (Arg-None)</p> </dd> 
<dt>-nih, --no-info-hints</dt> 
 
<dt>-nsh, --no-send-hints</dt> 
 
<dt>-nrh, --no-receive-hints</dt> 
 
<dt>-nth, --no-hints</dt> 
<dd>&quot;--no-info-hints&quot;, &quot;--no-send-hints&quot;, and &quot;--no-receive-hints&quot; suppress the transaction hints from info, send, and receive lines, respectively. This is often useful when copying some portion of the transaction for use elsewhere (for instance, &quot;--no-send-hints --hide-receive --hide-informational&quot; is a useful way to get only the client-side commands for a given transaction and &quot;--no-info-hints --tls-get-peer-cert&quot; for copying the peer certificate). &quot;--no-hints&quot; is identical to specifying &quot;--no-info-hints --no-send-hints --no-receive-hints&quot;. (Arg-None)</dd> 
<dt>-raw, --show-raw-text</dt> 
<dd>This option will print a hex dump of raw data sent and received by Swaks. Each hex dump is the contents of a single read or write on the network. This should be identical to what is already being displayed (with the exception of the &quot;\r&quot; characters being removed). This option is useful in seeing details when servers are sending lots of data in single packets, or breaking up individual lines into multiple packets. If you really need to go in depth in that area you're probably better with a packet sniffer, but this option is a good first step to seeing odd connection issues. (Arg-None)</dd> 
<dt>--output, --output-file &lt;file-path&gt;</dt> 
 
<dt>--output-file-stdout &lt;file-path&gt;</dt> 
 
<dt>--output-file-stderr &lt;file-path&gt;</dt> 
<dd>These options allow the user to send output to files instead of &quot;STDOUT&quot;/&quot;STDERR&quot;. The first option sends both to the same file. The arguments of &amp;STDOUT and &amp;STDERR are treated specially, referring to the &quot;normal&quot; file handles, so &quot;--output-file-stderr '&amp;STDOUT'&quot; would redirect &quot;STDERR&quot; to &quot;STDOUT&quot;. These options are honored for all output except &quot;--help&quot; and &quot;--version&quot;. (Arg-Required)</dd> 
<dt>-pp, --protect-prompt</dt> 
<dd>Don't echo user input on prompts that are potentially sensitive (right now only authentication password). Very specifically, any option which is marked 'Sensitive' and eventually prompts for an argument will do its best to mask that argument from being echoed. See also &quot;--auth-hide-password&quot;. (Arg-None)</dd> 
<dt>-hr, --hide-receive</dt> 
<dd>Don't display lines sent from the remote server being received by Swaks. (Arg-None)</dd> 
<dt>-hs, --hide-send</dt> 
<dd>Don't display lines being sent by Swaks to the remote server. (Arg-None)</dd> 
<dt>-hi, --hide-informational</dt> 
<dd>Don't display non-error informational lines from Swaks itself. (Arg-None)</dd> 
<dt>-ha, --hide-all</dt> 
<dd>Do not display any content to the terminal. (Arg-None)</dd> 
<dt>-S, --silent [ 1 | 2 | 3 ]</dt> 
<dd>Cause Swaks to be silent. If no argument is given or if an argument of &quot;1&quot; is given, print no output unless/until an error occurs, after which all output is shown. If an argument of &quot;2&quot; is given, only print errors. If &quot;3&quot; is given, show no output ever. &quot;--silent&quot; affects most output but not all. For instance, &quot;--help&quot;, &quot;--version&quot;, &quot;--dump&quot;, and &quot;--dump-mail&quot; are not affected. For historical reasons, -S is not settable via environment variable on Windows, use SWAKS_OPT_silent instead. (Arg-Optional)</dd> 
<dt>--support</dt> 
<dd>Print capabilities and exit. Certain features require non-standard Perl modules. This option evaluates whether these modules are present and displays which functionality is available and which isn't, and which modules would need to be added to gain the missing functionality. (Arg-None)</dd> 
<dt>--dump-mail</dt> 
<dd>Cause Swaks to process all options to generate the message it would send, then print that message to &quot;STDOUT&quot; instead of sending it. This output is identical to the &quot;data&quot; section of &quot;--dump&quot;, except without the trailing dot. (Arg-None)</dd> 
<dt>--dump [&lt;section&gt;[,&lt;section&gt;[,...]]]</dt> 
<dd>This option causes Swaks to print the results of option processing, immediately before mail would have been sent. No mail will be sent when &quot;--dump&quot; is used. Note that &quot;--dump&quot; is a pure self-diagnosis tool and no effort is made or will ever be made to mask passwords in the &quot;--dump&quot; output. If a section is provided as an argument to this option, only the requested section will be shown. Currently supported arguments are SUPPORT, APP, OUTPUT, TRANSPORT, PROTOCOL, XCLIENT, PROXY, TLS, AUTH, DATA, and ALL. If no argument is provided, all sections are displayed (Arg-Optional)</dd> 
<dt>--help</dt> 
<dd>Display this help information and exit. (Arg-None)</dd> 
<dt>--version</dt> 
<dd>Display version information and exit. (Arg-None)</dd>
</dl> <h2>DEPRECATIONS</h2>
<p>The following features are deprecated and will be removed in a future version of Swaks</p>
<dl> 
<dt>use of IO::Socket and IO::Socket::INET6 modules</dt> 
<dd>Will be removed no sooner than (February 1, 2025). <p>The primary method of sending over IPv4 and IPv6 sockets is implemented with the IO::Socket::IP module. For the time being there is still legacy support of the IO::Socket and IO::Socket::INET6 modules which were previously used. Please ensure IO::Socket::IP is installed to ensure future functionality.</p> </dd>
</dl> <h2>PORTABILITY</h2>
<dl> 
<dt>OPERATING SYSTEMS</dt> 
<dd>This program was primarily intended for use on UNIX-like operating systems, and it should work on any reasonable version thereof. It has been developed and tested on Solaris, Linux, and Mac OS X and is feature complete on all of these. <p>This program is known to demonstrate basic functionality on Windows using Strawberry Perl. In all documentation, unless otherwise noted, &quot;Windows&quot; refers to running Swaks via CMD.exe, not WSL or cygwin. It has not been fully tested, but known to work are basic SMTP functionality and the LOGIN, PLAIN, and CRAM-MD5 auth types. Unknown is any TLS functionality and the NTLM/SPA and DIGEST-MD5 auth types. Some functionality is known to be limited on Windows, including inability to embed header name in environment variables (see &quot;CONFIGURATION ENVIRONMENT VARIABLES&quot; and &quot;--header&quot;), inability to generate a local-timezone date string (see &quot;%DATE%&quot; token under &quot;--data&quot;), inability to use &quot;-S&quot; option as an environment variable (see &quot;--silent&quot;), and inability to have a &quot;set but empty&quot; value in an environment variable (see &quot;CONFIGURATION ENVIRONMENT VARIABLES&quot; for workaround).</p> <p>Because this program should work anywhere Perl works, I would appreciate knowing about any new operating systems you've thoroughly used Swaks on as well as any problems encountered on a new OS.</p> </dd> 
<dt>MAIL SERVERS</dt> 
<dd>This program was almost exclusively developed against Exim mail servers. It has been used casually by the author, though not thoroughly tested, with Sendmail, Smail, Exchange, Oracle Collaboration Suite, qpsmtpd, and Communigate. Because all functionality in Swaks is based on known standards it should work with any fairly modern mail server. If a problem is found, please alert the author at the address below.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>LOGNAME</dt> 
<dd>If Swaks must create a sender address, $LOGNAME is used as the message local-part if it is set, and unless &quot;--force-getpwuid&quot; is used.</dd> 
<dt>SWAKS_HOME</dt> 
<dd>Used when searching for a <i>.swaksrc</i> configuration file. See OPTION PROCESSING -&gt; &quot;CONFIGURATION FILES&quot; above.</dd> 
<dt>SWAKS_OPT_*</dt> 
<dd>Environment variable prefix used to specify Swaks options from environment variables. See OPTION PROCESSING -&gt; &quot;CONFIGURATION ENVIRONMENT VARIABLES&quot; above.</dd>
</dl> <h2>EXIT CODES</h2>
<dl> 
<dt>0</dt> 
<dd>no errors occurred</dd> 
<dt>1</dt> 
<dd>error parsing command line options</dd> 
<dt>2</dt> 
<dd>error connecting to remote server</dd> 
<dt>3</dt> 
<dd>unknown connection type</dd> 
<dt>4</dt> 
<dd>while running with connection type of &quot;pipe&quot;, fatal problem writing to or reading from the child process</dd> 
<dt>5</dt> 
<dd>while running with connection type of &quot;pipe&quot;, child process died unexpectedly. This can mean that the program specified with &quot;--pipe&quot; doesn't exist.</dd> 
<dt>6</dt> 
<dd>Connection closed unexpectedly. If the close is detected in response to the 'QUIT' Swaks sends following an unexpected response, the error code for that unexpected response is used instead. For instance, if a mail server returns a 550 response to a MAIL FROM: and then immediately closes the connection, Swaks detects that the connection is closed, but uses the more specific exit code 23 to detail the nature of the failure. If instead the server return a 250 code and then immediately closes the connection, Swaks will use the exit code 6 because there is not a more specific exit code.</dd> 
<dt>10</dt> 
<dd>error in prerequisites (needed module not available)</dd> 
<dt>21</dt> 
<dd>error reading initial banner from server</dd> 
<dt>22</dt> 
<dd>error in HELO transaction</dd> 
<dt>23</dt> 
<dd>error in MAIL transaction</dd> 
<dt>24</dt> 
<dd>no RCPTs accepted</dd> 
<dt>25</dt> 
<dd>server returned error to DATA request</dd> 
<dt>26</dt> 
<dd>server did not accept mail following data</dd> 
<dt>27</dt> 
<dd>server returned error after normal-session quit request</dd> 
<dt>28</dt> 
<dd>error in AUTH transaction</dd> 
<dt>29</dt> 
<dd>error in TLS transaction</dd> 
<dt>30</dt> 
<dd>PRDR requested/required but not advertised</dd> 
<dt>32</dt> 
<dd>error in EHLO following TLS negotiation</dd> 
<dt>33</dt> 
<dd>error in XCLIENT transaction</dd> 
<dt>34</dt> 
<dd>error in EHLO following XCLIENT</dd> 
<dt>35</dt> 
<dd>error in PROXY option processing</dd> 
<dt>36</dt> 
<dd>error sending PROXY banner</dd>
</dl> <h2>ABOUT THE NAME</h2>
<p>The name &quot;Swaks&quot; is a (sort-of) acronym for &quot;SWiss Army Knife SMTP&quot;. It was chosen to be fairly distinct and pronounceable. While &quot;Swaks&quot; is unique as the name of a software package, it has some other, non-software meanings. Please send in other uses of &quot;swak&quot; or &quot;swaks&quot; for inclusion.</p>
<dl> 
<dt>&quot;Sealed With A Kiss&quot;</dt> 
<dd>SWAK/SWAKs turns up occasionally on the internet with the meaning &quot;with love&quot;.</dd> 
<dt>bad / poor / ill (Afrikaans)</dt> 
<dd>Seen in the headline &quot;SA se bes en swaks gekledes in 2011&quot;, which was translated as &quot;best and worst dressed&quot; by native speakers. Google Translate doesn't like &quot;swaks gekledes&quot;, but it will translate &quot;swak&quot; as &quot;poor&quot; and &quot;swak geklede&quot; as &quot;ill-dressed&quot;.</dd>
</dl> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin St, Fifth Floor, Boston, MA 02110-1301, USA.</p> <h2>CONTACT INFORMATION</h2>
<p>General contact, questions, patches, requests, etc to proj-swaks@jetmore.net.</p>
<p>Change logs, this help, and the latest version are found at &lt;http://www.jetmore.org/john/code/swaks/&gt;.</p>
<p>Swaks is crafted with love by John Jetmore from the cornfields of Indiana, United States of America.</p> <h2>NOTIFICATIONS</h2>
<dl> 
<dt>Email</dt> 
<dd>updates-swaks@jetmore.net <p>If you would like to be put on a list to receive notifications when a new version of Swaks is released, please send an email to this address. There will not be a response to your email.</p> </dd> 
<dt>Website</dt> 
<dd>&lt;http://www.jetmore.org/john/blog/c/swaks/&gt;</dd> 
<dt>RSS Feed</dt> 
<dd>&lt;http://www.jetmore.org/john/blog/c/swaks/feed/&gt;</dd> 
<dt>Twitter</dt> 
<dd>&lt;http://twitter.com/SwaksSMTP&gt;</dd>
</dl>
