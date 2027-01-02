---
title: "Sendmail::Milter(3)"
name: "sendmail-milter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sendmail-milter/"
description: "Sendmail::Milter – Interface to sendmail's Mail Filter API"
---

<p>Sendmail::Milter – Interface to sendmail's Mail Filter API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sendmail::Milter;
  my %my_milter_callbacks =
  (
        'connect' =&gt;    \&amp;my_connect_callback,
        'helo' =&gt;       \&amp;my_helo_callback,
        'envfrom' =&gt;    \&amp;my_envfrom_callback,
        'envrcpt' =&gt;    \&amp;my_envrcpt_callback,
        'header' =&gt;     \&amp;my_header_callback,
        'eoh' =&gt;        \&amp;my_eoh_callback,
        'body' =&gt;       \&amp;my_body_callback,
        'eom' =&gt;        \&amp;my_eom_callback,
        'abort' =&gt;      \&amp;my_abort_callback,
        'close' =&gt;      \&amp;my_close_callback,
  );
  sub my_connect_callback;
  sub my_helo_callback;
  sub my_envfrom_callback;
  sub my_envrcpt_callback;
  sub my_header_callback;
  sub my_eoh_callback;
  sub my_body_callback;
  sub my_eom_callback;
  sub my_abort_callback;
  sub my_close_callback;
  BEGIN:
  {
        # Get myfilter's connection information
        # from /etc/mail/sendmail.cf
        Sendmail::Milter::auto_setconn("myfilter");
        Sendmail::Milter::register("myfilter",
                \%my_milter_callbacks, SMFI_CURR_ACTS);
        Sendmail::Milter::main();
        # Never reaches here, callbacks are called from Milter.
  }</code></pre><h2>DESCRIPTION</h2>
<p><b>Sendmail::Milter</b> is a Perl extension to sendmail's Mail Filter API (Milter).</p>
<p><b>Note:</b> You need to have a Perl 5.6 or later interpreter built with <b>-Dusethreads</b>.</p> <h2>FUNCTIONS</h2>
<p>Portions of this document come from comments in the <b>libmilter/mfapi.h</b> header file.</p> <h3>Main Functions</h3>
<p><b>Note:</b> No functions are exported. You must call these functions explicitly from the <b>Sendmail::Milter</b> package.</p>
<dl> 
<dt>register NAME, CALLBACKS [, FLAGS]</dt> 
<dd>Registers a mail filter NAME with hash reference CALLBACKS callbacks, and optional capability flags FLAGS. NAME is the same filter name that you would pass to <b>auto_setconn</b>. CALLBACKS is a hash reference that can contain any of the following keys:  <pre>  connect
  helo
  envfrom
  envrcpt
  header
  eoh
  body
  eom
  abort
  close
    </pre> <p>The values for these keys indicate the callback routine that is associated with each Milter callback. The values must be either function names, code references or closures.</p> <p>This function returns nonzero upon success, the undefined value otherwise.</p> <p><b>%Sendmail::Milter::DEFAULT_CALLBACKS</b><b></b> is a hash with default function names for all of the Milter callbacks. The default callback function names are:</p> <p><b>connect_callback</b>, <b>helo_callback</b>, <b>envfrom_callback</b>, <b>envrcpt_callback</b>, <b>header_callback</b>, <b>eoh_callback</b>, <b>body_callback</b>, <b>eom_callback</b>, <b>abort_callback</b>, <b>close_callback</b>.</p> <p>See the section <b>Writing Milter Callbacks</b> for more information on writing the callbacks themselves.</p> <p>For more information on capability flags, see the section <b>Capability Flags</b> in the <b>@EXPORT</b><b></b> section.</p> </dd> 
<dt>main [MAX_INTERPRETERS] [, MAX_REQUESTS]</dt> 
<dd>Starts the mail filter. If successful, this function never returns. Instead, it launches the Milter engine which will call each of the callback routines as appropriate. <p>MAX_INTERPRETERS sets the limit on the maximum number of interpreters that <b>Sendmail::Milter</b> is allowed to create. These interpreters will only be created as the need arises and are not all created at startup. The default value is 0. (No maximum limit)</p> <p>MAX_REQUESTS sets the limit on the maximum number of requests an interpreter will process before being recycled. The default value is 0. (Don't recycle interpreters)</p> <p>This function returns nonzero on success (if a kill was signaled or something), the undefined value otherwise.</p> <p><b>Note:</b> You should have at least registered a callback and set the connection information string before calling this function.</p> </dd> 
<dt>setconn CONNECTION_INFO</dt> 
<dd>Sets the connection information string for the filter. The format of this string is identical to that found in the Milter documentation. Some examples are &quot;local:/var/run/f1.sock&quot;, &quot;inet6:999@localhost&quot;, &quot;inet:3333@localhost&quot;. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd> 
<dt>auto_setconn NAME [, SENDMAIL_CF_FILENAME]</dt> 
<dd>This function automatically sets the connection information by parsing the sendmail .cf file for the appropriate X line containing the connection information for the NAME mail filter and calling <b>setconn</b> if it was successful. It is provided as a helper function and does not exist in the current Milter library. <p><b>Note:</b> This connection information isn't useful for implementing a Milter that resides on a machine that is remote to the machine running sendmail. In those cases, you will want to set the connection information manually with <b>setconn</b>.</p> <p>This function returns nonzero upon success, the undefined value otherwise.</p> <p>SENDMAIL_CF_FILENAME defaults to &quot;/etc/mail/sendmail.cf&quot; if not specified.</p> </dd> 
<dt>auto_getconn NAME [, SENDMAIL_CF_FILENAME]</dt> 
<dd>Similar to <b>auto_setconn</b>, this function parses the sendmail .cf file for the appropriate X line containing the connection information for NAME. It does not, however, call <b>setconn</b>. It only retrieves the connection information. <p>This function returns the connection information string for NAME, or undef on failure.</p> <p>SENDMAIL_CF_FILENAME defaults to &quot;/etc/mail/sendmail.cf&quot; if not specified.</p> </dd> 
<dt>settimeout TIMEOUT</dt> 
<dd>Sets the timeout for reads/writes in the Milter engine. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd> 
<dt>setdbg LEVEL</dt> 
<dd>Sets the debug level for the Milter engine. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd>
</dl> <h3>Writing Milter Callbacks</h3>
<p>Writing Milter callbacks is pretty easy when you're doing simple text processing.</p>
<p>But remember one thing: Each Milter callback could quite possibly run in a different instance of the Perl interpreter.</p>
<p><b>Sendmail::Milter</b> launches multiple persistent Perl interpreters to increase performance (so it doesn't have to startup and shutdown the interpreters constantly). Thus, you can't rely on setting external package variables, global variables, or even running other modules which rely on such things. This will continue to be true while interpreter thread support in Perl is experimental. For more information, see perlfork. Most of that information applies here.</p>
<p>Remember to return one of the <b>SMFIS_*</b> result codes from the callback routine. Remember there can be multiple message body chunks. And remember that only <b>eom_callback</b> is allowed to manipulate the headers, recipients, message body, etc.</p>
<p>See the <b>@EXPORT</b><b></b> section for information on the <b>SMFIS_*</b> result codes.</p>
<p>Here is an example of a <b>connect_callback</b> routine:</p>

<pre>  # External modules are OK, but note the caveats above.
  use Socket;   
  sub connect_callback
  {
        my $ctx = shift;        # The Milter context object.
        my $hostname = shift;   # The connection's host name.
        my $sockaddr_in = shift;
        my ($port, $iaddr) = sockaddr_in($sockaddr_in);
        print &quot;Hostname is: &quot; . $hostname . &quot;\n&quot;;
        # Cool, a printable IP address.
        print &quot;IP Address is: &quot; . inet_ntoa($iaddr) . &quot;\n&quot;;
        return SMFIS_CONTINUE;  # Returning a value is important!
  }
</pre>
<p><b>Note:</b> The $ctx Milter context object is not a true Perl object. It's really a blessed reference to an opaque C structure. Only use the Milter context functions (described in a later section) with this object. (Don't touch it, it's evil.)</p> <h3>Milter Callback Interfaces</h3>
<p>These interfaces closely mirror their Milter callback counterparts, however there are some differences that take advantage of Perl's syntactic sugar.</p>
<p><b>Note:</b> Each callback receives a Milter context object as the first argument. This context object is used in making Milter Context function calls. See <b>Milter Context Functions</b> for more details.</p>
<dl> 
<dt><b>connect_callback</b> CTX, HOSTNAME, SOCKADDR_IN</dt> 
<dd>Invoked on each connection. HOSTNAME is the host domain name, as determined by a reverse lookup on the host address. SOCKADDR_IN is the AF_INET portion of the host address, as determined by a <b><a href="/docs/linux/man/2-getpeername/">getpeername</a>(2)</b> syscall on the SMTP socket. You can use <b>Socket::unpack_sockaddr_in()</b> to unpack it into a port and IP address. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>helo_callback</b> CTX, HELOHOST</dt> 
<dd>Invoked on SMTP HELO/EHLO command. HELOHOST is the value passed to HELO/EHLO command, which should be the domain name of the sending host (but is, in practice, anything the sending host wants to send). <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>envfrom_callback</b> CTX, ARG1, ARG2, ..., ARGn</dt> 
<dd>Invoked on envelope from. ARG1, ARG2, ... ARGn are SMTP command arguments. ARG1 is guaranteed to be the sender address. Later arguments are the ESMTP arguments. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>envrcpt_callback</b> CTX, ARG1, ARG2, ..., ARGn</dt> 
<dd>Invoked on each envelope recipient. ARG1, ARG2, ... ARGn are SMTP command arguments. ARG1 is guaranteed to be the recipient address. Later arguments are the ESMTP arguments. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>header_callback</b> CTX, FIELD, VALUE</dt> 
<dd>Invoked on each message header. The content of the header may have folded white space (that is, multiple lines with following white space) included. FIELD is the header field name, VALUE is the header field value. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>eoh_callback</b> CTX</dt> 
<dd>Invoked at end of header. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>body_callback</b> CTX, BODY, LEN</dt> 
<dd>Invoked for each body chunk. There may be multiple body chunks passed to the filter. End-of-lines are represented as received from SMTP (normally Carriage-Return/Line-Feed). BODY contains the body data, LEN contains the length of the body data. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>eom_callback</b> CTX</dt> 
<dd>Invoked at end of message. This routine can perform special operations such as modifying the message header, body, or envelope. See the section on <b>eom_callback</b> in <b>Milter Context Functions</b>. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>abort_callback</b> CTX</dt> 
<dd>Invoked if message is aborted outside of the control of the filter, for example, if the SMTP sender issues an RSET command. If <b>abort_callback</b> is called, <b>eom_callback</b> will not be called and vice versa. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd> 
<dt><b>close_callback</b> CTX</dt> 
<dd>Invoked at end of the connection. This is called on close even if the previous mail transaction was aborted. <p>This callback should return one of the <b>SMFIS_*</b> result codes.</p> </dd>
</dl> <h3>Milter Context Functions</h3>
<p>These routines are object methods that are part of the <b>Sendmail::Milter::Context</b> pseudo-package for use by <b>Sendmail::Milter</b> callback functions. Any attempts to use them without a properly blessed Milter context object will fail miserably. Please see restrictions on when these routines may be called.</p>
<p><b>Context routines available to all Milter callback functions:</b></p>
<p>These functions are available to all types of Milter callback functions. It is worth noting that passing connection-private data by reference is probably more efficient than passing by value.</p>
<dl> 
<dt><b>$ctx</b><b></b>-&gt;setpriv DATA</dt> 
<dd>Each <b>$ctx</b><b></b> can contain connection-private data (specific to an SMTP connection). This routine can be used to allocate this private data. Calling this function with DATA set to the undefined value will clear Milter's pointer to this private data. You should always do this to decrement the private data's reference count. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd> 
<dt><b>$ctx</b><b></b>-&gt;getpriv</dt> 
<dd>Each <b>$ctx</b><b></b> can contain connection-private data (specific to an SMTP connection). This routine can be used to retrieve this private data. <p>This function returns a scalar containing <b>$ctx</b><b></b>'s private data.</p> </dd> 
<dt><b>$ctx</b><b></b>-&gt;getsymval SYMNAME</dt> 
<dd>Additional information is passed in to the vendor filter routines using symbols. Symbols correspond closely to sendmail macros. The symbols defined depend on the context. SYMNAME is the name of the symbol to access. <p>This function returns the value of the symbol name SYMNAME.</p> </dd> 
<dt><b>$ctx</b><b></b>-&gt;setreply RCODE, XCODE, MESSAGE</dt> 
<dd>Set the specific reply code to be used in response to the active command. If not specified, a generic reply code is used. RCODE is the three-digit (<b>RFC 821</b>) SMTP reply code to be returned, e.g. 551. XCODE is the extended (<b>RFC 2034</b>) reply code, e.g., 5.7.6. MESSAGE is the text part of the SMTP reply. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd>
</dl>
<p><b>Context routines available only to the eom_callback function:</b></p>
<p>The <b>eom_callback</b> Milter callback is called at the end of a message (essentially, after the final DATA dot). This routine can call some special routines to modify the envelope, header, or body of the message before the message is enqueued. These routines must not be called from any vendor routine other than <b>eom_callback</b>.</p>
<dl> 
<dt><b>$ctx</b><b></b>-&gt;addheader FIELD, VALUE</dt> 
<dd>Add a header to the message. FIELD is the header field name. VALUE is the header field value. This header is not passed to other filters. It is not checked for standards compliance; the mail filter must ensure that no protocols are violated as a result of adding this header. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd> 
<dt><b>$ctx</b><b></b>-&gt;chgheader FIELD, INDEX, VALUE</dt> 
<dd>Change/delete a header in the message. FIELD is the header field name. INDEX is the Nth occurence of the header field name. VALUE is the new header field value (empty for delete header). It is not checked for standards compliance; the mail filter must ensure that no protocols are violated as a result of adding this header. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd> 
<dt><b>$ctx</b><b></b>-&gt;addrcpt RCPT</dt> 
<dd>Add a recipient to the envelope. RCPT is the recipient to be added. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd> 
<dt><b>$ctx</b><b></b>-&gt;delrcpt RCPT</dt> 
<dd>Delete a recipient from the envelope. RCPT is the envelope recipient to be deleted. This should be in exactly the same form passed to <b>envrcpt_callback</b> or the address may not be deleted. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd> 
<dt><b>$ctx</b><b></b>-&gt;replacebody DATA</dt> 
<dd>Replace the body of the message. DATA is the scalar containing the block of message body information to insert. This routine may be called multiple times if the body is longer than convenient to send in one call. End of line should be represented as Carriage-Return/Line Feed. <p>This function returns nonzero upon success, the undefined value otherwise.</p> </dd>
</dl> <h2>@EXPORT</h2>
<p><b>Sendmail::Milter</b> exports the following constants:</p> <h3>Callback Result Codes</h3>
<p>These are the possible result codes that may be returned by the Milter callback functions. If you do not specify a return value, <b>Sendmail::Milter</b> will send a default result code of <b>SMFIS_CONTINUE</b> back to Milter.</p>
<dl> 
<dt>SMFIS_CONTINUE</dt> 
<dd>Continue processing message/connection</dd> 
<dt>SMFIS_REJECT</dt> 
<dd>Reject the message/connection. No further routines will be called for this message (or connection, if returned from a connection-oriented routine).</dd> 
<dt>SMFIS_DISCARD</dt> 
<dd>Accept the message, but silently discard the message. No further routines will be called for this message. This is only meaningful from message-oriented routines.</dd> 
<dt>SMFIS_ACCEPT</dt> 
<dd>Accept the message/connection. No further routines will be called for this message (or connection, if returned from a connection-oriented routine; in this case, it causes all messages on this connection to be accepted without filtering).</dd> 
<dt>SMFIS_TEMPFAIL</dt> 
<dd>Return a temporary failure, i.e., the corresponding SMTP command will return a 4xx status code. In some cases this may prevent further routines from being called on this message or connection, although in other cases (e.g., when processing an envelope recipient) processing of the message will continue.</dd>
</dl> <h3>Capability Flags</h3>
<p>These are possible capability flags for what a mail filter can do. Normally, you should specify each capability explicitly as needed.</p>
<dl> 
<dt>SMFIF_ADDHDRS</dt> 
<dd>Allows a mail filter to add headers.</dd> 
<dt>SMFIF_CHGBODY</dt> 
<dd>Allows a mail filter to change the message body.</dd> 
<dt>SMFIF_ADDRCPT</dt> 
<dd>Allows a mail filter to add recipients.</dd> 
<dt>SMFIF_DELRCPT</dt> 
<dd>Allows a mail filter to delete recipients.</dd> 
<dt>SMFIF_CHGHDRS</dt> 
<dd>Allows a mail filter to change headers.</dd> 
<dt>SMFIF_MODBODY</dt> 
<dd>Allows a mail filter to change the message body. (Provided only for backwards compatibility)</dd>
</dl> <h3>Capability Flag Sets</h3>
<p>These provide sets of capability flags that indicate all of the capabilities in a particular version of Milter. <b>SMFI_CURR_ACTS</b> is set to the capabilities in the current version of Milter.</p>
<dl> 
<dt>SMFI_CURR_ACTS</dt> 
<dd>Enables the set of capabilities available to mail filters in the current version of Milter.</dd> 
<dt>SMFI_V1_ACTS</dt> 
<dd>Enables the set of capabilities available to mail filters in V1 of Milter.</dd> 
<dt>SMFI_V2_ACTS</dt> 
<dd>Enables the set of capabilities available to mail filters in V2 of Milter.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Appending a line to the message body</h3>
<pre>  use Sendmail::Milter;
  my %my_milter_callbacks =
  (
        'eoh' =&gt;        \&amp;my_eoh_callback,
        'body' =&gt;       \&amp;my_body_callback,
        'eom' =&gt;        \&amp;my_eom_callback,
        'abort' =&gt;      \&amp;my_abort_callback,
  );
  sub my_eoh_callback
  {
        my $ctx = shift;
        my $body = &quot;&quot;;
        $ctx-&gt;setpriv(\$body);
        return SMFIS_CONTINUE;
  }
  sub my_body_callback
  {
        my $ctx = shift;
        my $body_chunk = shift;
        my $body_ref = $ctx-&gt;getpriv();
        ${$body_ref} .= $body_chunk;
        # This is crucial, the reference to the body may have
        # changed.
        $ctx-&gt;setpriv($body_ref);
        return SMFIS_CONTINUE;
  }
  sub my_eom_callback
  {
        my $ctx = shift;
        my $body_ref = $ctx-&gt;getpriv();
        # Note: This doesn't support messages with MIME data.
        ${$body_ref} .= &quot;---&gt; Append me to this message body!\n&quot;;
        $ctx-&gt;replacebody(${$body_ref});
        $ctx-&gt;setpriv(undef);
        return SMFIS_ACCEPT;
  }
  sub my_abort_callback
  {
        my $ctx = shift;
        $ctx-&gt;setpriv(undef);
        return SMFIS_CONTINUE;
  }
  # The following code does not necessarily need to be in a
  # BEGIN block. It just looks funny without it. :)
  BEGIN:
  {
        Sendmail::Milter::auto_setconn(&quot;myfilter&quot;);
        Sendmail::Milter::register(&quot;myfilter&quot;,
                \%my_milter_callbacks, SMFI_CURR_ACTS);
        Sendmail::Milter::main();
        # Never reaches here, callbacks are called from Milter.
  }
</pre>
<p>See the <b>test.pl</b> sample test case for more callback examples.</p> <h2>AUTHOR</h2>
<p>Charles Ying, cying@cpan.org.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2001 Charles Ying. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as sendmail itself.</p>
<p>The interpreter pools portion (found in the intpools.c, intpools.h, and test.pl files) of this code is also available under the same terms as perl itself.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>sendmail</b>(8).</p>
