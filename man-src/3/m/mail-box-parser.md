---
title: "Mail::Box::Parser(3)"
name: "mail-box-parser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-parser/"
description: "Mail::Box::Parser – reading and writing messages"
---

<p>Mail::Box::Parser – reading and writing messages</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Parser
   is a Mail::Reporter
 Mail::Box::Parser is extended by
   Mail::Box::Parser::C
   Mail::Box::Parser::Lines
   Mail::Box::Parser::Perl
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Not instatiatiated itself</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Mail::Box::Parser&quot; manages the parsing of folders. Usually, you won't need to know anything about this module, except the options which are involved with this code.</p>
<p>There are currently three implementations of this module:</p>
<ul> <li>Mail::Box::Parser::C <p>A fast parser written in &quot;C&quot;. This package is released as separate module on CPAN, because the module distribution via CPAN can not handle XS files which are not located in the root directory of the module tree. If a C compiler is available on your system, it will be used automatically.</p> </li> <li>Mail::Box::Parser::Perl <p>A slower parser when the message is in a file, like mbox, which only uses plain Perl. This module is a bit slower, and does less checking and less recovery.</p> </li> <li>Mail::Box::Parser::Lines <p>Useful when the message is already in memory. When you plan to use this yourself, you probably need to use Mail::Message::Construct::Read.</p> </li>
</ul>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a parser object which can handle one file. For mbox-like mailboxes, this object can be used to read a whole folder. In case of MH-like mailboxes, each message is contained in a single file, so each message has its own parser object. Improves base, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option           --Default
  fix_header_errors  false
  trusted            false
    </pre> </dd>
</dl> <dl> 
<dt>fix_header_errors =&gt; BOOLEAN</dt> 
<dd>When header errors are detected, the parsing of the header will be stopped. Other header lines will become part of the body of the message. Set this flag to have the erroneous line added to the previous header line.</dd> 
<dt>trusted =&gt; BOOLEAN</dt> 
<dd>Is the input from the file to be trusted, or does it require extra tests. Related to Mail::Box::new(trusted).</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$any-&gt;<b>defaultParserType</b>( [$class] )</dt> 
<dd>Returns the parser to be used to parse all subsequent messages, possibly first setting the parser using the optional argument. Usually, the parser is autodetected; the &quot;C&quot;-based parser will be used when it can be, and the Perl-based parser will be used otherwise. <p>The $class argument allows you to specify a package name to force a particular parser to be used (such as your own custom parser). You have to &quot;use&quot; or &quot;require&quot; the package yourself before calling this method with an argument. The parser must be a sub-class of &quot;Mail::Box::Parser&quot;.</p> </dd> 
<dt>$obj-&gt;<b>fixHeaderErrors</b>( [BOOLEAN] )</dt> 
<dd>If set to &quot;true&quot;, parsing of a header will not stop on an error, but attempt to add the erroneous this line to previous field. Without &quot;BOOLEAN&quot;, the current setting is returned. <p>» example:</p>  <pre>  $folder-&gt;parser-&gt;fixHeaderErrors(1);
  my $folder = $mgr-&gt;open('folder', fix_header_errors =&gt; 1);
    </pre> </dd> 
<dt>$obj-&gt;<b>trusted</b>()</dt> 
<dd>Trust the source of the data: do not run additional tests.</dd>
</dl> <h3>Parsing</h3>
<dl> 
<dt>$obj-&gt;<b>bodyAsFile</b>( $fh [$chars, [$lines]] )</dt> 
<dd>Try to read one message-body from the file, and immediately write it to the specified file-handle. Optionally, the predicted number of CHARacterS and/or $lines to be read can be supplied. These values may be &quot;undef&quot; and may be wrong. <p>The return is a list of three scalars: the location of the body (begin and end) and the number of lines in the body.</p> </dd> 
<dt>$obj-&gt;<b>bodyAsList</b>( [$chars, [$lines]] )</dt> 
<dd>Try to read one message-body from the file. Optionally, the predicted number of CHARacterS and/or $lines to be read can be supplied. These values may be &quot;undef&quot; and may be wrong. <p>The return is a list of scalars, each containing one line (including line terminator), preceded by two integers representing the location in the file where this body started and ended.</p> </dd> 
<dt>$obj-&gt;<b>bodyAsString</b>( [$chars, [$lines]] )</dt> 
<dd>Try to read one message-body from the file. Optionally, the predicted number of CHARacterS and/or $lines to be read can be supplied. These values may be &quot;undef&quot; and may be wrong. <p>Returned is a list of three scalars: the location in the file where the body starts, where the body ends, and the string containing the whole body.</p> </dd> 
<dt>$obj-&gt;<b>bodyDelayed</b>( [$chars, [$lines]] )</dt> 
<dd>Try to read one message-body from the file, but the data is skipped. Optionally, the predicted number of CHARacterS and/or $lines to be skipped can be supplied. These values may be &quot;undef&quot; and may be wrong. <p>The return is a list of four scalars: the location of the body (begin and end), the size of the body, and the number of lines in the body. The number of lines may be &quot;undef&quot;.</p> </dd> 
<dt>$obj-&gt;<b>lineSeparator</b>()</dt> 
<dd>Returns the character or characters which are used to separate lines in the folder file. This is based on the first line of the file. UNIX systems use a single LF to separate lines. Windows uses a CR and a LF. Mac uses CR.</dd> 
<dt>$obj-&gt;<b>readHeader</b>()</dt> 
<dd>Read the whole message-header and return it as list of field-value pairs. Mind that some fields will appear more than once. <p>The first element will represent the position in the file where the header starts. The follows the list of header field names and bodies.</p> <p>» example:</p>  <pre>  my ($where, @header) = $parser-&gt;readHeader;
    </pre> </dd> 
<dt>$obj-&gt;<b>stop</b>()</dt> 
<dd>Stop the parser.</dd>
</dl>
<p><i>Administering separators</i></p>
<p>The various &quot;separators&quot; methods are used by Mail::Message::Body::Multipart to detect parts, and for the file based mailboxes to flag where the new message starts.</p>
<dl> 
<dt>$obj-&gt;<b>activeSeparator</b>()</dt> 
 
<dt>$obj-&gt;<b>popSeparator</b>()</dt> 
<dd>Remove the last-pushed separator from the list which is maintained by the parser. This will return &quot;undef&quot; when there is none left.</dd> 
<dt>$obj-&gt;<b>pushSeparator</b>(STRING|Regexp)</dt> 
<dd>Add a boundary line. Separators tell the parser where to stop reading. A famous separator is the &quot;From&quot;-line, which is used in Mbox-like folders to separate messages. But also parts (<i>attachments</i>) is a message are divided by separators. <p>The specified &quot;STRING&quot; describes the start of the separator-line. The Regexp can specify a more complicated format.</p> </dd> 
<dt>$obj-&gt;<b>readSeparator</b>(%options)</dt> 
<dd>Read the currently active separator (the last one which was pushed). The line (or &quot;undef&quot;) is returned. Blank-lines before the separator lines are ignored. <p>The return are two scalars, where the first gives the location of the separator in the file, and the second the line which is found as separator. A new separator is activated using <b>pushSeparator()</b>.</p> </dd> 
<dt>$obj-&gt;<b>resetSeparators</b>()</dt> 
 
<dt>$obj-&gt;<b>separators</b>()</dt> 
 
<dt>$obj-&gt;<b>stripGt</b>()</dt> 

</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: parser $type does not extend $pkg.</dt> 
<dd>Cast by defaultParserType()</dd> 
<dt>Warning: unexpected end of header in $source: $line</dt> 
<dd>While parsing a message from the specified source (usually a file name), the parser found a syntax error. According to the MIME specification in the RFCs, each header line must either contain a colon, or start with a blank to indicate a folded field. Apparently, this header contains a line which starts on the first position, but not with a field name. <p>By default, parsing of the header will be stopped. If there are more header lines after the erroneous line, they will be added to the body of the message. In case of new(fix_header_errors) set, the parsing of the header will be continued. The erroneous line will be added to the preceding field. Cast by readHeader()</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
