---
title: "Mail::Internet(3)"
name: "mail-internet"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-internet/"
description: "Mail::Internet – manipulate email messages"
---

<p>Mail::Internet – manipulate email messages</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Internet;
  my $msg = Mail::Internet-&gt;new(\*STDIN);</code></pre><h2>DESCRIPTION</h2>
<p>This package implements reading, creating, manipulating, and writing email messages. Sometimes, the implementation tries to be too smart, but in the general case it works as expected.</p>
<p>If you start writing a <b>new application</b>, you should use the Mail::Box distribution, which has more features and handles messages much better according to the RFCs. See &lt;http://perl.overmeer.net/mailbox/&gt;. You may also chose MIME::Entity, to get at least some multipart support in your application.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$obj-&gt;<b>dup</b>()</dt> 
<dd>Duplicate the message as a whole. Both header and body will be deep-copied: a new Mail::Internet object is returned.</dd> 
<dt>$obj-&gt;<b>extract</b>(\@lines)</dt> 
<dd>Extract header and body from an ARRAY of message lines. Requires an object already created with <b>new()</b>, which contents will get overwritten.</dd> 
<dt>$obj-&gt;<b>new</b>( [$arg], [%options] )</dt> 
 
<dt>Mail::Internet-&gt;<b>new</b>( [$arg], [%options] )</dt> 
<dd>$arg is optional and may be either a file descriptor (reference to a GLOB) or a reference to an array. If given the new object will be initialized with headers and body either from the array of read from the file descriptor. <p>The <b>Mail::Header::new()</b> %options &quot;Modify&quot;, &quot;MailFrom&quot; and &quot;FoldLength&quot; may also be given.</p>  <pre> -Option--Default
  Body    []
  Header  undef
    </pre> </dd>
</dl> <dl> 
<dt>Body =&gt; ARRAY-of-LINES</dt> 
<dd>The value of this option should be a reference to an array which contains the lines for the body of the message. Each line should be terminated with &quot;\n&quot; (LF). If Body is given then &quot;Mail::Internet&quot; will not attempt to read the body from $arg (even if it is specified).</dd> 
<dt>Header =&gt; Mail::Header</dt> 
<dd>The value of this option should be a Mail::Header object. If given then &quot;Mail::Internet&quot; will not attempt to read a mail header from $arg, if it was specified.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>read</b>($fh)</dt> 
<dd>Read a message from the $fh into an already existing message object. Better use <b>new()</b> with the $fh as first argument.</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>body</b>( [$body] )</dt> 
<dd>Returns the body of the message. This is a reference to an array. Each entry in the array represents a single line in the message. <p>If <i>$body</i><i></i> is given, it can be a reference to an array or an array, then the body will be replaced. If a reference is passed, it is used directly and not copied, so any subsequent changes to the array will change the contents of the body.</p> </dd> 
<dt>$obj-&gt;<b>head</b>()</dt> 
<dd>Returns the &quot;Mail::Header&quot; object which holds the headers for the current message</dd>
</dl> <h3>Processing the message as a whole</h3>
<dl> 
<dt>$obj-&gt;<b>as_mbox_string</b>( [$already_escaped] )</dt> 
<dd>Returns the message as a string in mbox format. $already_escaped, if given and true, indicates that <b>escape_from()</b> has already been called on this object.</dd> 
<dt>$obj-&gt;<b>as_string</b>()</dt> 
<dd>Returns the message as a single string.</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Print the header, body or whole message to file descriptor <i>$fh</i><i></i>. <i></i><i>$fd</i><i></i> should be a reference to a GLOB. If <i></i><i>$fh</i><i></i> is not given the output will be sent to STDOUT. <p>example:</p>  <pre>    $mail-&gt;print( \*STDOUT );  # Print message to STDOUT
    </pre> </dd> 
<dt>$obj-&gt;<b>print_body</b>( [$fh] )</dt> 
<dd>Print only the body to the $fh (default STDOUT).</dd> 
<dt>$obj-&gt;<b>print_header</b>( [$fh] )</dt> 
<dd>Print only the header to the $fh (default STDOUT).</dd>
</dl> <h3>Processing the header</h3>
<p>Most of these methods are simply wrappers around methods provided by Mail::Header.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>(PAIRS)</dt> 
<dd>The PAIRS are field-name and field-content. For each PAIR, <b>Mail::Header::add()</b> is called. All fields are added after existing fields. The last addition is returned.</dd> 
<dt>$obj-&gt;<b>combine</b>( $tag, [$with] )</dt> 
<dd>See <b>Mail::Header::combine()</b>.</dd> 
<dt>$obj-&gt;<b>delete</b>( $tag, [$tags] )</dt> 
<dd>Delete all fields with the name $tag. <b>Mail::Header::delete()</b> is doing the work.</dd> 
<dt>$obj-&gt;<b>fold</b>( [$length] )</dt> 
<dd>See <b>Mail::Header::fold()</b>.</dd> 
<dt>$obj-&gt;<b>fold_length</b>( [$tag], [$length] )</dt> 
<dd>See <b>Mail::Header::fold_length()</b>.</dd> 
<dt>$obj-&gt;<b>get</b>( $tag, [$tags] )</dt> 
<dd>In LIST context, all fields with the name $tag are returned. In SCALAR context, only the first field which matches the earliest $tag is returned. <b>Mail::Header::get()</b> is called to collect the data.</dd> 
<dt>$obj-&gt;<b>header</b>(\@lines)</dt> 
<dd>See <b>Mail::Header::header()</b>.</dd> 
<dt>$obj-&gt;<b>replace</b>(PAIRS)</dt> 
<dd>The PAIRS are field-name and field-content. For each PAIR, <b>Mail::Header::replace()</b> is called with index 0. If a $field is already in the header, it will be removed first. Do not specified the same field-name twice.</dd>
</dl> <h3>Processing the body</h3>
<dl> 
<dt>$obj-&gt;<b>remove_sig</b>( [$nlines] )</dt> 
<dd>Attempts to remove a user's signature from the body of a message. It does this by looking for a line equal to '-- ' within the last $nlines of the message. If found then that line and all lines after it will be removed. If $nlines is not given a default value of 10 will be used. This would be of most use in auto-reply scripts.</dd> 
<dt>$obj-&gt;<b>sign</b>(%options)</dt> 
<dd>Add your signature to the body. <b>remove_sig()</b> will strip existing signatures first.  <pre> -Option   --Default
  File       undef
  Signature  []
    </pre> </dd>
</dl> <dl> 
<dt>File =&gt; FILEHANDLE</dt> 
<dd>Take from the FILEHANDLE all lines starting from the first &quot;--&quot;.</dd> 
<dt>Signature =&gt; STRING|ARRAY-of-LINES</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>tidy_body</b>()</dt> 
<dd>Removes all leading and trailing lines from the body that only contain white spaces.</dd>
</dl> <h3>High-level functionality</h3>
<dl> 
<dt>$obj-&gt;<b>escape_from</b>()</dt> 
<dd>It can cause problems with some applications if a message contains a line starting with `From ', in particular when attempting to split a folder. This method inserts a leading &quot;`&quot;'&gt; on any line that matches the regular expression &quot;/^&quot;*From/&gt;</dd> 
<dt>$obj-&gt;<b>nntppost</b>( [%options] )</dt> 
<dd>Post an article via NNTP. Requires Net::NNTP to be installed.  <pre> -Option--Default
  Debug   &lt;false&gt;
  Host    &lt;required&gt;
  Port    119
    </pre> </dd>
</dl> <dl> 
<dt>Debug =&gt; BOOLEAN</dt> 
<dd>Debug value to pass to Net::NNTP, see Net::NNTP</dd> 
<dt>Host =&gt; HOSTNAME|Net::NNTP object</dt> 
<dd>Name of NNTP server to connect to, or a Net::NNTP object to use.</dd> 
<dt>Port =&gt; INTEGER</dt> 
<dd>Port number to connect to on remote host</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>reply</b>(%options)</dt> 
<dd>Create a new object with header initialised for a reply to the current object. And the body will be a copy of the current message indented. <p>The &quot;.mailhdr&quot; file in your home directory (if exists) will be read first, to provide defaults.</p>  <pre> -Option  --Default
  Exclude   []
  Indent    '&gt;'
  Keep      []
  ReplyAll  false
    </pre> </dd>
</dl> <dl> 
<dt>Exclude =&gt; ARRAY-of-FIELDS</dt> 
<dd>Remove the listed FIELDS from the produced message.</dd> 
<dt>Indent =&gt; STRING</dt> 
<dd>Use as indentation string. The string may contain &quot;%%&quot; to get a single &quot;%&quot;, %f to get the first from name, %F is the first character of %f, %l is the last name, %L its first character, %n the whole from string, and %I the first character of each of the names in the from string.</dd> 
<dt>Keep =&gt; ARRAY-of-FIELDS</dt> 
<dd>Copy the listed FIELDS from the original message.</dd> 
<dt>ReplyAll =&gt; BOOLEAN</dt> 
<dd>Automatically include all To and Cc addresses of the original mail, excluding those mentioned in the Bcc list.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>send</b>( [$type, [$args...]] )</dt> 
<dd>Send a Mail::Internet message using Mail::Mailer. $type and $args are passed on to <b>Mail::Mailer::new()</b>.</dd> 
<dt>$obj-&gt;<b>smtpsend</b>( [%options] )</dt> 
<dd>Send a Mail::Internet message using direct SMTP to the given ADDRESSES, each can be either a string or a reference to a list of email addresses. If none of &quot;To&quot;, &lt;Cc&gt; or &quot;Bcc&quot; are given then the addresses are extracted from the message being sent. <p>The return value will be a list of email addresses that the message was sent to. If the message was not sent the list will be empty.</p> <p>Requires Net::SMTP and Net::Domain to be installed.</p>  <pre> -Option  --Default
  Bcc       undef
  Cc        undef
  Debug     &lt;false&gt;
  Hello     localhost.localdomain
  Host      $ENV{SMTPHOSTS}
  MailFrom  Mail::Util::mailaddress()
  Port      25
  To        undef
    </pre> </dd>
</dl> <dl> 
<dt>Bcc =&gt; ADDRESSES</dt> 
 
<dt>Cc =&gt; ADDRESSES</dt> 
 
<dt>Debug =&gt; BOOLEAN</dt> 
<dd>Debug value to pass to Net::SMTP, see &lt;Net::SMTP&gt;</dd> 
<dt>Hello =&gt; STRING</dt> 
<dd>Send a HELO (or EHLO) command to the server with the given name.</dd> 
<dt>Host =&gt; HOSTNAME</dt> 
<dd>Name of the SMTP server to connect to, or a Net::SMTP object to use <p>If &quot;Host&quot; is not given then the SMTP host is found by attempting connections first to hosts specified in $ENV{SMTPHOSTS}, a colon separated list, then &quot;mailhost&quot; and &quot;localhost&quot;.</p> </dd> 
<dt>MailFrom =&gt; ADDRESS</dt> 
<dd>The e-mail address which is used as sender. By default, <b>Mail::Util::mailaddress()</b> provides the address of the sender.</dd> 
<dt>Port =&gt; INTEGER</dt> 
<dd>Port number to connect to on remote host</dd> 
<dt>To =&gt; ADDRESSES</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>unescape_from</b>(())</dt> 
<dd>Remove the escaping added by <b>escape_from()</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
