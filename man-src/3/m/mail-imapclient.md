---
title: "Mail::IMAPClient(3)"
name: "mail-imapclient"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-imapclient/"
description: "Mail::IMAPClient – An IMAP Client API"
---

<p>Mail::IMAPClient – An IMAP Client API</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::IMAPClient;
  my $imap = Mail::IMAPClient-&gt;new(
    Server   =&gt; 'localhost',
    User     =&gt; 'username',
    Password =&gt; 'password',
    Ssl      =&gt; 1,
    Uid      =&gt; 1,
  );
  my $folders = $imap-&gt;folders
    or die "List folders error: ", $imap-&gt;LastError, "\n";
  print "Folders: @$folders\n";
  $imap-&gt;select( $Opt{folder} )
    or die "Select '$Opt{folder}' error: ", $imap-&gt;LastError, "\n";
  $imap-&gt;fetch_hash("FLAGS", "INTERNALDATE", "RFC822.SIZE")
    or die "Fetch hash '$Opt{folder}' error: ", $imap-&gt;LastError, "\n";
  $imap-&gt;logout
    or die "Logout error: ", $imap-&gt;LastError, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods implementing the IMAP protocol to support interacting with IMAP message stores.</p>
<p>The module is used by constructing or instantiating a new IMAPClient object via the &quot;new&quot; constructor method. Once the object has been instantiated, the &quot;connect&quot; method is either implicitly or explicitly called. At that point methods are available that implement the IMAP client commands as specified in <b>RFC3501</b>. When processing is complete, the &quot;logout&quot; object method should be called.</p>
<p>This documentation is not meant to be a replacement for RFC3501 nor any other IMAP related RFCs.</p>
<p>Note that this documentation uses the term <i>folder</i> in place of RFC3501's use of <i>mailbox</i>. This documentation reserves the use of the term <i>mailbox</i> to refer to the set of folders owned by a specific IMAP id.</p> <h3>Connection State</h3>
<p>RFC3501 defines four possible states for an IMAP connection: not authenticated, authenticated, selected, and logged out. These correspond to the IMAPClient constants &quot;Connected&quot;, &quot;Authenticated&quot;, &quot;Selected&quot;, and &quot;Unconnected&quot;, respectively. These constants can be used in conjunction with the &quot;Status&quot; method to determine the status of an IMAPClient object and its underlying IMAP session.</p>
<p>Note that an IMAPClient object can be in the &quot;Unconnected&quot; state both before a server connection is made and after it has ended. This differs slightly from RFC3501, which does not define a pre-connection status. For a discussion of the methods available for examining the IMAPClient object's status, see the section labeled &quot;Status Methods&quot;, below.</p> <h3>Advanced Authentication Mechanisms</h3>
<p>RFC3501 defines two commands for authenticating to an IMAP server:</p>
<dl> 
<dt>LOGIN</dt> 
<dd>LOGIN is for plain text authentication.</dd> 
<dt>AUTHENTICATE</dt> 
<dd>AUTHENTICATE for more advanced and/or secure authentication mechanisms.</dd>
</dl>
<p>Mail::IMAPClient supports the following AUTHENTICATE mechanisms:</p>
<dl> 
<dt>DIGEST-MD5</dt> 
<dd>DIGEST-MD5 authentication requires the Authen::SASL and Digest::MD5 modules. See also &quot;Authuser&quot;.</dd> 
<dt>CRAM-MD5</dt> 
<dd>CRAM-MD5 requires the Digest::HMAC_MD5 module.</dd> 
<dt>PLAIN (SASL)</dt> 
<dd>PLAIN (SASL) authentication allows the optional use of the &quot;Proxy&quot; parameter. RFC 4616 documents this syntax for SASL PLAIN:  <pre>  message = [authzid] UTF8NUL authcid UTF8NUL passwd
    </pre> <p>When &quot;Proxy&quot; is defined, &quot;User&quot; is used as 'authzid' and &quot;Proxy&quot; is used as 'authcid'. Otherwise, &quot;User&quot; is used as 'authcid'.</p> </dd> 
<dt>NTLM</dt> 
<dd>NTLM authentication requires the Authen::NTLM module. See also &quot;Domain&quot;.</dd>
</dl> <h3>Errors</h3>
<p>If you attempt an operation that results in an error, then you can retrieve the text of the error message by using the &quot;LastError&quot; method. However, the &quot;LastError&quot; method is an object method (not a class method) and can only be used once an object is successfully created. In cases where an object is not successfully created the $@ variable is set with an error message.</p>
<p>Mail::IMAPClient resets $@ and &quot;LastError&quot; to undef before most IMAP requests, so the values only have a short lifespan. &quot;LastError&quot; will always contain error info from the last error, until another error is encountered, another IMAP command is issued or it is explicitly cleared.</p>
<p>Please note that the use of $@ is subject to change in the future release so it is best to use &quot;LastError&quot; for error checking once a Mail::IMAPClient object has been created.</p>
<p>Errors in the &quot;new&quot; method can prevent your object from ever being created. If the &quot;Server&quot;, &quot;User&quot;, and &quot;Password&quot; parameters are supplied to &quot;new&quot;, it will attempt to call &quot;connect&quot; and &quot;login&quot;. Any of these methods could fail and cause the &quot;new&quot; method call to return &quot;undef&quot; and leaving the variable $@ is set to an error message.</p>
<p>WARNING: (due to historical API behavior) on errors, many methods may return undef regardless of LIST/SCALAR context. Therefore, it may be wise to use most methods in a scalar context. Regardless, check &quot;LastError&quot; for details on errors.</p> <h3>Transactions</h3>
<p>RFC3501 requires that each line in an IMAP conversation be prefixed with a tag. A typical conversation consists of the client issuing a tag-prefixed command string, and the server replying with one of more lines of output. Those lines of output will include a command completion status code prefixed by the same tag as the original command string.</p>
<p>The IMAPClient module uses a simple counter to ensure that each client command is issued with a unique tag value. This tag value is referred to by the IMAPClient module as the transaction number. A history is maintained by the IMAPClient object documenting each transaction. The &quot;Transaction&quot; method returns the number of the last transaction, and can be used to retrieve lines of text from the object's history.</p>
<p>The &quot;Clear&quot; parameter is used to control the size of the session history so that long-running sessions do not eat up unreasonable amounts of memory. See the discussion of &quot;Clear&quot; parameter for more information.</p>
<p>The &quot;Report&quot; transaction returns the history of the entire IMAP session since the initial connection or for the last &quot;Clear&quot; transactions. This provides a record of the entire conversation, including client command strings and server responses, and is a wonderful debugging tool as well as a useful source of raw data for custom parsing.</p> <h2>CLASS METHODS</h2>
<p>There are a couple of methods that can be invoked as class methods. Generally they can be invoked as an object method as well. Note that if the &quot;new&quot; method is called as an object method, the object returned is identical to what have would been returned if &quot;new&quot; had been called as a class method. It doesn't give you a copy of the original object.</p> <h3>new</h3>
<p>Example:</p>

<pre>  my $imap = Mail::IMAPClient-&gt;new(%args)
    or die &quot;new failed: $@\n&quot;;
</pre>
<p>The &quot;new&quot; method creates a new instance of an IMAPClient object.</p>
<p>If the &quot;Server&quot; parameter is passed as an argument to <b>new</b>, then <b>new</b> will implicitly call the &quot;connect&quot; method, placing the new object in the <i>Connected</i> state. If &quot;User&quot; and &quot;Password&quot; values are also provided, then &quot;connect&quot; will in turn call &quot;login&quot;, and the resulting object will be returned from <b>new</b> in the <i>Authenticated</i> state.</p>
<p>If the &quot;Server&quot; parameter is not supplied then the IMAPClient object is created in the <i>Unconnected</i> state.</p>
<p>If the <b>new</b> method is passed arguments then those arguments will be treated as a list of key=&gt;value pairs. The key should be one of the parameters as documented under &quot;Parameters&quot; below.</p>
<p>Here are some examples:</p>

<pre>  use Mail::IMAPClient;
  
  # returns an unconnected Mail::IMAPClient object:
  my $imap = Mail::IMAPClient-&gt;new;
  # ...
  # intervening code using the 1st object, then:
  # (returns a new, authenticated Mail::IMAPClient object)
  $imap = Mail::IMAPClient-&gt;new(
      Server   =&gt; $host,
      User     =&gt; $id,
      Password =&gt; $pass,
      Clear    =&gt; 5,   # Unnecessary since '5' is the default
      # ...            # Other key=&gt;value pairs go here
  ) or die &quot;Cannot connect to $host as $id: $@&quot;;
</pre>
<p>See also &quot;Parameters&quot;, &quot;connect&quot; and &quot;login&quot; for more information on how to manually connect and login after <b>new</b>.</p> <h3>Quote</h3>
<p>Example:</p>

<pre>  $imap-&gt;search( HEADER =&gt; 'Message-id' =&gt; \$imap-&gt;Quote($msg_id) );
</pre>
<p>The <b>Quote</b> method accepts a value as an argument and returns its argument as a correctly quoted string or a literal string. Since version 3.17 Mail::IMAPClient automatically quotes search arguments we use a SCALARREF so search will not modify or re-quote the value returned by <b>Quote</b>.</p>
<p>Note this method should not be used on folder names for Mail::IMAPClient methods, since methods that accept folder names as an argument will quote the folder name arguments automatically.</p>
<p>If you are getting unexpected results when running methods with values that have (or might have) embedded spaces, double quotes, braces, or parentheses, then calling <b>Quote</b> may be necessary. This method should <b>not</b> be used with arguments that are wrapped in quotes or parens if those quotes or parens are required by RFC3501. For example, if the RFC requires an argument in this format:</p>

<pre>  ( argument )
</pre>
<p>and the argument is (or might be) &quot;pennies (from heaven)&quot;, then one could use:</p>

<pre>  $argument = &quot;(&quot; . $imap-&gt;Quote($argument) . &quot;)&quot;
</pre>
<p>Of course, the fact that sometimes these characters are sometimes required delimiters is precisely the reason you must quote them when they are <i>not</i> delimiting.</p>
<p>However, there are times when a method fails unexpectedly and may require the use of <b>Quote</b> to work. Should this happen, you can probably file a bug/enhancement request for Mail::IMAPClient to safeguard the particular call/case better.</p>
<p>An example is RFC822 Message-id's, which <i>usually</i> don't contain quotes or parens. When dealing with these it is usually best to take proactive, defensive measures from the very start and use <b>Quote</b>.</p> <h3>Range</h3>
<p>Example:</p>

<pre>  my $parsed = $imap-&gt;parse_headers(
      $imap-&gt;Range( $imap-&gt;messages ), &quot;Date&quot;, &quot;Subject&quot;
  );
</pre>
<p>The <b>Range</b> method will condense a list of message sequence numbers or message UID's into the most compact format supported by RFC3501. It accepts one or more arguments, each of which can be:</p>
<dl> 
<dt>a) a message number,</dt> 
 
<dt>b) a comma-separated list of message numbers,</dt> 
 
<dt>c) a colon-separated range of message numbers (i.e. &quot;$begin:$end&quot;)</dt> 
 
<dt>d) a combination of messages and message ranges, separated by commas (i.e. 1,3,5:8,10), or</dt> 
 
<dt>e) a reference to an array whose elements are like <i>a)</i> through <i>d)</i>.</dt> 

</dl>
<p>The <b>Range</b> method returns a Mail::IMAPClient::MessageSet object. The object uses overload and if treated as a string it will act like a string. This means you can ignore its objectivity and just treat it like a string whose value is your message set expressed in compact format.</p>
<p>This method provides an easy way to add or remove messages from a message set.</p>
<p>For more information see Mail::IMAPClient::MessageSet.</p> <h3>Rfc3501_date</h3>
<p>Example:</p>

<pre>  $Rfc3501_date = $imap-&gt;Rfc3501_date($seconds);
  # or:
  $Rfc3501_date = Mail::IMAPClient-&gt;Rfc3501_date($seconds);
</pre>
<p>The <b>Rfc3501_date</b> method accepts one input argument, a number of seconds since the epoch date. It returns an RFC3501 compliant date string for that date (as required in date-related arguments to SEARCH, such as &quot;since&quot;, &quot;before&quot;, etc.).</p> <h3>Rfc3501_datetime</h3>
<p>Example:</p>

<pre>  $date = $imap-&gt;Rfc3501_datetime($seconds);
  # or:
  $date = Mail::IMAPClient-&gt;Rfc3501_datetime($seconds);
</pre>
<p>The <b>Rfc3501_datetime</b> method accepts one or two arguments: a obligatory timestamp and an optional zone. The zone shall be formatted as &quot;[+-]\d{4}&quot;, and defaults to +0000. The timestamp follows the definition of the output of the platforms specific &quot;time&quot;, usually in seconds since Jan 1st 1970. However, you have to correct the number yourself for the zone.</p> <h3>Rfc822_date</h3>
<p>Example:</p>

<pre>  $Rfc822_date = $imap-&gt;Rfc822_date($seconds);
  # or:
  $Rfc822_date = Mail::IMAPClient-&gt;Rfc822_date($seconds);
</pre>
<p>The <b>Rfc822_date</b> method accepts one input argument, a number of seconds since the epoch date. It returns an RFC822 compliant date string for that date (without the 'Date:' prefix). Useful for putting dates in message strings before calling &quot;append&quot;, &quot;search&quot;, etc.</p> <h3>Strip_cr</h3>
<p>Examples:</p>

<pre>  my $stripped = $imap-&gt;Strip_cr($string);
  # or:
  my @list = $imap-&gt;some_imap_method;
  @list = $imap-&gt;Strip_cr(@list);
  # or:
  my $list = [ $imap-&gt;some_imap_method ];   # returns an array ref
  $list = $imap-&gt;Strip_cr($list);
</pre>
<p>The <b>Strip_cr</b> method strips carriage returns from input and returns the new string to the caller. This method accepts one or more lines of text as arguments, and returns those lines with all &lt;CR&gt;&lt;LF&gt; sequences changed to &lt;LF&gt;. Any input argument with no carriage returns is returned unchanged. If the first argument (not counting the class name or object reference) is an array reference, then members of that array are processed as above and subsequent arguments are ignored. If the method is called in scalar context then an array reference is returned instead of an array of results.</p>
<p>NOTE: <b>Strip_cr</b> does not remove new line characters.</p> <h2>OBJECT METHODS</h2>
<p>Object methods must be invoked against objects created via the &quot;new&quot; method and cannot be invoked as class methods.</p>
<p>There object methods typically fall into one of two categories. There are mailbox methods which participate in the IMAP session's conversation (i.e. they issue IMAP client commands) and object control methods which do not result in IMAP commands but which may affect later commands or provide details of previous ones.</p>
<p>This object control methods can be further broken down into two types, Parameter accessor methods, which affect the behavior of future mailbox methods, and &quot;Status Methods&quot;, which report on the affects of previous mailbox methods.</p>
<p>Methods that do not result in new IMAP client commands being issued (such as the &quot;Transaction&quot;, &quot;Status&quot;, and &quot;History&quot; methods) all begin with an uppercase letter, to distinguish them from methods that do correspond to IMAP client commands. Class methods and eponymous parameter methods likewise begin with an uppercase letter because they also do not correspond to an IMAP client command.</p>
<p>As a general rule, mailbox control methods return &quot;undef&quot; on failure and something besides &quot;undef&quot; when they succeed. This rule is modified in the case of methods that return search results. When called in a list context, searches that do not find matching results return an empty list. When called in a scalar context, searches with no hits return 'undef' instead of an array reference. If you want to know why you received no hits, you should check &quot;LastError&quot; or $@, which will be empty if the search was successful but had no matching results but populated with an error message if the search encountered a problem (such as invalid parameters).</p>
<p>A number of IMAP commands do not have corresponding Mail::IMAPClient methods. Patches are welcome. In the pre-2.99 releases of this module, they were automatically created (AUTOLOAD), but that was very error-prone and stalled the progress of this module.</p> <h2>Mailbox Control Methods</h2> <h3>append</h3>
<p>Example:</p>

<pre>  my $uid_or_true = $imap-&gt;append( $folder, $msgtext )
    or die &quot;Could not append: &quot;, $imap-&gt;LastError;
</pre>
<p>WARNING: This method may be deprecated in the future, consider using &quot;append_string&quot; instead of this method.</p>
<p>The <b>append</b> method adds a message to the specified folder. See &quot;append_string&quot; for details as it is effectively an alias for that method.</p>
<p>DEPRECATED BEHAVIOR: Additional arguments are added to the message text, separated with &lt;CR&gt;&lt;LF&gt;.</p> <h3>append_string</h3>
<p>Example:</p>

<pre>   # brackets indicate optional arguments (not array refs):
   my $uidort = $imap-&gt;append_string( $folder, $msgtext [,$flags [,$date ] ] )
       or die &quot;Could not append_string: &quot;, $imap-&gt;LastError;
</pre>
<p>Arguments:</p>
<dl> 
<dt>$folder</dt> 
<dd>the name of the folder to append the message to</dd> 
<dt>$msgtext</dt> 
<dd>the message text (including headers) of the message</dd> 
<dt>$flags</dt> 
<dd>An optional list of flags to set. The list must be specified as a space-separated list of flags, including any backslashes that may be necessary and optionally enclosed by parenthesis.</dd> 
<dt>$date</dt> 
<dd>An optional RFC3501 date argument to set as the internal date. It should be in the format described for <i>date_time</i> fields in RFC3501, i.e. &quot;dd-Mon-yyyy hh:mm:ss +0000&quot;. <p>If you want to specify a date/time but you don't want any flags then specify <i>undef</i> as the third ($flags) argument.</p> </dd>
</dl>
<p>Returns:</p>
<dl> 
<dt>error: undef</dt> 
<dd>On error, undef can be returned regardless of LIST/SCALAR context. Check &quot;LastError&quot; for details.</dd> 
<dt>success: UID or $imap</dt> 
<dd>With UIDPLUS the UID of the new message is returned otherwise a true value (currently $self) is returned.</dd>
</dl>
<p>To protect against &quot;bare newlines&quot;, <b>append</b> will insert a carriage return before any newline that is &quot;bare&quot;.</p> <h3>append_file</h3>
<p>Example:</p>

<pre>  my $new_msg_uid = $imap-&gt;append_file(
      $folder,
      $file,
      [ undef, $flags, $date ] # optional
  ) or die &quot;Could not append_file: &quot;, $imap-&gt;LastError;
</pre>
<p>The <b>append_file</b> method adds a message to the specified folder. Note: The brackets in the example indicate optional arguments; they do not mean that the argument should be an array reference.</p>
<p>Arguments:</p>
<dl> 
<dt>$folder</dt> 
<dd>the name of the folder to append the message to</dd> 
<dt>$file</dt> 
<dd>a filename, filehandle or SCALAR reference which holds an RFC822-formatted message</dd> 
<dt>undef</dt> 
<dd>a deprecated argument used as a place holder for backwards compatibility</dd> 
<dt>$flags</dt> 
<dd>The optional argument is handled the same as append_string.</dd> 
<dt>$date</dt> 
<dd>The optional argument is handled the same as append_string (RFC3501 date), with the exception that if $date is &quot;1&quot; (one) then the modification time (mtime) of the file will be used.</dd>
</dl>
<p>Returns:</p>
<dl> 
<dt>error: undef</dt> 
<dd>On error, undef can be returned regardless of LIST/SCALAR context. Check &quot;LastError&quot; for details.</dd> 
<dt>success: UID or $imap</dt> 
<dd>With UIDPLUS the UID of the new message is returned otherwise a true value (currently $self) is returned.</dd>
</dl>
<p>To protect against &quot;bare newlines&quot;, <b>append_file</b> will insert a carriage return before any newline that is &quot;bare&quot;.</p>
<p>The <b>append_file</b> method provides a mechanism for allowing large messages to be appended without holding the whole file in memory.</p>
<p>Version note: In 2.x an optional third argument to use for &quot;input_record_separator&quot; was allowed, however this argument is ignored/not supported as of 3.x.</p> <h3>authenticate</h3>
<p>Example:</p>

<pre>  $imap-&gt;authenticate( $authentication_mechanism, $coderef )
    or die &quot;Could not authenticate: &quot;, $imap-&gt;LastError;
</pre>
<p>This method implements the AUTHENTICATE IMAP client command. It can be called directly or may be called by &quot;login&quot; if the &quot;Authmechanism&quot; parameter is set to anything except 'LOGIN'.</p>
<p>The <b>authenticate</b> method accepts two arguments, an authentication type to be used (ie CRAM-MD5) and a code or subroutine reference to execute to obtain a response. The <b>authenticate</b> method assumes that the authentication type specified in the first argument follows a challenge-response flow. The <b>authenticate</b> method issues the IMAP Client AUTHENTICATE command and receives a challenge from the server. That challenge (minus any tag prefix or enclosing '+' characters but still in the original base64 encoding) is passed as the only argument to the code or subroutine referenced in the second argument. The return value from the 2nd argument's code is written to the server as is, except that a &lt;CR&gt;&lt;LF&gt; sequence is appended if necessary.</p>
<p>If one or both of the arguments are not specified in the call to <b>authenticate</b> but their corresponding parameters have been set (&quot;Authmechanism&quot; and &quot;Authcallback&quot;, respectively) then the parameter values are used. Arguments provided to the method call however will override parameter settings.</p>
<p>If you do not specify a second argument and you have not set the &quot;Authcallback&quot; parameter, then the first argument must be one of the authentication mechanisms for which Mail::IMAPClient has built in support.</p>
<p>See also the &quot;login&quot; method, which is the simplest form of authentication defined by RFC3501.</p> <h3>before</h3>
<p>Example:</p>

<pre>  my @msgs = $imap-&gt;before($Rfc3501_date)
    or warn &quot;No messages found before $Rfc3501_date.\n&quot;;
</pre>
<p>The <b>before</b> method works just like the &quot;since&quot; method, below, except it returns a list of messages whose internal system dates are before the date supplied as the argument to the <b>before</b> method.</p> <h3>body_string</h3>
<p>Example:</p>

<pre>  my $string = $imap-&gt;body_string($msgId)
    or die &quot;body_string failed: &quot;, $imap-&gt;LastError;
</pre>
<p>The <b>body_string</b> method accepts a message sequence number (or a message UID, if the &quot;Uid&quot; parameter is set to true) as an argument and returns the message body as a string. The returned value contains the entire message in one scalar variable, without the message headers.</p> <h3>bodypart_string</h3>
<p>Example:</p>

<pre>  my $string = $imap-&gt;bodypart_string(
      $msgid, $part_number, $length, $offset
  ) or die &quot;Could not get bodypart string: &quot;, $imap-&gt;LastError;
</pre>
<p>The <b>bodypart_string</b> method accepts a message sequence number (or a message UID, if the &quot;Uid&quot; parameter is set to true) and a body part as arguments and returns the message part as a string. The returned value contains the entire message part (or, optionally, a portion of the part) in one scalar variable.</p>
<p>If an optional third argument is provided, that argument is the number of bytes to fetch. (The default is the whole message part.) If an optional fourth argument is provided then that fourth argument is the offset into the part at which the fetch should begin. The default is offset zero, or the beginning of the message part.</p>
<p>If you specify an offset without specifying a length then the offset will be ignored and the entire part will be returned.</p>
<p><b>bodypart_string</b> will return &quot;undef&quot; if it encounters an error.</p> <h3>capability</h3>
<p>Example:</p>

<pre>  my $features = $imap-&gt;capability
    or die &quot;Could not determine capability: &quot;, $imap-&gt;LastError;
</pre>
<p>The <b>capability</b> method returns an array (or arrayref in scalar context) of capabilities as returned by the CAPABILITY IMAP client command. If the CAPABILITY IMAP client command fails for any reason then the <b>capability</b> method will return &quot;undef&quot;. Supported capabilities are cached by the client, however, this cache is deleted after a connection is set to <i>Authenticated</i> and when &quot;starttls&quot; is called.</p>
<p>See also &quot;has_capability&quot;.</p> <h3>close</h3>
<p>Example:</p>

<pre>  $imap-&gt;close or die &quot;Could not close: $@\n&quot;;
</pre>
<p>The <b>close</b> method is used to close the currently selected folder via the CLOSE IMAP client command. According to RFC3501, the CLOSE command performs an implicit EXPUNGE, which means that any messages that are flagged as <i>\Deleted</i> (i.e. with the &quot;delete_message&quot; method) will now be deleted. If you haven't deleted any messages then <b>close</b> can be thought of as an &quot;unselect&quot;.</p>
<p>Note: this closes the currently selected folder, not the IMAP session.</p>
<p>See also &quot;delete_message&quot;, &quot;expunge&quot;, and RFC3501.</p> <h3>compress</h3>
<p>Example:</p>

<pre>  $imap-&gt;compress or die &quot;Could not enable RFC4978 compression: $@\n&quot;;
</pre>
<p>The <b>compress</b> method accepts no arguments. This method is used to instruct the server to use the DEFLATE (RFC1951) compression extension. See the &quot;Compress&quot; attribute for how to specify arguments for use during the initialization process.</p>
<p>Version note: method added in Mail::IMAPClient 3.30</p> <h3>connect</h3>
<p>Example:</p>

<pre>  $imap-&gt;connect or die &quot;Could not connect: $@\n&quot;;
</pre>
<p>The <b>connect</b> method connects an imap object to the server. It returns &quot;undef&quot; if it fails to connect for any reason. If values are available for the &quot;User&quot; and &quot;Password&quot; parameters at the time that <b>connect</b> is invoked, then <b>connect</b> will call the &quot;login&quot; method after connecting and return the result of the &quot;login&quot; method to <b>connect</b>'s caller. If either or both of the &quot;User&quot; and &quot;Password&quot; parameters are unavailable but the connection to the server succeeds then <b>connect</b> returns a pointer to the IMAPClient object.</p>
<p>The &quot;Server&quot; parameter must be set (either during &quot;new&quot; method invocation or via the &quot;Server&quot; object method) before invoking <b>connect</b>. When the parameter is an absolute file path, an UNIX socket will get opened. If the &quot;Server&quot; parameter is supplied to the &quot;new&quot; method then <b>connect</b> is implicitly called during object construction.</p>
<p>The <b>connect</b> method sets the state of the object to &quot;Connected&quot; if it successfully connects to the server. It returns &quot;undef&quot; on failure.</p> <h3>copy</h3>
<p>Example:</p>

<pre>  # Here brackets indicate optional arguments:
  my $uidList = $imap-&gt;copy($folder, $msg_1 [ , ... , $msg_n ])
    or die &quot;Could not copy: $@\n&quot;;
</pre>
<p>Or:</p>

<pre>  # Now brackets indicate an array ref!
  my $uidList = $imap-&gt;copy($folder, [ $msg_1, ... , $msg_n ])
    or die &quot;Could not copy: $@\n&quot;;
</pre>
<p>The <b>copy</b> method requires a folder name as the first argument, and a list of one or more messages sequence numbers (or messages UID's, if the <i>UID</i> parameter is set to a true value). The message sequence numbers or UID's should refer to messages in the currently selected folder. Those messages will be copied into the folder named in the first argument.</p>
<p>The <b>copy</b> method returns &quot;undef&quot; on failure and a true value if successful. If the server to which the current Mail::IMAPClient object is connected supports the UIDPLUS capability then the true value returned by <b>copy</b> will be a comma separated list of UID's, which are the UID's of the newly copied messages in the target folder.</p> <h3>create</h3>
<p>Example:</p>

<pre>  $imap-&gt;create($new_folder)
    or die &quot;Could not create $new_folder: $@\n&quot;;
</pre>
<p>The <b>create</b> method accepts one argument, the name of a folder (or what RFC3501 calls a &quot;mailbox&quot;) to create. If you specify additional arguments to the <b>create</b> method and your server allows additional arguments to the CREATE IMAP client command then the extra argument(s) will be passed to your server.</p>
<p>If you specify additional arguments to the <b>create</b> method and your server does not allow additional arguments to the CREATE IMAP client command then the extra argument(s) will still be passed to your server and the create will fail.</p>
<p><b>create</b> returns a true value on success and &quot;undef&quot; on failure.</p> <h3>date</h3>
<p>Example:</p>

<pre>  my $date = $imap-&gt;date($msg);
</pre>
<p>The <b>date</b> method accepts one argument, a message sequence number (or a message UID if the &quot;Uid&quot; parameter is set to a true value). It returns the date of message as specified in the message's RFC822 &quot;Date: &quot; header, without the &quot;Date: &quot; prefix.</p>
<p>The <b>date</b> method is a short-cut for:</p>

<pre>  my $date = $imap-&gt;get_header($msg,&quot;Date&quot;);
</pre> <h3>delete</h3>
<p>Example:</p>

<pre>  $imap-&gt;delete($folder) or die &quot;Could not delete $folder: $@\n&quot;;
</pre>
<p>The <b>delete</b> method accepts a single argument, the name of a folder to delete. It returns a true value on success and &quot;undef&quot; on failure.</p> <h3>deleteacl</h3>
<p>Example:</p>

<pre>  $imap-&gt;deleteacl( $folder, $userid )
    or die &quot;Could not delete acl: $@\n&quot;;
</pre>
<p>The <b>deleteacl</b> method accepts two input arguments, a folder name, a user id (or authentication identifier, to use the terminology of RFC2086). See RFC2086 for more information. (This is somewhat experimental and its implementation may change.)</p> <h3>delete_message</h3>
<p>Example:</p>

<pre>  my @msgs = $imap-&gt;seen;
  scalar(@msgs) and $imap-&gt;delete_message(\@msgs)
    or die &quot;Could not delete_message: $@\n&quot;;
</pre>
<p>The above could also be rewritten like this:</p>

<pre>  # scalar context returns array ref
  my $msgs = scalar($imap-&gt;seen);
  scalar(@$msgs) and $imap-&gt;delete_message($msgs)
    or die &quot;Could not delete_message: $@\n&quot;;
</pre>
<p>Or, as a one-liner:</p>

<pre>  $imap-&gt;delete_message( scalar($imap-&gt;seen) )
    or warn &quot;Could not delete_message: $@\n&quot;;
  # just give warning in case failure is
  # due to having no 'seen' msgs in the 1st place!
</pre>
<p>The <b>delete_message</b> method accepts a list of arguments. If the &quot;Uid&quot; parameter is not set to a true value, then each item in the list should be either:</p>
<ul> <li>a message sequence number,</li> <li>a comma-separated list of message sequence numbers,</li> <li>a reference to an array of message sequence numbers, or</li>
</ul>
<p>If the &quot;Uid&quot; parameter is set to a true value, then each item in the list should be either:</p>
<ul> <li>a message UID,</li> <li>a comma-separated list of UID's, or</li> <li>a reference to an array of message UID's.</li>
</ul>
<p>The messages identified by the sequence numbers or UID's will be deleted. If successful, <b>delete_message</b> returns the number of messages it was told to delete. However, since the delete is done by issuing the <i>+FLAGS.SILENT</i> option of the STORE IMAP client command, there is no guarantee that the delete was successful for every message. In this manner the <b>delete_message</b> method sacrifices accuracy for speed. Generally, though, if a single message in a list of messages fails to be deleted it's because it was already deleted, which is what you wanted anyway so why worry about it? If there is a more severe error, i.e. the server replies &quot;NO&quot;, &quot;BAD&quot;, or, banish the thought, &quot;BYE&quot;, then <b>delete_message</b> will return &quot;undef&quot;.</p>
<p>If you must have guaranteed results then use the IMAP STORE client command (via the default method) and use the +FLAGS (\Deleted) option, and then parse your results manually.</p>
<p>Eg:</p>

<pre>  $imap-&gt;store( $msg_id, '+FLAGS (\Deleted)' );
  my @results = $imap-&gt;History( $imap-&gt;Transaction );
    ...           # code to parse output goes here
</pre>
<p>(Frankly I see no reason to bother with any of that; if a message doesn't get deleted it's almost always because it's already not there, which is what you want anyway. But 'your mileage may vary' and all that.)</p>
<p>The IMAPClient object must be in &quot;Selected&quot; status to use the <b>delete_message</b> method.</p>
<p><b>NOTE</b>: All the messages identified in the input argument(s) must be in the currently selected folder. Failure to comply with this requirement will almost certainly result in the wrong message(s) being deleted.</p>
<p><b>ADDITIONAL NOTE</b>: In the grand tradition of the IMAP protocol, deleting a message doesn't actually delete the message. Really. If you want to make sure the message has been deleted, you need to expunge the folder (via the &quot;expunge&quot; method, which is implemented via the default method). Or at least &quot;close&quot; it. This is generally considered a feature, since after deleting a message, you can change your mind and undelete it at any time before your &quot;expunge&quot; or &quot;close&quot;.</p>
<p>See also: the &quot;delete&quot; method, to delete a folder, the &quot;expunge&quot; method, to expunge a folder, the &quot;restore_message&quot; method to undelete a message, and the &quot;close&quot; method (implemented here via the default method) to close a folder. Oh, and don't forget about RFC3501.</p> <h3>deny_seeing</h3>
<p>Example:</p>

<pre>  # Reset all read msgs to unread
  # (produces error if there are no seen msgs):
  $imap-&gt;deny_seeing( scalar($imap-&gt;seen) )
    or die &quot;Could not deny_seeing: $@\n&quot;;
</pre>
<p>The <b>deny_seeing</b> method accepts a list of one or more message sequence numbers, or a single reference to an array of one or more message sequence numbers, as its argument(s). It then unsets the &quot;\Seen&quot; flag for those messages (so that you can &quot;deny&quot; that you ever saw them). Of course, if the &quot;Uid&quot; parameter is set to a true value then those message sequence numbers should be unique message id's.</p>
<p>Note that specifying &quot;$imap-&gt;deny_seeing(@msgs)&quot; is just a shortcut for specifying &quot;$imap-&gt;unset_flag(&quot;Seen&quot;,@msgs)&quot;.</p> <h3>disconnect</h3>
<p>Example:</p>

<pre>  $imap-&gt;disconnect or warn &quot;Could not logout: $@\n&quot;;
</pre>
<p>This method calls &quot;logout&quot;, see &quot;logout&quot; for details.</p> <h3>done</h3>
<p>Example:</p>

<pre>  my $tag = $imap-&gt;idle or warn &quot;idle failed: $@\n&quot;;
  doSomethingA();
  my $idlemsgs = $imap-&gt;idle_data() or warn &quot;idle_data error: $@\n&quot;;
  doSomethingB();
  my $results = $imap-&gt;done($tag) or warn &quot;Error from done: $@\n&quot;;
</pre>
<p>The <b>done</b> method tells the IMAP server to terminate the IDLE command. The only argument is the <i>tag</i> (identifier) received from the previous call to &quot;idle&quot;. If <i>tag</i> is not specified a default <i>tag</i> based on the <b>Count</b> attribute is assumed to be the <i>tag</i> to look for in the response from the server.</p>
<p>If an invalid <i>tag</i> is specified, or the default <i>tag</i> is wrong, then <b>done</b> will hang indefinitely or until a timeout occurs.</p>
<p>If <b>done</b> is called when an &quot;idle&quot; command is not active then the server will likely respond with an error like <i>* BAD Invalid tag</i>.</p>
<p>On failure &lt;undef&gt; is returned and &quot;LastError&quot; is set.</p>
<p>See also &quot;idle&quot;, &quot;idle_data&quot; and &quot;Results&quot;.</p> <h3>examine</h3>
<p>Example:</p>

<pre>  $imap-&gt;examine($folder) or die &quot;Could not examine: $@\n&quot;;
</pre>
<p>The <b>examine</b> method selects a folder in read-only mode and changes the object's state to &quot;Selected&quot;. The folder selected via the <b>examine</b> method can be examined but no changes can be made unless it is first selected via the &quot;select&quot; method.</p>
<p>The <b>examine</b> method accepts one argument, which is the name of the folder to select.</p> <h3>exists</h3>
<p>Example:</p>

<pre>  $imap-&gt;exists($folder) or warn &quot;$folder not found: $@\n&quot;;
</pre>
<p>Accepts one argument, a folder name. Returns true if the folder exists or false if it does not exist.</p> <h3>expunge</h3>
<p>Example:</p>

<pre>  $imap-&gt;expunge($folder) or die &quot;Could not expunge: $@\n&quot;;
</pre>
<p>The <b>expunge</b> method accepts one optional argument, a folder name. It expunges the folder specified as the argument, or the currently selected folder (if any) when no argument is supplied.</p>
<p>Although RFC3501 does not permit optional arguments (like a folder name) to the EXPUNGE client command, the &quot;expunge&quot; method does. Note: expunging a folder deletes the messages that have the \Deleted flag set (i.e. messages flagged via &quot;delete_message&quot;).</p>
<p>See also the &quot;close&quot; method, which &quot;deselects&quot; as well as expunges.</p> <h3>fetch</h3>
<p>Usage:</p>

<pre>  $imap-&gt;fetch( [$seq_set|ALL], @msg_data_items )
</pre>
<p>Example:</p>

<pre>  my $output = $imap-&gt;fetch(@args) or die &quot;Could not fetch: $@\n&quot;;
</pre>
<p>The <b>fetch</b> method implements the FETCH IMAP client command. It accepts a list of arguments, which will be converted into a space-delimited list of arguments to the FETCH IMAP client command. If no arguments are supplied then <b>fetch</b> does a FETCH ALL. If the &quot;Uid&quot; parameter is set to a true value then the first argument will be treated as a UID or list of UID's, which means that the UID FETCH IMAP client command will be run instead of FETCH. (It would really be a good idea at this point to review RFC3501.)</p>
<p>If called in array context, <b>fetch</b> will return an array of output lines. The output lines will be returned just as they were received from the server, so your script will have to be prepared to parse out the bits you want. The only exception to this is literal strings, which will be inserted into the output line at the point at which they were encountered (without the {nnn} literal field indicator). See RFC3501 for a description of literal fields.</p>
<p>If <b>fetch</b> is called in a scalar context, then a reference to an array (as described above) is returned instead of the entire array.</p>
<p><b>fetch</b> returns &quot;undef&quot; on failure. Inspect &quot;LastError&quot; or $@ for an explanation of your error.</p> <h3>fetch_hash</h3>
<p>Usage:</p>

<pre>  $imap-&gt;fetch_hash( [$seq_set|ALL], @msg_data_items, [\%msg_by_ids] )
</pre>
<p>Examples:</p>

<pre>  my $hashref = $imap-&gt;fetch_hash(&quot;RFC822.SIZE&quot;);
 OR
  my $hashref = {};
  $imap-&gt;fetch_hash( &quot;RFC822.SIZE&quot;, $hashref );
  print &quot;Msg #$_ is $hashref-&gt;{$_}-&gt;{'RFC822.SIZE'} bytes\n&quot; for (keys %$hashref);
</pre>
<p>The <b>fetch_hash</b> method accepts a list of message attributes to be fetched (as described in RFC3501). It returns a hash whose keys are all the messages in the currently selected folder and whose values are key-value pairs of fetch keywords and the message's value for that keyword (see sample output below).</p>
<p>If <b>fetch_hash</b> is called in scalar context, it returns a reference to the hash instead of the hash itself. If the last argument is a hash reference, then that hash reference will be used as the place where results are stored (and that reference will be returned upon successful completion). If the last argument is not a reference then it will be treated as one of the FETCH attributes and a new hash will be created and returned (either by value or by reference, depending on the context in which <b>fetch_hash</b> was called).</p>
<p>For example, if you have a folder with 3 messages and want the size and internal date for each of them, you could do the following:</p>

<pre>  use Mail::IMAPClient;
  use Data::Dumper;
  # ... other code goes here
  $imap-&gt;select($folder);
  my $hash = $imap-&gt;fetch_hash( &quot;RFC822.SIZE&quot;, &quot;INTERNALDATE&quot; );
  # (Same as:
  #  my $hash = $imap-&gt;fetch_hash(&quot;RFC822.SIZE&quot;);
  #  $imap-&gt;fetch_hash( &quot;INTERNALDATE&quot;, $hash );
  # ).
  print Data::Dumper-&gt;Dumpxs( [$hash], ['$hash'] );
</pre>
<p>This would result in Data::Dumper output similar to the following:</p>

<pre>   $hash = {
       '1' =&gt; {
                  'INTERNALDATE' =&gt; '21-Sep-2002 18:21:56 +0000',
                  'RFC822.SIZE' =&gt; '1586',
              },
       '2' =&gt; {
                  'INTERNALDATE' =&gt; '22-Sep-2002 11:29:42 +0000',
                  'RFC822.SIZE' =&gt; '1945',
              },
       '3' =&gt; {
                  'INTERNALDATE' =&gt; '23-Sep-2002 09:16:51 +0000',
                  'RFC822.SIZE' =&gt; '134314',
              }
     };
</pre>
<p>By itself this method may be useful for tasks like obtaining the size of every message in a folder. It issues one command and receives one (possibly long!) response from the server.</p>
<p>If the fetch request causes the server to return data in a parenthesized list, the data within the parenthesized list may be escaped via the <b>Escape()</b> method. Use the <b>Unescape()</b> method to get the raw values back in this case.</p> <h3>flags</h3>
<p>Example:</p>

<pre>  my $flags = $imap-&gt;flags($msgid)
    or die &quot;flags failed: $@\n&quot;;
</pre>
<p>The <b>flags</b> method implements the FETCH IMAP client command to list a single message's flags. It accepts one argument, a message sequence number (or a message UID, if the &quot;Uid&quot; parameter is true), and returns an array (or a reference to an array, if called in scalar context) listing the flags that have been set. Flag names are provided with leading backslashes.</p>
<p>As of version 1.11, you can supply either a list of message id's or a reference to an array of message id's (which means either sequence number, if the Uid parameter is false, or message UID's, if the Uid parameter is true) instead of supplying a single message sequence number or UID. If you do, then the return value will not be an array or array reference; instead, it will be a hash reference, with each key being a message sequence number (or UID) and each value being a reference to an array of flags set for that message.</p>
<p>For example, if you want to display the flags for every message in the folder where you store e-mail related to your plans for world domination, you could do something like this:</p>

<pre>  use Mail::IMAPClient;
  my $imap = Mail::IMAPClient-&gt;new(
      Server   =&gt; $imaphost,
      User     =&gt; $login,
      Password =&gt; $pass,
      Uid      =&gt; 1,        # optional
  );
  $imap-&gt;select(&quot;World Domination&quot;);
  # get the flags for every message in my 'World Domination' folder
  $flaghash = $imap-&gt;flags( scalar( $imap-&gt;search(&quot;ALL&quot;) ) );
  # pump through sorted hash keys to print results:
  for my $k ( sort { $flaghash-&gt;{$a} &lt;=&gt; $flaghash-&gt;{$b} } keys %$flaghash ) {
      # print: Message 1: \Flag1, \Flag2, \Flag3
      print &quot;Message $k:\t&quot;, join( &quot;, &quot;, @{$flaghash-&gt;{$k}} ), &quot;\n&quot;;
  }
</pre> <h3>folders</h3>
<p>Example:</p>

<pre>  $imap-&gt;folders or die &quot;Could not list folders: $@\n&quot;;
</pre>
<p>The <b>folders</b> method returns an array listing the available folders. It will only be successful if the object is in the <i>Authenticated</i> or <i>Selected</i> states.</p>
<p>The <b>folders</b> method accepts one optional argument, which is a prefix. If a prefix is supplied to the <b>folders</b> method, then only folders beginning with the prefix will be returned.</p>
<p>For example:</p>

<pre>  print join( &quot;, &quot;, $imap-&gt;folders ), &quot;.\n&quot;;
  # Prints:
  # INBOX, Sent, Projects, Projects/Completed, Projects/Ongoing, Projects Software.
  print join( &quot;, &quot;, $imap-&gt;folders(&quot;Projects&quot;) ), &quot;.\n&quot;;
  # Prints:
  # Projects, Projects/Completed, Projects/Ongoing, Projects Software.
  print join( &quot;, &quot;, $imap-&gt;folders(&quot;Projects&quot; . $imap-&gt;separator) ), &quot;.\n&quot;;
  # Prints:
  # Projects/Completed, Projects/Ongoing
</pre>
<p>Please note that documentation previously suggested that if you just want to list a folder's subfolders (and not the folder itself), then you need to include the hierarchy separator character (as returned by the &quot;separator&quot; method). However, this does not match the behavior of the existing implementation, so you will need to manually exclude the parent folder from the results.</p> <h3>folders_hash</h3>
<pre>  my @fhashes = $imap-&gt;folders_hash
    or die &quot;Could not get list of folder hashes.\n&quot;;
</pre>
<p>The <b>folders_hash</b> method accepts one optional argument, which is a prefix. If a prefix is supplied to the <b>folders_hash</b> method, then only folders beginning with the prefix will be returned.</p>
<p>An array(ref) of hashes is returned that contain information about the requested folders. Each hash contains three keys (name, attrs, delim) and looks like the following:</p>

<pre>  {
    name  =&gt; 'Mail/Box/Name',
    attrs =&gt; [ '\Marked', '\HasNoChildren' ],
    delim =&gt; '/',
  }
</pre>
<p>IMAP servers implementing RFC6154 return attributes to be used to identify special-use mailboxes (folders).</p>

<pre>  my $sattr_re = /\A\\(?:All|Archive|Drafts|Flagged|Junk|Sent|Trash)\Z/;
  foreach my $fhash (@fhashes) {
      next unless defined $fhash-&gt;{name};
      my @special = grep { $sattr_re } @{ $fhash-&gt;{attrs} };
      print(&quot;special: $fhash-&gt;{name} : @special\n&quot;) if (@special);
  }
</pre>
<p>Version note: method added in Mail::IMAPClient 3.34</p> <h3>xlist_folders (DEPRECATED)</h3>
<p>This method is deprecated as of version 3.34. Please use folders_hash instead. See RFC6154 for attributes to be used to identify special-use mailboxes (folders).</p>
<p>Example:</p>

<pre>  my $xlist = $imap-&gt;xlist_folders
    or die &quot;Could not get xlist folders.\n&quot;;
</pre>
<p>IMAP servers implementing the XLIST extension (such as Gmail) designate particular folders to be used for particular functions. This is useful in the case where you want to know which folder should be used for Trash when the actual folder name can't be predicted (e.g. in the case of Gmail, the folder names change depending on the user's locale settings).</p>
<p>The <b>xlist_folders</b> method returns a hash listing any &quot;xlist&quot; folder names, with the values listing the actual folders that should be used for those names. For example, using this method with a Gmail user using the English (US) locale might give this output from Data::Dumper:</p>

<pre>  $VAR1 = {
      'Inbox'   =&gt; 'Inbox',
      'AllMail' =&gt; '[Gmail]/All Mail',
      'Trash'   =&gt; '[Gmail]/Trash',
      'Drafts'  =&gt; '[Gmail]/Drafts',
      'Sent'    =&gt; '[Gmail]/Sent Mail',
      'Spam'    =&gt; '[Gmail]/Spam',
      'Starred' =&gt; '[Gmail]/Starred'
  };
</pre>
<p>The same list for a user using the French locale might look like this:</p>

<pre>  $VAR1 = {
      'Inbox'   =&gt; 'Bo&amp;AO4-te de r&amp;AOk-ception',
      'AllMail' =&gt; '[Gmail]/Tous les messages',
      'Trash'   =&gt; '[Gmail]/Corbeille',
      'Drafts'  =&gt; '[Gmail]/Brouillons',
      'Sent'    =&gt; '[Gmail]/Messages envoy&amp;AOk-s',
      'Spam'    =&gt; '[Gmail]/Spam',
      'Starred' =&gt; '[Gmail]/Suivis'
  };
</pre>
<p>Mail::IMAPClient recognizes the following &quot;xlist&quot; folder names:</p>
<dl> 
<dt>Inbox</dt> 
 
<dt>AllMail</dt> 
 
<dt>Trash</dt> 
 
<dt>Drafts</dt> 
 
<dt>Sent</dt> 
 
<dt>Spam</dt> 
 
<dt>Starred</dt> 

</dl>
<p>These are currently the only ones supported by Gmail. The XLIST extension is not documented, and there are no other known implementations other than Gmail, so this list is based on what Gmail provides.</p>
<p>If the server does not support the XLIST extension, this method returns undef.</p>
<p>Version note: method added in Mail::IMAPClient 3.21</p> <h3>has_capability</h3>
<p>Example:</p>

<pre>  my $has_feature = $imap-&gt;has_capability($feature)
    or die &quot;Could not do has_capability($feature): $@\n&quot;;
</pre>
<p>Returns:</p>
<dl> 
<dt>&quot;undef&quot;</dt> 
<dd>If the underlying &quot;capability&quot; calls fails then &quot;undef&quot; is returned.</dd> 
<dt>&quot;&quot; or &quot;()&quot;</dt> 
<dd>If the server does not have the requested capability, then either an empty string (&quot;&quot; in scalar context) or an empty list (&quot;()&quot; in list context) is returned.</dd> 
<dt>a <i>true</i> value</dt> 
<dd>If the server has the requested capability, then a <i>true</i> value is returned. The <i>true</i> value depends upon the server response for the capability requested. The value will be an array reference in scalar context or an array in list context. The returned data is useful for understanding more about specific capabilities. For example, consider the following server CAPABILITY response:  <pre>  * CAPABILITY IMAP4rev1 SORT SORT=DISPLAY I18NLEVEL=1 AUTH=PLAIN AUTH=XTEST
    </pre> <p>Results are returned as shown by the trailing comments:</p>  <pre>  $c = $imap-&gt;has_capability(&quot;IMAP4rev1&quot;);    # [ &quot;IMAP4rev1&quot; ]
  @c = $imap-&gt;has_capability(&quot;IMAP4rev1&quot;);    # ( &quot;IMAP4rev1&quot; )
  $c = $imap-&gt;has_capability(&quot;SORT&quot;);         # [ &quot;DISPLAY&quot; ]
  @c = $imap-&gt;has_capability(&quot;SORT=DISPLAY&quot;); # ( &quot;SORT=DISPLAY&quot; )
  $c = $imap-&gt;has_capability(&quot;AUTH&quot;);         # [ &quot;PLAIN&quot;, &quot;XTEST&quot; ]
  @c = $imap-&gt;has_capability(&quot;AUTH&quot;);         # ( &quot;PLAIN&quot;, &quot;XTEST&quot; )
  $c = $imap-&gt;has_capability(&quot;AUTH=XTEST&quot;);   # [ &quot;AUTH=XTEST&quot; ]
  @c = $imap-&gt;has_capability(&quot;AUTH=XTEST&quot;);   # ( &quot;AUTH=XTEST&quot; )
  $c = $imap-&gt;has_capability(&quot;AUTH=NADA&quot;);    # ''
  @c = $imap-&gt;has_capability(&quot;AUTH=NADA&quot;);    # ()
  $c = $imap-&gt;has_capability(&quot;NADA&quot;);         # ''
  @c = $imap-&gt;has_capability(&quot;NADA&quot;);         # ()
    </pre> </dd>
</dl> <h3>idle</h3>
<p>Example:</p>

<pre>  my $tag = $imap-&gt;idle or warn &quot;idle failed: $@\n&quot;;
  doSomethingA();
  my $idlemsgs = $imap-&gt;idle_data() or warn &quot;idle_data error: $@\n&quot;;
  doSomethingB();
  my $results = $imap-&gt;done($tag) or warn &quot;Error from done: $@\n&quot;;
</pre>
<p>The <b>idle</b> method tells the IMAP server the client is ready to accept unsolicited mailbox update messages (on the selected folder/mailbox). This method is only valid on servers that support the IMAP IDLE extension, see RFC2177 for details.</p>
<p>The <b>idle</b> method accepts no arguments and returns the <i>tag</i> (identifier) that was sent by the client for this command. This tag should be supplied as the argument to &quot;done&quot; when ending the IDLE command.</p>
<p>On failure &lt;undef&gt; is returned and &quot;LastError&quot; is set.</p>
<p>The method &quot;idle_data&quot; may be used once <b>idle</b> has been successful. However, no mailbox operations may be called until the <b>idle</b> command has been terminated by calling &quot;done&quot;. Failure to do so will result in an error and the idle command will typically be terminated by the server.</p>
<p>See also &quot;idle_data&quot; and &quot;done&quot;.</p> <h3>idle_data</h3>
<p>Usage:</p>

<pre>  # an optional timeout in seconds may be specified
  $imap-&gt;idle_data( [$timeout] )
</pre>
<p>Example:</p>

<pre>  my $tag = $imap-&gt;idle or warn &quot;idle failed: $@\n&quot;;
  doSomethingA();
  my $idlemsgs = $imap-&gt;idle_data() or warn &quot;idle_data error: $@\n&quot;;
  doSomethingB();
  my $results = $imap-&gt;done($tag) or warn &quot;Error from done: $@\n&quot;;
</pre>
<p>The <b>idle_data</b> method can be used to accept any unsolicited mailbox update messages that have been sent by the server during an &quot;idle&quot; command. This method does not send any commands to the server, it simply looks for and optionally waits for data from the server and returns that data to the caller.</p>
<p>The <b>idle_data</b> method accepts an optional $timeout argument and returns an array (or an array reference if called in scalar context) with the messages from the server.</p>
<p>By default a timeout of 0 seconds is used (do not block). Internally the timeout is passed to &quot;select&quot; in perlfunc. The timeout controls how long the select call blocks if there are no messages waiting to be read from the server.</p>
<p>On failure &lt;undef&gt; is returned and &quot;LastError&quot; is set.</p>
<p>See also &quot;imap&quot; and &quot;done&quot;.</p>
<p>Version note: method added in Mail::IMAPClient 3.23 Warning: this method is considered experimental and the interface/output may change in a future version.</p> <h3>imap4rev1</h3>
<p>Example:</p>

<pre>  $imap-&gt;imap4rev1 or die &quot;Could not imap4rev1: $@\n&quot;;
</pre>
<p>Returns true if the IMAP server to which the IMAPClient object is connected has the IMAP4REV1 capability. If the server does not have the capability then the empty string &quot;&quot; is returned, if the underlying &quot;capability&quot; calls fails then undef is returned.</p> <h3>internaldate</h3>
<p>Example:</p>

<pre>  my $msg_internal_date = $imap-&gt;internaldate($msgid)
    or die &quot;internaldate failed: $@\n&quot;;
</pre>
<p><b>internaldate</b> accepts one argument, a message id (or UID if the &quot;Uid&quot; parameter is true), and returns that message's internal date or undef if the call fails or internal date is not returned.</p> <h3>get_bodystructure</h3>
<p>Example:</p>

<pre>  my $bodyStructObject = $imap-&gt;get_bodystructure($msgid)
    or die &quot;Could not get_bodystructure: $@\n&quot;;
</pre>
<p>The <b>get_bodystructure</b> method accepts one argument, a message sequence number or, if &quot;Uid&quot; is true, a message UID. It obtains the message's body structure and returns a parsed Mail::IMAPClient::BodyStructure object for the message.</p> <h3>get_envelope</h3>
<p>Example:</p>

<pre>  my $envObject = $imap-&gt;get_envelope(@args)
    or die &quot;Could not get_envelope: $@\n&quot;;
</pre>
<p>The <b>get_envelope</b> method accepts one argument, a message sequence number or, if &quot;Uid&quot; is true, a message UID. It obtains the message's envelope and returns a <b>Mail::IMAPClient::BodyStructure::Envelope</b> object for the envelope, which is just a version of the envelope that's been parsed into a Perl object.</p>
<p>For more information on how to use this object once you've gotten it, see the Mail::IMAPClient::BodyStructure documentation. (As of this writing there is no separate pod document for <b>Mail::IMAPClient::BodyStructure::Envelope</b>.)</p> <h3>getacl</h3>
<p>Example:</p>

<pre>  my $hash = $imap-&gt;getacl($folder)
    or die &quot;Could not getacl for $folder: $@\n&quot;;
</pre>
<p><b>getacl</b> accepts one argument, the name of a folder. If no argument is provided then the currently selected folder is used as the default. It returns a reference to a hash. The keys of the hash are userids that have access to the folder, and the value of each element are the permissions for that user. The permissions are listed in a string in the order returned from the server with no white space or punctuation between them.</p> <h3>get_header</h3>
<p>Example:</p>

<pre>  my $messageId = $imap-&gt;get_header( $msg, &quot;Message-Id&quot; );
</pre>
<p>The <b>get_header</b> method accepts two arguments, a message sequence number or UID and the name of an RFC822 header (without the trailing colon). It returns the value for that header in the message whose sequence number or UID was passed as the first argument. If no value can be found it returns &quot;undef&quot;; if multiple values are found it returns the first one. Its return value is always a scalar. <b>get_header</b> uses case insensitive matching to get the value, so you do not have to worry about the case of your second argument.</p>
<p>The <b>get_header</b> method is a short-cut for:</p>

<pre>  my $messageId = $imap-&gt;parse_headers($msg,&quot;Subject&quot;)-&gt;{&quot;Subject&quot;}[0];
</pre> <h3>getquotaroot</h3>
<p>Example:</p>

<pre>  my $results = $imap-&gt;getquotaroot($mailboxname)
    or die &quot;Could not getquotaroot for $mailboxname: $@\n&quot;;
</pre>
<p>The <b>getquotaroot</b> method implements the RFC2087 GETQUOTAROOT command. The &quot;$mailboxname&quot; defaults to &quot;INBOX&quot; if no argument is provided.</p>
<p>On error &quot;undef&quot; is returned, otherwise &quot;Results&quot; are returned. The results should have the untagged QUOTAROOT response from the server along with the QUOTAROOT's resource usage and limits in an untagged QUOTA response.</p>
<p>See also <b>RFC2087</b>, &quot;getquota&quot;, &quot;setquota&quot;, &quot;quota&quot; and &quot;quota_usage&quot;.</p> <h3>getquota</h3>
<p>Example:</p>

<pre>  my $results = $imap-&gt;getquota($quotaroot)
    or die &quot;Could not getquota for $quotaroot: $@\n&quot;;
</pre>
<p>The <b>getquota</b> method implements the RFC2087 GETQUOTA command. The &quot;$quotaroot&quot; defaults to &quot;user/<i>User</i>&quot; if no argument is provided.</p>
<p>On error &quot;undef&quot; is returned, otherwise &quot;Results&quot; are returned. The results from the server should have the untagged QUOTA response from the server.</p>
<p>See also <b>RFC2087</b>, &quot;getquotaroot&quot;, &quot;quota&quot; and &quot;quota_usage&quot;.</p> <h3>quota</h3>
<p>Example:</p>

<pre>  my $limit = $imap-&gt;quota($quotaroot)
    or die &quot;Could not get quota limit for $quotaroot: $@\n&quot;;
</pre>
<p>The <b>quota</b> method takes the &quot;Results&quot; from getquota and parses out the &quot;STORAGE&quot; limit returned by the server. The &quot;$quotaroot&quot; defaults to &quot;INBOX&quot; if no argument is provided.</p>
<p>On error &quot;undef&quot; is returned, otherwise the integer &quot;STORAGE&quot; limit provided by the server is returned.</p>
<p>See also <b>RFC2087</b>, &quot;getquotaroot&quot;, &quot;getquota&quot; and &quot;quota_usage&quot;.</p> <h3>quota_usage</h3>
<p>Example:</p>

<pre>  my $usage = $imap-&gt;quota_usage($quotaroot)
    or die &quot;Could not get quota usage for $quotaroot: $@\n&quot;;
</pre>
<p>The <b>quota_usage</b> method takes the &quot;Results&quot; from getquota and parses out the &quot;STORAGE&quot; usage returned by the server. The &quot;$quotaroot&quot; defaults to &quot;INBOX&quot; if no argument is provided.</p>
<p>On error &quot;undef&quot; is returned, otherwise the integer &quot;STORAGE&quot; usage provided by the server is returned.</p>
<p>See also <b>RFC2087</b>, &quot;getquotaroot&quot;, &quot;getquota&quot; and &quot;quota&quot;.</p> <h3>setquota</h3>
<p>Example:</p>

<pre>  my $results = $imap-&gt;setquota( $quotaroot, $resource, $limit )
    or die &quot;Could not setquota for $quotaroot: $@\n&quot;;
</pre>
<p>The <b>setquota</b> method implements the RFC2087 SETQUOTA command. It accepts multiple pairs of $resource and $limit arguments. The &quot;$quotaroot&quot; defaults to &quot;user/<i>User</i>&quot; if not defined.</p>
<p>On error &quot;undef&quot; is returned, otherwise &quot;Results&quot; are returned.</p>
<p>See also <b>RFC2087</b>, &quot;getquotaroot&quot; and &quot;getquota&quot;.</p> <h3>is_parent</h3>
<p>Example:</p>

<pre>  my $hasKids = $imap-&gt;is_parent($folder);
</pre>
<p>The <b>is_parent</b> method accepts one argument, the name of a folder. It returns a value that indicates whether or not the folder has children. The value it returns is either:</p>
<dl> 
<dt>1 (or a positive integer)</dt> 
<dd>The &quot;\HasChildren&quot; attribute is set, indicating that the folder has children.</dd> 
<dt>0 (zero)</dt> 
<dd>The &quot;\HasNoChildren&quot; attribute is set, indicating that the folder has no children at this time.</dd> 
<dt>&quot;undef&quot;</dt> 
<dd>The &quot;\NoInferiors&quot; attribute is set, indicating the folder is not permitted to have children.</dd>
</dl>
<p>Eg:</p>

<pre>  my $parenthood = $imap-&gt;is_parent($folder);
  if ( defined($parenthood) ) {
      if ($parenthood) {
          print &quot;$folder has children.\n&quot;;
      }
      else {
          print &quot;$folder is permitted children, but has none.\n&quot;;
      }
  }
  else {
      print &quot;$folder is not permitted to have children.\n&quot;;
  }
</pre> <h3>list</h3>
<p>Example:</p>

<pre>  my @raw_output = $imap-&gt;list(@args)
    or die &quot;Could not list: $@\n&quot;;
</pre>
<p>The <b>list</b> method implements the IMAP LIST client command. Arguments are passed to the IMAP server as received, separated from each other by spaces. If no arguments are supplied then the default list command &quot;tag LIST &quot;&quot; '*'&quot; is issued.</p>
<p>The <b>list</b> method returns an array (or an array reference, if called in a scalar context). The array is the unadulterated output of the LIST command. (If you want your output adulterated then see the &quot;folders&quot; method, above.)</p>
<p>An &quot;undef&quot; value is returned in case of errors. Be sure to check for it.</p> <h3>listrights</h3>
<p>Example:</p>

<pre>  $imap-&gt;listrights( $folder, $user )
    or die &quot;Could not listrights: $@\n&quot;;
</pre>
<p>The <b>listrights</b> method implements the IMAP LISTRIGHTS client command (RFC2086). It accepts two arguments, the foldername and a user id. It returns the rights the specified user has for the specified folder. If called in a scalar context then the rights are returned a strings, with no punctuation or white space or any nonsense like that. If called in array context then <b>listrights</b> returns an array in which each element is one right.</p> <h3>login</h3>
<p>Example:</p>

<pre>  $imap-&gt;login or die &quot;Could not login: $@\n&quot;;
</pre>
<p>The <b>login</b> method implements the IMAP LOGIN client command to log into the server. It automatically calls &quot;authenticate&quot; if the <i>Authmechanism</i> parameter is set to anything except 'LOGIN' otherwise a clear text LOGIN is attempted.</p>
<p>The <i>User</i> and <i>Password</i> parameters must be set before the <b>login</b> method can be invoked. On success, a Mail::IMAPClient object with the Status of <i>Authenticated</i> is returned. On failure, undef is returned and $@ is set. The methods &quot;new&quot;, &quot;connect&quot;, and &quot;Socket&quot; may automatically invoke <b>login</b> see the documentation of each method for details.</p>
<p>If the &quot;Compress&quot; parameter is set, the &quot;compress&quot; method will automatically be called after successful authentication.</p>
<p>See also &quot;proxyauth&quot; and &quot;Proxy&quot; for additional information regarding ways of authenticating with a server via SASL and/or PROXYAUTH.</p> <h3>proxyauth</h3>
<p>Example:</p>

<pre>  $imap-&gt;login( &quot;admin&quot;, &quot;password&quot; );
  $imap-&gt;proxyauth(&quot;someuser&quot;);
</pre>
<p>The <b>proxyauth</b> method implements the IMAP PROXYAUTH client command. The command is used by Sun/iPlanet/Netscape IMAP servers to allow an administrative user to masquerade as another user.</p> <h3>logout</h3>
<p>Example:</p>

<pre>  $imap-&gt;logout or die &quot;Could not logout: $@\n&quot;;
</pre>
<p>The <b>logout</b> method implements the LOGOUT IMAP client command. This method causes the server to end the connection and the IMAPClient client enters the <i>Unconnected</i> state. This method does not, destroy the IMAPClient object, thus the &quot;connect&quot; and &quot;login&quot; methods can be used to establish a new IMAP session.</p>
<p>Note that RFC2683 section 3.1.2 (Severed connections) makes some recommendations on how IMAP clients should behave. It is up to the user of this module to decide on the preferred behavior and code accordingly.</p>
<p>Version note: documentation (from 2.x through 3.23) claimed that Mail::IMAPClient would attempt to log out of the server during <b>DESTROY</b> if the object is in the &quot;Connected&quot; state. This documentation was apparently incorrect from at least 2.2.2 and possibly earlier versions on up.</p> <h3>lsub</h3>
<p>Example:</p>

<pre>  $imap-&gt;lsub(@args) or die &quot;Could not lsub: $@\n&quot;;
</pre>
<p>The <b>lsub</b> method implements the IMAP LSUB client command. Arguments are passed to the IMAP server as received, separated from each other by spaces. If no arguments are supplied then the default lsub command &quot;tag LSUB &quot;&quot; '*'&quot; is issued.</p>
<p>The <b>lsub</b> method returns an array (or an array reference, if called in a scalar context). The array is the unaltered output of the LSUB command. If you want an array of subscribed folders then see the &quot;subscribed&quot; method, below.</p> <h3>mark</h3>
<p>Example:</p>

<pre>  $imap-&gt;mark(@msgs) or die &quot;Could not mark: $@\n&quot;;
</pre>
<p>The <b>mark</b> method accepts a list of one or more messages sequence numbers, or a single reference to an array of one or more message sequence numbers, as its argument(s). It then sets the &quot;\Flagged&quot; flag for those message(s). Of course, if the &quot;Uid&quot; parameter is set to a true value then those message sequence numbers had better be unique message id's.</p>
<p>Note that specifying &quot;$imap-&gt;see(@msgs)&quot; is just a shortcut for specifying &quot;$imap-&gt;set_flag(&quot;Flagged&quot;,@msgs)&quot;.</p> <h3>Massage</h3>
<p>Example:</p>

<pre>  $imap-&gt;search(HEADER =&gt; 'Message-id' =&gt; $imap-&gt;Massage($msg_id,1));
</pre>
<p>WARNING: This method may be deprecated in the future, consider using &quot;Quote&quot; instead of this method.</p>
<p>The <b>Massage</b> method accepts a value as an argument and, optionally, a second value that, when true, indicates that the first argument is not the name of an existing folder.</p>
<p>WARNING: If the first argument has double quotes at the beginning and end of its value, those double quote will be stripped unless the second argument does not evaluate to true.</p>
<p>It returns its argument as a correctly quoted string or a literal string.</p>
<p>Note that you should rarely use this on folder names, since methods that accept folder names as an argument will call <b>Quote</b> for you.</p> <h3>message_count</h3>
<p>Example:</p>

<pre>  my $msgcount = $imap-&gt;message_count($folder);
  defined($msgcount) or die &quot;message_count failed: $@\n&quot;;
</pre>
<p>The <b>message_count</b> method accepts the name of a folder as an argument and returns the number of messages in that folder. Internally, it invokes the &quot;status&quot; method (see above) and parses out the results to obtain the number of messages. If you don't supply an argument to <b>message_count</b> then it will return the number of messages in the currently selected folder (assuming of course that you've used the &quot;select&quot; or &quot;examine&quot; method to select it instead of trying something funky). Note that RFC2683 contains warnings about the use of the IMAP <i>STATUS</i> command (and thus the &quot;status&quot; method and therefore the <b>message_count</b> method) against the currently selected folder. You should carefully consider this before using <b>message_count</b> on the currently selected folder. You may be better off using &quot;search&quot; or one of its variants (especially &quot;messages&quot;), and then counting the results. On the other hand, I regularly violate this rule on my server without suffering any dire consequences. Your mileage may vary.</p> <h3>message_string</h3>
<p>Example:</p>

<pre>  my $string = $imap-&gt;message_string($msgid)
    or die &quot;message_string failed: $@\n&quot;;
</pre>
<p>The <b>message_string</b> method accepts a message sequence number (or message UID if &quot;Uid&quot; is true) as an argument and returns the message as a string. The returned value contains the entire message in one scalar variable, including the message headers. Note that using this method will set the message's &quot;\Seen&quot; flag as a side effect, unless <i>Peek</i> is set to a true value.</p> <h3>message_to_file</h3>
<p>Example:</p>

<pre>  $imap-&gt;message_to_file( $file, @msgs )
    or die &quot;message_to_file failed: $@\n&quot;;
</pre>
<p>The <b>message_to_file</b> method accepts a filename or file handle and one or more message sequence numbers (or message UIDs if &quot;Uid&quot; is true) as arguments and places the message string(s) (including RFC822 headers) into the file named in the first argument (or prints them to the file handle, if a file handle is passed). The returned value is true on success and &quot;undef&quot; on failure.</p>
<p>If the first argument is a reference, it is assumed to be an open file handle and will not be closed when the method completes, If it is a file, it is opened in append mode, written to, then closed.</p>
<p>Note that using this method will set the message's &quot;\Seen&quot; flag as a side effect. But you can use the &quot;deny_seeing&quot; method to set it back, or set the &quot;Peek&quot; parameter to a true value to prevent setting the &quot;\Seen&quot; flag at all.</p>
<p>This method currently works by making some basic assumptions about the server's behavior, notably that the message text will be returned as a literal string but that nothing else will be. If you have a better idea then I'd like to hear it.</p> <h3>message_uid</h3>
<p>Example:</p>

<pre>  my $msg_uid = $imap-&gt;message_uid($msg_seq_no)
    or die &quot;Could not get uid for $msg_seq_no: $@\n&quot;;
</pre>
<p>The <b>message_uid</b> method accepts a message sequence number (or message UID if &quot;Uid&quot; is true) as an argument and returns the message's UID. Yes, if &quot;Uid&quot; is true then it will use the IMAP UID FETCH UID client command to obtain and return the very same argument you supplied. This is an IMAP feature so don't complain to me about it.</p> <h3>messages</h3>
<p>Example:</p>

<pre>  # Get a list of messages in the current folder:
  my @msgs = $imap-&gt;messages or warn &quot;Could not list messages\n&quot;;
  # Get a reference to an array of messages in the current folder:
  my $msgs = $imap-&gt;messages or die &quot;Get messages failed: $@\n&quot;;
</pre>
<p>If called in list context, the <b>messages</b> method returns a list of all the messages in the currently selected folder. If called in scalar context, it returns a reference to an array containing all the messages in the folder. This is the same as specifying &quot;$imap-&gt;&quot;search&quot;(&quot;ALL&quot;)&quot;.</p>
<p>An empty list is returned when no messages are found. On failure &lt;undef&gt; is returned and &quot;LastError&quot; is set.</p> <h3>migrate</h3>
<p>Example:</p>

<pre>  $imap_src-&gt;migrate( $imap_dest, &quot;ALL&quot;, $targetFolder )
    or die &quot;Could not migrate: &quot;, $imap_src-&gt;LastError;
</pre>
<p>The <b>migrate</b> method copies the indicated message(s) <b>from</b> the currently selected folder <b>to</b> another Mail::IMAPClient object's session. It requires these arguments:</p>
<dl> 
<dt>1.</dt> 
<dd>a reference to the target Mail::IMAPClient object (not the calling object, which is connected to the source account);</dd> 
<dt>2.</dt> 
<dd>the message(s) to be copied, specified as either a) the message sequence number (or message UID if the UID parameter is true) of a single message, b) a reference to an array of message sequence numbers (or message UID's if the UID parameter is true) or c) the special string &quot;ALL&quot;, which is a shortcut for the results of &quot;&quot;search&quot;(&quot;ALL&quot;)&quot;.</dd> 
<dt>3.</dt> 
<dd>the name of the destination folder on the target mailbox to receive the message(s). If this argument is not supplied or is <i>undef</i> then the currently selected folder on the calling object will be used. The destination folder will be automatically created if necessary.</dd>
</dl>
<p>The target ($imap_dest) Mail::IMAPClient object must not be the same object as the source ($imap_src).</p>
<p>This method does not attempt to minimize memory usage. In the future it could be enhanced to (optionally) write message data to a temporary file to avoid storing the entire message in memory.</p>
<p>To work around potential network timeouts on large messages, consider setting &quot;Reconnectretry&quot; to 1 on both $imap_src and $imap_dest.</p>
<p>See also &quot;Supportedflags&quot;.</p> <h3>move</h3>
<p>Example:</p>

<pre>  my $newUid = $imap-&gt;move( $newFolder, $oldUid )
    or die &quot;Could not move: $@\n&quot;;
  $imap-&gt;expunge;
</pre>
<p>The <b>move</b> method moves messages from the currently selected folder to the folder specified in the first argument to <b>move</b>. If the &quot;Uid&quot; parameter is not true, then the rest of the arguments should be either:</p>
<dl> 
<dt>a)</dt> 
<dd>a message sequence number,</dd> 
<dt>b)</dt> 
<dd>a comma-separated list of message sequence numbers, or</dd> 
<dt>c)</dt> 
<dd>a reference to an array of message sequence numbers.</dd>
</dl>
<p>If the &quot;Uid&quot; parameter is true, then the arguments should be:</p>
<dl> 
<dt>a)</dt> 
<dd>a message UID,</dd> 
<dt>b)</dt> 
<dd>a comma-separated list of message UID's, or</dd> 
<dt>c)</dt> 
<dd>a reference to an array of message UID's.</dd>
</dl>
<p>If the target folder does not exist then it will be created.</p>
<p>If move is successful, then it returns a true value. Furthermore, if the Mail::IMAPClient object is connected to a server that has the UIDPLUS capability, then the true value will be the comma-separated list of UID's for the newly copied messages. The list will be in the order in which the messages were moved which should correspond to the order of the message UID provided by the caller.</p>
<p>If the move is not successful then <b>move</b> returns &quot;undef&quot;.</p>
<p>Note that a move really just involves copying the message to the new folder and then setting the <i>\Deleted</i> flag. To actually delete the original message you will need to run &quot;expunge&quot; (or &quot;close&quot;).</p> <h3>namespace</h3>
<p>Example:</p>

<pre>  my $refs = $imap-&gt;namespace
    or die &quot;namespace failed: $@\n&quot;;
</pre>
<p>The namespace method runs the NAMESPACE IMAP command (as defined in RFC 2342). When called in a list context, it returns a list of three references. Each reference looks like this:</p>

<pre>  [
    [ $prefix_1, $separator_1 ],
    [ $prefix_2, $separator_2 ],
    [ $prefix_n, $separator_n ],
  ]
</pre>
<p>The first reference provides a list of prefixes and separator characters for the available personal namespaces. The second reference provides a list of prefixes and separator characters for the available shared namespaces. The third reference provides a list of prefixes and separator characters for the available public namespaces.</p>
<p>If any of the three namespaces are unavailable on the current server then an 'undef' is returned instead of a reference. So for example if shared folders were not supported on the server but personal and public namespaces were both available (with one namespace each), the returned value might resemble this:</p>

<pre>  [ [ &quot;&quot;, &quot;/&quot; ] , undef, [ &quot;#news&quot;, &quot;.&quot; ] ];
</pre>
<p>If the <b>namespace</b> method is called in scalar context, it returns a reference to the above-mentioned list of three references, thus creating a single structure that would pretty-print something like this:</p>

<pre>  $VAR1 = [
      [
          [ $user_prefix_1, $user_separator_1 ],
          [ $user_prefix_2, $user_separator_2 ],
          [ $user_prefix_n, $user_separator_n ],
      ],                    # or undef
      [
          [ $shared_prefix_1, $shared_separator_1 ],
          [ $shared_prefix_2, $shared_separator_2 ],
          [ $shared_prefix_n, $shared_separator_n ],
      ],                    # or undef
      [
          [ $public_prefix_1, $public_separator_1 ],
          [ $public_prefix_2, $public_separator_2 ],
          [ $public_prefix_n, $public_separator_n ],
      ],                    # or undef
  ];
</pre> <h3>on</h3>
<p>Example:</p>

<pre>  my @msgs = $imap-&gt;on($Rfc3501_date)
    or warn &quot;Could not find messages sent on $Rfc3501_date: $@\n&quot;;
</pre>
<p>The <b>on</b> method works just like the &quot;since&quot; method, below, except it returns a list of messages whose internal system dates are the same as the date supplied as the argument.</p> <h3>parse_headers</h3>
<p>Example:</p>

<pre>  my $hashref = $imap-&gt;parse_headers( $msg || \@msgs, &quot;Date&quot;, &quot;Subject&quot; )
    or die &quot;Could not parse_headers: $@\n&quot;;
</pre>
<p>The <b>parse_headers</b> method accepts as arguments a message sequence number and a list of header fields. It returns a hash reference in which the keys are the header field names (without the colon) and the values are references to arrays of values. On failure &lt;undef&gt; is returned and &quot;LastError&quot; is set.</p>
<p>A picture would look something like this:</p>

<pre>  $hashref = $imap-&gt;parse_headers( 1, &quot;Date&quot;, &quot;Received&quot;, &quot;Subject&quot;, &quot;To&quot;);
  $hashref = {
      &quot;Date&quot;     =&gt; [ &quot;Thu, 09 Sep 1999 09:49:04 -0400&quot; ]  ,
      &quot;Received&quot; =&gt; [ q/
        from mailhub ([111.11.111.111]) by mailhost.bigco.com
        (Netscape Messaging Server 3.6)  with ESMTP id AAA527D for
        &lt;bigshot@bigco.com&gt;; Fri, 18 Jun 1999 16:29:07 +0000
        /, q/
        from directory-daemon by mailhub.bigco.com (PMDF V5.2-31 #38473)
        id &lt;0FDJ0010174HF7@mailhub.bigco.com&gt; for bigshot@bigco.com
        (ORCPT rfc822;big.shot@bigco.com); Fri, 18 Jun 1999 16:29:05 +0000 (GMT)
        /, q/
        from someplace ([999.9.99.99]) by smtp-relay.bigco.com (PMDF V5.2-31 #38473)
        with ESMTP id &lt;0FDJ0000P74H0W@smtp-relay.bigco.com&gt; for big.shot@bigco.com; Fri,
        18 Jun 1999 16:29:05 +0000 (GMT)
        /] ,
      &quot;Subject&quot; =&gt; [ qw/ Help! I've fallen and I can't get up!/ ] ,
      &quot;To&quot;      =&gt; [ &quot;Big Shot &lt;big.shot@bigco.com&gt; ] ,
  };
</pre>
<p>The text in the example for the &quot;Received&quot; array has been formatted to make reading the example easier. The actual values returned are just strings of words separated by spaces and with newlines and carriage returns stripped off. The <i>Received</i> header is probably the main reason that the <b>parse_headers</b> method creates a hash of lists rather than a hash of values.</p>
<p>If the second argument to <b>parse_headers</b> is 'ALL' or if it is unspecified then all available headers are included in the returned hash of lists.</p>
<p>If you're not emotionally prepared to deal with a hash of lists then you can always call the &quot;fetch&quot; method yourself with the appropriate parameters and parse the data out any way you want to. Also, in the case of headers whose contents are also reflected in the envelope, you can use the &quot;get_envelope&quot; method as an alternative to &quot;parse_headers&quot;.</p>
<p>If the &quot;Uid&quot; parameter is true then the first argument will be treated as a message UID. If the first argument is a reference to an array of message sequence numbers (or UID's if &quot;Uid&quot; is true), then <b>parse_headers</b> will be run against each message in the array. In this case the return value is a hash, in which the key is the message sequence number (or UID) and the value is a reference to a hash as described above.</p>
<p>An example of using <b>parse_headers</b> to print the date and subject of every message in your demo folder could look like this:</p>

<pre>  use Mail::IMAPClient;
  my $imap = Mail::IMAPClient-&gt;new(
      Server =&gt; $imaphost, User =&gt; $login, Password =&gt; $pass, Uid =&gt; 1
  );
  $imap-&gt;select(&quot;demo&quot;);
  my $msgs = $imap-&gt;search(&quot;ALL&quot;);
  for my $h (
   # get the Subject and Date from every message in folder &quot;demo&quot; the
   # first arg is a reference to an array listing all messages in the
   # folder (which is what gets returned by the $imap-&gt;search(&quot;ALL&quot;)
   # method when called in scalar context) and the remaining arguments
   # are the fields to parse out The key is the message number, which
   # in this case we don't care about:
    values %{ $imap-&gt;parse_headers( $msgs , &quot;Subject&quot;, &quot;Date&quot;) } )
  {
      # $h is the value of each element in the hash ref returned
      # from parse_headers, and $h is also a reference to a hash.
      # We'll only print the first occurrence of each field because
      # we don't expect more than one Date: or Subject: line per
      # message.
      print map { &quot;$_:\t$h-&gt;{$_}[0]\n&quot;} keys %$h;
  }
</pre> <h3>recent</h3>
<p>Example:</p>

<pre>  my @recent = $imap-&gt;recent or warn &quot;No recent msgs: $@\n&quot;;
</pre>
<p>The <b>recent</b> method performs an IMAP SEARCH RECENT search against the selected folder and returns an array of sequence numbers (or UID's, if the &quot;Uid&quot; parameter is true) of messages that are recent.</p> <h3>recent_count</h3>
<p>Example:</p>

<pre>  my $count = 0;
  defined($count = $imap-&gt;recent_count($folder))
    or die &quot;recent_count failed: $@\n&quot;;
</pre>
<p>The <b>recent_count</b> method accepts as an argument a folder name. It returns the number of recent messages in the folder (as returned by the IMAP client command &quot;STATUS folder RECENT&quot;), or &quot;undef&quot; in the case of an error. The <b>recent_count</b> method was contributed by Rob Deker (deker@ikimbo.com).</p> <h3>noop</h3>
<p>Example:</p>

<pre>  $imap-&gt;noop or die &quot;noop failed: $@\n&quot;;
</pre>
<p>The <b>noop</b> method performs an IMAP NOOP command. Per RFC3501 this command does nothing and always succeeds. However, if a connection times out or other errors occur while communicating with the server, this method can still fail. This command can be used as a periodic poll to check for (untagged) status updates (new messages, etc.) from the server and also to reset any inactivity/auto-logout timers the server may maintain.</p> <h3>reconnect</h3>
<p>Example:</p>

<pre>  $imap-&gt;noop or $imap-&gt;reconnect or die &quot;noop failed: $@\n&quot;;
</pre>
<p>Attempt to reconnect if the IMAP connection unless $imap is already in the IsConnected state. This method calls &quot;connect&quot; and optionally &quot;select&quot; if a Folder was previously selected. On success, returns the (same) $imap object. On failure &lt;undef&gt; is returned and &quot;LastError&quot; is set.</p>
<p>Version note: method added in Mail::IMAPClient 3.17</p> <h3>rename</h3>
<p>Example:</p>

<pre>  $imap-&gt;rename( $oldname, $nedwname )
    or die &quot;rename failed: $@\n&quot;;
</pre>
<p>The <b>rename</b> method accepts two arguments: the name of an existing folder, and a new name for the folder. The existing folder will be renamed to the new name using the RENAME IMAP client command. <b>rename</b> will return a true value if successful, or &quot;undef&quot; if unsuccessful.</p> <h3>restore_message</h3>
<p>Example:</p>

<pre>  $imap-&gt;restore_message(@msgs) or die &quot;restore_message failed: $@\n&quot;;
</pre>
<p>The <b>restore_message</b> method is used to undo a previous &quot;delete_message&quot; operation (but not if there has been an intervening &quot;expunge&quot; or &quot;close&quot;). The IMAPClient object must be in &quot;Selected&quot; status to use the <b>restore_message</b> method.</p>
<p>The <b>restore_message</b> method accepts a list of arguments. If the &quot;Uid&quot; parameter is not set to a true value, then each item in the list should be either:</p>
<dl> 
<dt>&gt;</dt> 
<dd>a message sequence number,</dd> 
<dt>&gt;</dt> 
<dd>a comma-separated list of message sequence numbers,</dd> 
<dt>&gt;</dt> 
<dd>a reference to an array of message sequence numbers, or</dd>
</dl>
<p>If the &quot;Uid&quot; parameter is set to a true value, then each item in the list should be either:</p>
<dl> 
<dt>&gt;</dt> 
<dd>a message UID,</dd> 
<dt>&gt;</dt> 
<dd>a comma-separated list of UID's, or</dd> 
<dt>&gt;</dt> 
<dd>a reference to an array of message UID's.</dd>
</dl>
<p>The messages identified by the sequence numbers or UID's will have their <i>\Deleted</i> flags cleared, effectively &quot;undeleting&quot; the messages. <b>restore_message</b> returns the number of messages it was able to restore.</p>
<p>Note that <b>restore_messages</b> is similar to calling &quot;&quot;unset_flag&quot;(&quot;\Deleted&quot;,@msgs)&quot;, except that <b>restore_messages</b> returns a (slightly) more meaningful value. Also it's easier to type.</p> <h3>run</h3>
<p>Example:</p>

<pre>  $imap-&gt;run(@args) or die &quot;run failed: $@\n&quot;;
</pre>
<p>The <b>run</b> method is provided to make those uncommon things possible... however, we would like you to contribute the knowledge of missing features with us.</p>
<p>The <b>run</b> method excepts one or two arguments. The first argument is a string containing an IMAP client command, including a tag and all required arguments. The optional second argument is a string to look for that will indicate success. (The default is &quot;/OK.*/&quot;). The <b>run</b> method returns an array (or arrayref in scalar context) of output lines from the command, which you are free to parse as you see fit.</p>
<p>The <b>run</b> method does not do any syntax checking, other than rudimentary checking for a tag.</p>
<p>When <b>run</b> processes the command, it increments the transaction count and saves the command and responses in the History buffer in the same way other commands do. However, it also creates a special entry in the History buffer named after the tag supplied in the string passed as the first argument. If you supply a numeric value as the tag then you may risk overwriting a previous transaction's entry in the History buffer.</p>
<p>If you want the control of <b>run</b> but you don't want to worry about tags then see &quot;tag_and_run&quot;, below.</p> <h3>search</h3>
<p>Example:</p>

<pre>  my $msgs1 = $imap-&gt;search(@args);
  if ($msgs1) {
      print &quot;search matches: @$msgs1&quot;;
  }
  else {
      warn &quot;Error in search: $@\n&quot; if $@;
  }
  # or  note: be sure to quote string properly
  my $msgs2 = $imap-&gt;search( \( $imap-&gt;Quote($msgid), &quot;FROM&quot;, q{&quot;me&quot;} ) )
    or warn &quot;search failed: $@\n&quot;;
  # or  note: be sure to quote string properly
  my $msgs3 = $imap-&gt;search('TEXT &quot;string not in mailbox&quot;')
    or warn &quot;search failed: $@\n&quot;;
</pre>
<p>The <b>search</b> method implements the SEARCH IMAP client command. Any arguments supplied to <b>search</b> are prefixed with a space then appended to the SEARCH IMAP client command. The SEARCH IMAP client command allows for many options and arguments. See RFC3501 for details.</p>
<p>As of version 3.17 <b>search</b> tries to &quot;DWIM&quot; by automatically quoting things that likely need quotes when the words do not match any of the following:</p>

<pre>    ALL ANSWERED BCC BEFORE BODY CC DELETED DRAFT FLAGGED
    FROM HEADER KEYWORD LARGER NEW NOT OLD ON OR RECENT
    SEEN SENTBEFORE SENTON SENTSINCE SINCE SMALLER SUBJECT
    TEXT TO UID UNANSWERED UNDELETED UNDRAFT UNFLAGGED
    UNKEYWORD UNSEEN
</pre>
<p>The following options exist to avoid the automatic quoting (note: caller is responsible for verifying the data sent in these cases is properly escaped/quoted):</p>
<ul> <li>specify a single string/argument in the call to search.</li> <li>specify args as scalar references (SCALAR) and the values of those SCALAR refs will be passed along as-is.</li>
</ul>
<p>The <b>search</b> method returns an array containing sequence numbers of messages that passed the SEARCH IMAP client command's search criteria. If the &quot;Uid&quot; parameter is true then the array will contain message UID's. If <b>search</b> is called in scalar context then a pointer to the array will be passed, instead of the array itself. If no messages meet the criteria then <b>search</b> returns an empty list (when in list context) or &quot;undef&quot; (in scalar context).</p>
<p>Since a valid, successful search can legitimately return zero matches, you may wish to distinguish between a search that correctly returns zero hits and a search that has failed for some other reason (i.e. invalid search parameters). Therefore, the $@ variable will always be cleared before the <i>SEARCH</i> command is issued to the server, and will thus remain empty unless the server gives a <i>BAD</i> or <i>NO</i> response to the <i>SEARCH</i> command.</p> <h3>see</h3>
<p>Example:</p>

<pre>  $imap-&gt;see(@msgs) or die &quot;see failed: $@\n&quot;;
</pre>
<p>The <b>see</b> method accepts a list of one or more messages sequence numbers, or a single reference to an array of one or more message sequence numbers, as its argument(s). It then sets the <i>\Seen</i> flag for those message(s). Of course, if the &quot;Uid&quot; parameter is set to a true value then those message sequence numbers had better be unique message id's, but then you already knew that, didn't you?</p>
<p>Note that specifying &quot;$imap-&gt;see(@msgs)&quot; is just a shortcut for specifying &quot;$imap-&gt;&quot;set_flag&quot;(&quot;Seen&quot;,@msgs)&quot;.</p> <h3>seen</h3>
<p>Example:</p>

<pre>  my @seenMsgs = $imap-&gt;seen or warn &quot;No seen msgs: $@\n&quot;;
</pre>
<p>The <b>seen</b> method performs an IMAP SEARCH SEEN search against the selected folder and returns an array of sequence numbers of messages that have already been seen (ie their <i>\Seen</i> flag is set). If the &quot;Uid&quot; parameter is true then an array of message UID's will be returned instead. If called in scalar context than a reference to the array (rather than the array itself) will be returned.</p> <h3>select</h3>
<p>Example:</p>

<pre>  $imap-&gt;select($folder) or die &quot;select failed: $@\n&quot;;
</pre>
<p>The <b>select</b> method selects a folder and changes the object's state to <i>Selected</i>. It accepts one argument, which is the name of the folder to select.</p> <h3>selectable</h3>
<p>Example:</p>

<pre>  foreach my $f ( grep( $imap-&gt;selectable($_), $imap-&gt;folders ) ) {
      $imap-&gt;select($f);
  }
</pre>
<p>The <b>selectable</b> method accepts one value, a folder name, and returns true if the folder is selectable or false if it is not selectable.</p> <h3>sentbefore</h3>
<p>Example:</p>

<pre>  my @msgs = $imap-&gt;sentbefore($Rfc3501_date)
    or warn &quot;Could not find any msgs sent before $Rfc3501_date: $@\n&quot;;
</pre>
<p>The <b>sentbefore</b> method works just like &quot;sentsince&quot;, below, except it searches for messages that were sent before the date supplied as an argument to the method.</p> <h3>senton</h3>
<p>Example:</p>

<pre>  my @msgs = $imap-&gt;senton($Rfc3501_date)
    or warn &quot;Could not find any messages sent on $Rfc3501_date: $@\n&quot;;
</pre>
<p>The <b>senton</b> method works just like &quot;sentsince&quot;, below, except it searches for messages that were sent on the exact date supplied as an argument to the method.</p> <h3>sentsince</h3>
<p>Example:</p>

<pre>  my @msgs = $imap-&gt;sentsince($Rfc3501_date)
    or warn &quot;Could not find any messages sent since $Rfc3501_date: $@\n&quot;;
</pre>
<p>The <b>sentsince</b> method accepts one argument, a date in either epoch time format (seconds since 1/1/1970, or as output by time and as accepted by localtime) or in the <i>date_text</i> format as defined in RFC3501 (dd-Mon-yyyy, where Mon is the English-language three-letter abbreviation for the month).</p>
<p>It searches for items in the currently selected folder for messages sent since the day whose date is provided as the argument. It uses the RFC822 <i>Date:</i> header to determine the <i>sentsince</i> date. (Actually, it the server that uses the <i>Date:</i> header; this documentation just assumes that the date is coming from the <i>Date:</i> header because that's what RFC3501 dictates.)</p>
<p>In the case of arguments supplied as a number of seconds, the returned result list will include items sent on or after that day, regardless of whether they arrived before the specified time on that day. The IMAP protocol does not support searches at a granularity finer than a day, so neither do I. On the other hand, the only thing I check for in a <i>date_text</i> argument is that it matches the pattern &quot;/\d\d-\D\D\D-\d\d\d\d/&quot; (notice the lack of anchors), so if your server lets you add something extra to a <i>date_text</i> string then so will Mail::IMAPClient.</p>
<p>If you'd like, you can use the &quot;Rfc3501_date&quot; method to convert from epoch time (as returned by time) into an RFC3501 date specification.</p> <h3>separator</h3>
<p>Example:</p>

<pre>  my $sepChar = $imap-&gt;separator(@args)
    or die &quot;Could not get separator: $@\n&quot;;
</pre>
<p>The <b>separator</b> method returns the character used as a separator character in folder hierarchies. On UNIX-based servers, this is often but not necessarily a forward slash (/). It accepts one argument, the name of a folder whose hierarchy's separator should be returned. If no folder name is supplied then the separator for the INBOX is returned, which probably is good enough.</p>
<p>If you want your programs to be portable from IMAP server brand X to IMAP server brand Y, then you should never use hard-coded separator characters to specify subfolders. (In fact, it's even more complicated than that, since some server don't allow any subfolders at all, some only allow subfolders under the &quot;INBOX&quot; folder, and some forbid subfolders in the inbox but allow them &quot;next&quot; to the inbox. Furthermore, some server implementations do not allow folders to contain both subfolders and mail messages; other servers allow this.)</p> <h3>set_flag</h3>
<p>Example:</p>

<pre>  $imap-&gt;set_flag( &quot;Seen&quot;, @msgs )
    or die &quot;Could not set flag: $@\n&quot;;
</pre>
<p>The <b>set_flag</b> method accepts the name of a flag as its first argument and a list of one or more messages sequence numbers, or a single reference to an array of one or more message sequence numbers, as its next argument(s). It then sets the flag specified for those message(s). Of course, if the &quot;Uid&quot; parameter is set to a true value then those message sequence numbers had better be unique message id's, just as you'd expect.</p>
<p>Note that when specifying the flag in question, the preceding backslash (\) is entirely optional. (For you, that is. Mail::IMAPClient still has remember to stick it in there before passing the command to the server if the flag is one of the reserved flags specified in RFC3501. This is in fact so important that the method checks its argument and adds the backslash when necessary, which is why you don't have to worry about it overly much.)</p> <h3>setacl</h3>
<p>Example:</p>

<pre>  $imap-&gt;setacl( $folder, $userid, $aclstring )
    or die &quot;Could not set acl: $@\n&quot;;
</pre>
<p>The <b>setacl</b> method accepts three input arguments, a folder name, a user id (or authentication identifier, to use the terminology of RFC2086), and an access rights modification string. See RFC2086 for more information. (This is somewhat experimental and its implementation may change.)</p> <h3>since</h3>
<p>Example:</p>

<pre>  my @msgs = $imap-&gt;since($date)
    or warn &quot;Could not find any messages since $date: $@\n&quot;;
</pre>
<p>The <b>since</b> method accepts a date in either epoch format (seconds since 1/1/1970, or as output by &quot;time&quot; in perlfunc and as accepted by &quot;localtime&quot; in perlfunc) or in the <i>date_text</i> format as defined in RFC3501 (dd-Mon-yyyy, where Mon is the English-language three-letter abbreviation for the month). It searches for items in the currently selected folder for messages whose internal dates are on or after the day whose date is provided as the argument. It uses the internal system date for a message to determine if that message was sent since the given date.</p>
<p>In the case of arguments supplied as a number of seconds, the returned result list will include items whose internal date is on or after that day, regardless of whether they arrived before the specified time on that day.</p>
<p>If <b>since</b> is called in a list context then it will return a list of messages meeting the <i>SEARCH SINCE</i> criterion, or an empty list if no messages meet the criterion.</p>
<p>If <b>since</b> is called in a scalar context then it will return a reference to an array of messages meeting the <i>SEARCH SINCE</i> criterion, or &quot;undef&quot; if no messages meet the criterion.</p>
<p>Since <b>since</b> is a front-end to &quot;search&quot;, some of the same rules apply. For example, the $@ variable will always be cleared before the <i>SEARCH</i> command is issued to the server, and will thus remain empty unless the server gives a <i>BAD</i> or <i>NO</i> response to the <i>SEARCH</i> command.</p> <h3>size</h3>
<p>Example:</p>

<pre>  my $size = $imap-&gt;size($msgId)
    or die &quot;Could not find size of message $msgId: $@\n&quot;;
</pre>
<p>The <b>size</b> method accepts one input argument, a sequence number (or message UID if the &quot;Uid&quot; parameter is true). It returns the size of the message in the currently selected folder with the supplied sequence number (or UID). The IMAPClient object must be in a <i>Selected</i> state in order to use this method.</p> <h3>sort</h3>
<p>Example:</p>

<pre>  my @msgs = $imap-&gt;sort(@args);
  warn &quot;Error in sort: $@\n&quot; if $@;
</pre>
<p>The <b>sort</b> method is just like the &quot;search&quot; method, only different. It implements the SORT extension as described in <i>https://tools.ietf.org/html/rfc5256</i>. It would be wise to use the &quot;has_capability&quot; method to verify that the SORT capability is available on your server before trying to use the <b>sort</b> method. If you forget to check and you're connecting to a server that doesn't have the SORT capability then <b>sort</b> will return undef. &quot;LastError&quot; will then say you are &quot;BAD&quot;. If your server doesn't support the SORT capability then you'll have to use &quot;search&quot; and then sort the results yourself.</p>
<p>The first argument to <b>sort</b> is a space-delimited list of sorting criteria. The Internet Draft that describes SORT requires that this list be wrapped in parentheses, even if there is only one sort criterion. If you forget the parentheses then the <b>sort</b> method will add them. But you have to forget both of them, or none. This isn't CMS running under VM!</p>
<p>The second argument is a character set to use for sorting. Different character sets use different sorting orders, so this argument is important. Since all servers must support UTF-8 and US-ASCII if they support the SORT capability at all, you can use one of those if you don't have some other preferred character set in mind.</p>
<p>The rest of the arguments are searching criteria, just as you would supply to the &quot;search&quot; method. These are all documented in RFC3501. If you just want all of the messages in the currently selected folder returned to you in sorted order, use <i>ALL</i> as your only search criterion.</p>
<p>The <b>sort</b> method returns an array containing sequence numbers of messages that passed the SORT IMAP client command's search criteria. If the &quot;Uid&quot; parameter is true then the array will contain message UID's. If <b>sort</b> is called in scalar context then a pointer to the array will be passed, instead of the array itself. The message sequence numbers or unique identifiers are ordered according to the sort criteria specified. The sort criteria are nested in the order specified; that is, items are sorted first by the first criterion, and within the first criterion they are sorted by the second criterion, and so on.</p>
<p>The sort method will clear $@ before attempting the <i>SORT</i> operation just as the &quot;search&quot; method does.</p> <h3>starttls</h3>
<p>Example:</p>

<pre>  $imap-&gt;starttls() or die &quot;starttls failed: $@\n&quot;;
</pre>
<p>The <b>starttls</b> method accepts no arguments. This method is used to upgrade an exiting connection which is not authenticated to a TLS/SSL connection by using the IMAP STARTTLS command followed by using the <b>start_SSL</b> class method from IO::Socket::SSL to do the necessary TLS negotiation. The negotiation is done in a blocking fashion with a default <b>Timeout</b> of 30 seconds. The arguments used in the call to <b>start_SSL</b> can be controlled by setting the Mail::IMAPClient &quot;Starttls&quot; attribute to an ARRAY reference containing the desired arguments.</p>
<p>Version note: method added in Mail::IMAPClient 3.22</p> <h3>status</h3>
<p>Example:</p>

<pre>  my @rawdata = $imap-&gt;status( $folder, qw/(Messages)/ )
    or die &quot;Error obtaining status: $@\n&quot;;
</pre>
<p>The <b>status</b> method accepts one argument, the name of a folder (or mailbox, to use RFC3501's terminology), and returns an array containing the results of running the IMAP STATUS client command against that folder. If additional arguments are supplied then they are appended to the IMAP STATUS client command string, separated from the rest of the string and each other with spaces.</p>
<p>If <b>status</b> is not called in an array context then it returns a reference to an array rather than the array itself.</p>
<p>The <b>status</b> method should not be confused with the <b>Status</b> method (with an uppercase 'S'), which returns information about the IMAPClient object. (See the section labeled &quot;Status Methods&quot;, below).</p> <h3>store</h3>
<p>Example:</p>

<pre>  $imap-&gt;store(@args) or die &quot;Could not store: $@\n&quot;;
</pre>
<p>The <b>store</b> method accepts a message sequence number or comma-separated list of message sequence numbers as a first argument, a message data item name, and a value for the message data item. Currently, data items are the word &quot;FLAGS&quot; followed by a space and a list of flags (in parens). The word &quot;FLAGS&quot; can be modified by prefixing it with either a &quot;+&quot; or a &quot;-&quot; (to indicate &quot;add these flags&quot; or &quot;remove these flags&quot;) and by suffixing it with &quot;.SILENT&quot; (which reduces the amount of output from the server; very useful with large message sets). Normally you won't need to call <b>store</b> because there are oodles of methods that will invoke store for you with the correct arguments. Furthermore, these methods are friendlier and more flexible with regards to how you specify your arguments. See for example &quot;see&quot;, &quot;deny_seeing&quot;, &quot;delete_message&quot;, and &quot;restore_message&quot;. Or &quot;mark&quot;, &quot;unmark&quot;, &quot;set_flag&quot;, and &quot;unset_flag&quot;.</p> <h3>subject</h3>
<p>Example:</p>

<pre>  my $subject = $imap-&gt;subject($msg);
</pre>
<p>The <b>subject</b> method accepts one argument, a message sequence number (or a message UID, if the <i>Uid</i> parameter is true). The text in the &quot;Subject&quot; header of that message is returned (without the &quot;Subject: &quot; prefix). This method is a short-cut for:</p>

<pre>  my $subject = $imap-&gt;get_header($msg, &quot;Subject&quot;);
</pre> <h3>subscribed</h3>
<p>Example:</p>

<pre>  my @subscribedFolders = $imap-&gt;subscribed
    or warn &quot;Could not find subscribed folders: $@\n&quot;;
</pre>
<p>The <b>subscribed</b> method works like the <b>folders</b> method, above, except that the returned list (or array reference, if called in scalar context) contains only the subscribed folders.</p>
<p>Like &quot;folders&quot;, you can optionally provide a prefix argument to the <b>subscribed</b> method.</p> <h3>tag_and_run</h3>
<p>Example:</p>

<pre>  my $output = $imap-&gt;tag_and_run(@args)
    or die &quot;Could not tag_and_run: $@\n&quot;;
</pre>
<p>The <b>tag_and_run</b> method accepts one or two arguments. The first argument is a string containing an IMAP client command, without a tag but with all required arguments. The optional second argument is a string to look for that will indicate success (without pattern delimiters). The default is &quot;OK.*&quot;.</p>
<p>The <b>tag_and_run</b> method will prefix your string (from the first argument) with the next transaction number and run the command. It returns an array of output lines from the command, which you are free to parse as you see fit. Using this method instead of <b>run</b> (above) will free you from having to worry about handling the tags (and from worrying about the side affects of naming your own tags).</p> <h3>uidexpunge</h3>
<p>Example:</p>

<pre>  $imap-&gt;uidexpunge(@uids) or die &quot;Could not uidexpunge: $@\n&quot;;
</pre>
<p>The <b>uidexpunge</b> method implements the UID EXPUNGE IMAP (RFC4315 UIDPLUS ext) client command to permanently remove all messages that have the \Deleted flag set and have a UID that is included in the list of UIDs.</p>
<p><b>uidexpunge</b> returns an array or arrayref (scalar context) of output lines returned from the UID EXPUNGE command.</p>
<p><b>uidexpunge</b> returns undef on failure.</p>
<p>If the server does not support the UIDPLUS extension, this method returns undef.</p> <h3>uidnext</h3>
<p>Example:</p>

<pre>  my $nextUid = $imap-&gt;uidnext($folder) or die &quot;uidnext failed: $@\n&quot;;
</pre>
<p>The <b>uidnext</b> method accepts one argument, the name of a folder, and returns the numeric string that is the next available message UID for that folder.</p> <h3>thread</h3>
<p>Example:</p>

<pre>  my $thread = $imap-&gt;thread( $algorithm, $charset, @search_args );
</pre>
<p>The <b>thread</b> method accepts zero to three arguments. The first argument is the threading algorithm to use, generally either <i>ORDEREDSUBJECT</i> or <i>REFERENCES</i>. The second argument is the character set to use, and the third argument is the set of search arguments to use.</p>
<p>If the algorithm is not supplied, it defaults to <i>REFERENCES</i> if available, or <i>ORDEREDSUBJECT</i> if available. If neither of these is available then the <b>thread</b> method returns undef.</p>
<p>If the character set is not specified it will default to <i>UTF-8</i>.</p>
<p>If the search arguments are not specified, the default is <i>ALL</i>.</p>
<p>If <b>thread</b> is called for an object connected to a server that does not support the THREADS extension then the <b>thread</b> method will return &quot;undef&quot;.</p>
<p>The <b>threads</b> method will issue the <i>THREAD</i> command as defined in <i>https://tools.ietf.org/html/rfc5256</i>. It returns an array of threads. Each element in the array is either a message id or a reference to another array of (sub)threads.</p>
<p>If the &quot;Uid&quot; parameter is set to a true value then the message id's returned in the thread structure will be message UID's. Otherwise they will be message sequence numbers.</p> <h3>uidvalidity</h3>
<p>Example:</p>

<pre>  my $validity = $imap-&gt;uidvalidity($folder)
    or die &quot;uidvalidity failed: $@\n&quot;;
</pre>
<p>The <b>uidvalidity</b> method accepts one argument, the name of a folder, and returns the numeric string that is the unique identifier validity value for the folder.</p> <h3>unmark</h3>
<p>Example:</p>

<pre>  $imap-&gt;unmark(@msgs) or die &quot;Could not unmark: $@\n&quot;;
</pre>
<p>The <b>unmark</b> method accepts a list of one or more messages sequence numbers, or a single reference to an array of one or more message sequence numbers, as its argument(s). It then unsets the <i>\Flagged</i> flag for those message(s). Of course, if the &quot;Uid&quot; parameter is set to a true value then those message sequence numbers should really be unique message id's.</p>
<p>Note that specifying &quot;$imap-&gt;unmark(@msgs)&quot; is just a shortcut for specifying &quot;$imap-&gt;unset_flag(&quot;Flagged&quot;,@msgs)&quot;.</p>
<p>Note also that the <i>\Flagged</i> flag is just one of many possible flags. This is a little confusing, but you'll have to get used to the idea that among the reserved flags specified in RFC3501 is one name <i>\Flagged</i>. There is no specific meaning for this flag; it means whatever the mailbox owner (or delegate) wants it to mean when it is turned on.</p> <h3>unseen</h3>
<p>Example:</p>

<pre>  my @unread = $imap-&gt;unseen or warn &quot;Could not find unseen msgs: $@\n&quot;;
</pre>
<p>The <b>unseen</b> method performs an IMAP SEARCH UNSEEN search against the selected folder and returns an array of sequence numbers of messages that have not yet been seen (ie their <i>\Seen</i> flag is not set). If the &quot;Uid&quot; parameter is true then an array of message UID's will be returned instead. If called in scalar context than a pointer to the array (rather than the array itself) will be returned.</p> <h3>unseen_count</h3>
<p>Example:</p>

<pre>  foreach my $f ($imap-&gt;folders) {
      print &quot;The $f folder has &quot;,
        $imap-&gt;unseen_count($f)||0, &quot; unseen messages.\n&quot;;
  }
</pre>
<p>The <b>unseen_count</b> method accepts the name of a folder as an argument and returns the number of unseen messages in that folder. If no folder argument is provided then it returns the number of unseen messages in the currently selected Folder.</p> <h3>unset_flag</h3>
<p>Example:</p>

<pre>  $imap-&gt;unset_flag( &quot;\Seen&quot;, @msgs )
    or die &quot;unset_flag failed: $@\n&quot;;
</pre>
<p>The <b>unset_flag</b> method accepts the name of a flag as its first argument and a list of one or more messages sequence numbers, or a single reference to an array of one or more message sequence numbers, as its next argument(s). It then unsets the flag specified for those message(s). Of course, if the &quot;Uid&quot; parameter is set to a true value then those message sequence numbers had better be unique message id's, just as you'd expect.</p> <h2>Other IMAP Client Commands</h2>
<p>Until release 2.99, when you called a method which did not exist, they where automatically translated into an IMAP call with the same name via an AUTOLOAD hack. This &quot;feature&quot; was removed for various reasons: people made typos in the capitalization of method names, and the program still seemed to work correctly. Besides, it blocked further development of this module, because people did not contribute their private extensions to the protocol implementation.</p> <h3>copy($msg, $folder)</h3>
<p>Copy a message from the currently selected folder in the folder whose name is in $folder</p> <h3>subscribe($folder)</h3>
<p>Subscribe to a folder</p>
<p><b>CAUTION:</b> Once again, remember to quote your quotes (or use the &quot;Quote&quot; method) if you want quotes to be part of the IMAP command string.</p>
<p>You can also use the default method to override the behavior of implemented IMAP methods by changing the case of the method name, preferably to all-uppercase so as not to conflict with the Class method and accessor method namespace. For example, if you don't want the &quot;search&quot; method's behavior (which returns a list of message numbers) but would rather have an array of raw data returned from your &quot;search&quot; operation, you can issue the following snippet:</p>

<pre>  my @raw = $imap-&gt;SEARCH(&quot;SUBJECT&quot;,&quot;Whatever...&quot;);
</pre>
<p>which is slightly more efficient than the equivalent:</p>

<pre>  $imap-&gt;search(&quot;SUBJECT&quot;,&quot;Whatever...&quot;);
  my @raw = $imap-&gt;Results;
</pre>
<p>Of course you probably want the search results tucked nicely into a list for you anyway, in which case you might as well use the &quot;search&quot; method.</p> <h2>Parameters</h2>
<p>There are several parameters that influence the behavior of an IMAPClient object. Each is set by specifying a named value pair during new method invocation as follows:</p>

<pre>  my $imap = Mail::IMAPClient-&gt;new ( parameter  =&gt; &quot;value&quot;,
      parameter2 =&gt; &quot;value&quot;,
      ...
  );
</pre>
<p>Parameters can also be set after an object has been instantiated by using the parameter's eponymous accessor method like this:</p>

<pre>  my $imap = Mail::IMAPClient-&gt;new;
     $imap-&gt;parameter( &quot;value&quot;);
     $imap-&gt;parameter2(&quot;value&quot;);
</pre>
<p>The eponymous accessor methods can also be used without arguments to obtain the current value of the parameter as follows:</p>

<pre>  my $imap = Mail::IMAPClient-&gt;new;
     $imap-&gt;parameter( &quot;value&quot;);
     $imap-&gt;parameter2(&quot;value&quot;);
    ...    # A whole bunch of awesome Perl code, omitted for brevity
  my $forgot  = $imap-&gt;parameter;
  my $forgot2 = $imap-&gt;parameter2;
</pre>
<p>Note that in these examples I'm using 'parameter' and 'parameter2' as generic parameter names. The IMAPClient object doesn't actually have parameters named 'parameter' and 'parameter2'. On the contrary, the available parameters are:</p> <h3>Authmechanism</h3>
<p>Example:</p>

<pre>  $imap-&gt;Authmechanism(&quot;CRAM-MD5&quot;);
  # or
  my $authmech = $imap-&gt;Authmechanism();
</pre>
<p>If specified, the <i>Authmechanism</i> causes the specified authentication mechanism to be used whenever Mail::IMAPClient would otherwise invoke <b>login</b>. If the value specified for the <i>Authmechanism</i> parameter is not a valid authentication mechanism for your server then you will never ever be able to log in again for the rest of your Perl script, probably. So you might want to check, like this:</p>

<pre>  my $authmech = &quot;CRAM-MD5&quot;;
  $imap-&gt;has_capability($authmech) and $imap-&gt;Authmechanism($authmech);
</pre>
<p>Of course if you know your server supports your favorite authentication mechanism then you know, so you can then include your <i>Authmechanism</i> with your <b>new</b> call, as in:</p>

<pre>  my $imap = Mail::IMAPClient-&gt;new(
      User    =&gt; $user,
      Passord =&gt; $passord,
      Server  =&gt; $server,
      Authmechanism  =&gt; $authmech,
      %etc
  );
</pre>
<p>If <i>Authmechanism</i> is supplied but <i>Authcallback</i> is not then you had better be supporting one of the authentication mechanisms that Mail::IMAPClient supports &quot;out of the box&quot; (such as CRAM-MD5).</p> <h3>Authcallback</h3>
<p>Example:</p>

<pre>  $imap-&gt;Authcallback( \&amp;callback );
</pre>
<p>This specifies a default callback to the default authentication mechanism (see &quot;Authmechanism&quot;, above). Together, these two methods replace automatic calls to login with automatic calls that look like this (sort of):</p>

<pre>  $imap-&gt;authenticate($imap-&gt;Authmechanism,$imap-&gt;Authcallback);
</pre>
<p>If <i>Authmechanism</i> is supplied but <i>Authcallback</i> is not then you had better be supporting one of the authentication mechanisms that Mail::IMAPClient supports &quot;out of the box&quot; (such as CRAM-MD5).</p> <h3>Authuser</h3>
<p>The <i>Authuser</i> parameter is used by the DIGEST-MD5 &quot;Authmechanism&quot;.</p>
<p>Typically when you authenticate the username specified in the User parameter is used. However, when using the DIGEST-MD5 <i>Authmechanism</i> the <i>Authuser</i> can be used to specify a different username for the login.</p>
<p>This can be useful to mark messages as seen for the <i>Authuser</i> if you don't know the password of the user as the seen state is often a per-user state.</p> <h3>Buffer</h3>
<p>Example:</p>

<pre>  $Buffer = $imap-&gt;Buffer();
  # or:
  $imap-&gt;Buffer($new_value);
</pre>
<p>The <i>Buffer</i> parameter sets the size of a block of I/O. It is ignored unless &quot;Fast_io&quot;, below, is set to a true value (the default), or unless you are using the &quot;migrate&quot; method. It's value should be the number of bytes to attempt to read in one I/O operation. The default value is 4096.</p>
<p>When using the &quot;migrate&quot; method, you can often achieve dramatic improvements in throughput by adjusting this number upward. However, doing so also entails a memory cost, so if set too high you risk losing all the benefits of the &quot;migrate&quot; method's chunking algorithm. Your program can thus terminate with an &quot;out of memory&quot; error and you'll have no one but yourself to blame.</p>
<p>Note that, as hinted above, the <i>Buffer</i> parameter affects the behavior of the &quot;migrate&quot; method regardless of whether you have &quot;Fast_io&quot; turned on. Believe me, you don't want to go around migrating tons of mail without using buffered I/O!</p> <h3>Clear</h3>
<p>Example:</p>

<pre>  $Clear = $imap-&gt;Clear();
  # or:
  $imap-&gt;Clear($integer);
</pre>
<p>The name of this parameter, for historical reasons, is somewhat misleading. It should be named <i>Wrap</i>, because it specifies how many transactions are stored in the wrapped history buffer. But it didn't always work that way; the buffer used to actually get cleared. The name though remains the same in the interests of backwards compatibility.</p>
<p><i>Clear</i> specifies that the object's history buffer should be wrapped after every <i>n</i> transactions, where <i>n</i> is the value specified for the <i>Clear</i> parameter. Calling the eponymous <b>Clear</b> method without an argument will return the current value of the <i>Clear</i> parameter but will not cause clear the history buffer to wrap.</p>
<p>Setting <i>Clear</i> to 0 turns off automatic history buffer wrapping, and setting it to 1 turns off the history buffer facility (except for the last transaction, which cannot be disabled without breaking the IMAPClient module). Setting <i>Clear</i> to 0 will not cause an immediate clearing of the history buffer; setting it to 1 (or any other number) will (except of course for that inevitable last transaction).</p>
<p>The default <i>Clear</i> value is set to five (5) in order to conserve memory.</p> <h3>Compress</h3>
<p>If set, Mail::IMAPClient attempts to enable use of the RFC4978 COMPRESS DEFLATE extension. This requires that the server supports this CAPABILITY. This attribute can be set to a true value to enable or an ARRAYREF to control the arguments used in the call to <b>Compress::Zlib::deflateInit()</b>.</p>
<p>Mail::IMAPClient will automatically use Compress::Zlib to deflate/inflate the data to/from the server. This attribute is used in the &quot;login&quot; method.</p>
<p>See also &quot;compress&quot; and &quot;capability&quot;.</p>
<p>Version note: attribute added in Mail::IMAPClient 3.30</p> <h3>Debug</h3>
<p>Example:</p>

<pre>  $Debug = $imap-&gt;Debug();
  # or:
  $imap-&gt;Debug($true_or_false);
</pre>
<p>Sets the debugging flag to either a true or false value. Can be supplied with the &quot;new&quot; method call or separately by calling the <b>Debug</b> object method. Use of this parameter is strongly recommended when debugging scripts and required when reporting bugs.</p> <h3>Debug_fh</h3>
<p>Example:</p>

<pre>  $Debug_fh = $imap-&gt;Debug_fh();
  # or:
  $imap-&gt;Debug_fh($fileHandle);
</pre>
<p>Specifies the file handle to which debugging information should be printed. It can either a file handle object reference or a file handle glob. The default is to print debugging info to STDERR.</p>
<p>For example, you can:</p>

<pre>  use Mail::IMAPClient;
  use IO::File;
  # set $user, $pass, and $server here
  my $dh = IO::File-&gt;new(&quot;&gt;debugging.output&quot;)
    or die &quot;Can't open debugging.output: $!\n&quot;;
  my $imap = Mail::IMAPClient-&gt;new(
      User=&gt;$user, Password=&gt;$pass, Server=&gt;$server, Debug=&gt;1, Debug_fh =&gt; $dh
  );
</pre>
<p>which is the same as:</p>

<pre>  use Mail::IMAPClient;
  use IO::File;
  # set $user, $pass, and $server here
  my $imap = Mail::IMAPClient-&gt;new(
      User     =&gt; $user,
      Password =&gt; $pass,
      Server   =&gt; $server,
      Debug    =&gt; &quot;yes, please&quot;,
      Debug_fh =&gt; IO::File-&gt;new(&quot;&gt;debugging.output&quot;)
        || die &quot;Can't open debugging.output: $!\n&quot;
  );
</pre>
<p>You can also:</p>

<pre>  use Mail::IMAPClient;
  # set $user, $pass, and $server here
  open(DBG,&quot;&gt;debugging.output&quot;)
    or die &quot;Can't open debugging.output: $!\n&quot;;
  my $imap = Mail::IMAPClient-&gt;new(
    User=&gt;$user, Password=&gt;$pass, Server=&gt;$server, Debug=&gt; 1, Debug_fh =&gt; *DBG
  );
</pre>
<p>Specifying this parameter is not very useful unless &quot;Debug&quot; is set to a true value.</p> <h3>Domain</h3>
<p>The <i>Domain</i> parameter is used by the NTLM &quot;Authmechanism&quot;. The domain is an optional parameter for NTLM authentication.</p> <h3>EnableServerResponseInLiteral</h3>
<p>Removed in 2.99_01 (now autodetect)</p> <h3>Fast_io</h3>
<p>Example:</p>

<pre>  $Fast_io = $imap-&gt;Fast_io();
  # or:
  $imap-&gt;Fast_io($true_or_false);
</pre>
<p>The <i>Fast_io</i> parameter controls whether or not the Mail::IMAPClient object will attempt to use non-blocking I/O on the IMAP socket. It is turned on by default (unless the caller provides the socket to be used).</p>
<p>See also &quot;Buffer&quot;.</p> <h3>Folder</h3>
<p>Example:</p>

<pre>  $Folder = $imap-&gt;Folder();
  # or:
  $imap-&gt;Folder($new_value);
</pre>
<p>The <i>Folder</i> parameter returns the name of the currently-selected folder (in case you forgot). It can also be used to set the name of the currently selected folder, which is completely unnecessary if you used the &quot;select&quot; method (or &quot;select&quot;'s read-only equivalent, the &quot;examine&quot; method) to select it.</p>
<p>Note that setting the <i>Folder</i> parameter does not automatically select a new folder; you use the &quot;select&quot; or &quot;examine&quot; object methods for that. Generally, the <i>Folder</i> parameter should only be queried (by using the no-argument form of the <b>Folder</b> method). You will only need to set the <i>Folder</i> parameter if you use some mysterious technique of your own for selecting a folder, which you probably won't do.</p> <h3>Ignoresizeerrors</h3>
<p>Certain (caching) servers, like Exchange 2007, often report the wrong message size. Instead of chopping the message into a size that it fits the specified size, the reported size will be simply ignored when this parameter is set to 1.</p> <h3>Keepalive</h3>
<p>Some firewalls and network gear like to timeout connections prematurely if the connection sits idle. The <b>Keepalive</b> parameter, when set to a true value, affects the behavior of &quot;new&quot; and &quot;Socket&quot; by enabling SO_KEEPALIVE on the socket.</p>
<p>Version note: attribute added in Mail::IMAPClient 3.17</p> <h3>Maxcommandlength</h3>
<p>The <b>Maxcommandlength</b> attribute is used by <b>fetch()</b> to limit length of commands sent to a server. The default is 1000 chars, following the recommendation of RFC2683 section 3.2.1.5.</p>
<p><b>Note</b>: this attribute should also be used for several other methods but this has not yet been implemented please feel free to file bugs for methods where you run into problems with this.</p>
<p>This attribute should remove the need for utilities like imapsync to create their own <b>split()</b> functions and instead allows Mail::IMAPClient to DWIM.</p>
<p>In practice, this parameter has proven to be useful to overcome a limit of 8000 octets for UW-IMAPD and 16384 octets for Courier/Cyrus IMAP servers.</p>
<p>Version note: attribute added in Mail::IMAPClient 3.17</p> <h3>Maxtemperrors</h3>
<p>Example:</p>

<pre>  $Maxtemperrors = $imap-&gt;Maxtemperrors();
  # or:
  $imap-&gt;Maxtemperrors($number);
</pre>
<p>The <i>Maxtemperrors</i> parameter specifies the number of times a read or write operation is allowed to fail on a &quot;Resource Temporarily Available&quot; (e.g. EAGAIN) error. The default setting is <i>undef</i> which means there is no limit.</p>
<p>Setting this parameter to the string &quot;unlimited&quot; (instead of undef) to ignore &quot;Resource Temporarily Unavailable&quot; errors is deprecated.</p>
<p><b>Note</b>: This setting should be used with caution and may be removed in a future release. Setting this can cause methods to return to the caller before data is received (and then handled) properly thereby possibly then leaving the module in a bad state. In the future, this behavior may be changed in an attempt to avoid this situation.</p> <h3>Password</h3>
<p>Example:</p>

<pre>  $Password = $imap-&gt;Password();
  # or:
  $imap-&gt;Password($new_value);
</pre>
<p>Specifies the password to use when logging into the IMAP service on the host specified in the <i>Server</i> parameter as the user specified in the <i>User</i> parameter. Can be supplied with the <b>new</b> method call or separately by calling the <b>Password</b> object method.</p>
<p>If <i>Server</i>, <i>User</i>, and <i>Password</i> are all provided to the &quot;new&quot; method, then the newly instantiated object will be connected to the host specified in <i>Server</i> (at either the port specified in <i>Port</i> or the default port 143) and then logged on as the user specified in the <i>User</i> parameter (using the password provided in the <i>Password</i> parameter). See the discussion of the &quot;new&quot; method, below.</p> <h3>Peek</h3>
<p>Example:</p>

<pre>  $Peek = $imap-&gt;Peek();
  # or:
  $imap-&gt;Peek($true_or_false);
</pre>
<p>Setting <i>Peek</i> to a true value will prevent the &quot;body_string&quot;, &quot;message_string&quot; and &quot;message_to_file&quot; methods from automatically setting the <i>\Seen</i> flag. Setting &quot;Peek&quot; to 0 (zero) will force &quot;body_string&quot;, &quot;message_string&quot;, &quot;message_to_file&quot;, and &quot;parse_headers&quot; to always set the <i>\Seen</i> flag.</p>
<p>The default is to set the seen flag whenever you fetch the body of a message but not when you just fetch the headers. Passing <i>undef</i> to the eponymous <b>Peek</b> method will reset the <i>Peek</i> parameter to its pristine, default state.</p> <h3>Port</h3>
<p>Example:</p>

<pre>  $Port = $imap-&gt;Port();
  # or:
  $imap-&gt;Port($new_value);
</pre>
<p>Specifies the port on which the IMAP server is listening. A default value of 993 (if &quot;Ssl&quot; is true) or 143 is set during a call to &quot;connect&quot; if no value is provided by the caller. This argument can be supplied with the &quot;new&quot; method call or separately by calling the &quot;Port&quot; object method.</p> <h3>Prewritemethod</h3>
<p><i>Prewritemethod</i> parameter should contain a reference to a subroutine that will do &quot;special things&quot; to data before it is sent to the IMAP server (such as encryption or signing).</p>
<p>This method will be called immediately prior to sending an IMAP client command to the server. Its first argument is a reference to the <i>Mail::IMAPClient</i> object and the second argument is a string containing the command that will be sent to the server. Your <i>Prewritemethod</i> should return a string that has been signed or encrypted or whatever; this returned string is what will actually be sent to the server.</p>
<p>Your <i>Prewritemethod</i> will probably need to know more than this to do whatever it does. It is recommended that you tuck all other pertinent information into a hash, and store a reference to this hash somewhere where your method can get to it, possibly in the <i>Mail::IMAPClient</i> object itself.</p>
<p>Note that this method should not actually send anything over the socket connection to the server; it merely converts data prior to sending.</p>
<p>See also &quot;Readmethod&quot;.</p> <h3>Ranges</h3>
<p>Example:</p>

<pre>  $imap-&gt;Ranges(1);
  # or:
  my $search = $imap-&gt;search(@search_args);
  if ( $imap-&gt;Ranges) { # $search is a MessageSet object
      print &quot;This is my condensed search result: $search\n&quot;;
      print &quot;This is every message in the search result: &quot;,
        join(&quot;,&quot;,@$search),&quot;\n;
  }
</pre>
<p>If set to a true value, then the &quot;search&quot; method will return a Mail::IMAPClient::MessageSet object if called in a scalar context, instead of the array reference that <b>fetch</b> normally returns when called in a scalar context. If set to zero or if undefined, then <b>search</b> will continue to return an array reference when called in scalar context.</p>
<p>This parameter has no affect on the <b>search</b> method when <b>search</b> is called in a list context.</p> <h3>RawSocket</h3>
<p>Example: <br/> $socket = $imap-&gt;RawSocket; <br/> # or: <br/> $imap-&gt;RawSocket($socketh);</p>
<p>The <i>RawSocket</i> method can be used to obtain the socket handle of the current connection (say, to do I/O on the connection that is not otherwise supported by Mail::IMAPClient) or to replace the current socket with a new handle (for instance an SSL handle, see IO::Socket::SSL, but be sure to see the &quot;Socket&quot; method as well).</p>
<p>If you supply a socket handle yourself, either by doing something like:</p>

<pre>        $imap=Mail::IMAPClient-&gt;new(RawSocket =&gt; $sock, User =&gt; ... );
</pre>
<p>or by doing something like:</p>

<pre>        $imap = Mail::IMAPClient-&gt;new(User =&gt; $user,
                    Password =&gt; $pass, Server =&gt; $host);
        # blah blah blah
        $imap-&gt;RawSocket($ssl);
</pre>
<p>then it will be up to you to establish the connection AND to authenticate, either via the &quot;login&quot; method, or the fancier &quot;authenticate&quot;, or, since you know so much anyway, by just doing raw I/O against the socket until you're logged in. If you do any of this then you should also set the &quot;State&quot; parameter yourself to reflect the current state of the object (i.e. Connected, Authenticated, etc).</p>
<p>Note that no operation will be attempted on the socket when this method is called. In particular, after the TCP connections towards the IMAP server is established, the protocol mandates the server to send an initial greeting message, and you will have to explicitly cope with this message before doing any other operation, e.g. trying to call &quot;login&quot;. Caveat emptor.</p>
<p>For a more DWIM approach to setting the socket see &quot;Socket&quot;.</p> <h3>Readmethod</h3>
<p>Example:</p>

<pre>  $imap-&gt;Readmethod(   # IMAP, HANDLE, BUFFER, LENGTH, OFFSET
      sub {
          my ( $self, $handle, $buffer, $count, $offset ) = @_;
          my $rc = sysread( $handle, $$buffer, $count, $offset );
          # do something useful here...
      }
  );
</pre>
<p><b>Readmethod</b> should contain a reference to a subroutine that will replace sysread. The subroutine will be passed the following arguments: first the used Mail::IMAPClient object. Second, a reference to a socket. Third, a reference to a scalar variable into which data is read (BUFFER). The data placed here should be &quot;finished data&quot;, so if you are decrypting or removing signatures then be sure to do that before you place data into this buffer. Fourth, the number of bytes requested to be read; the LENGTH of the request. Lastly, the OFFSET into the BUFFER where the data should be read. If not supplied it should default to zero.</p>
<p>Note that this method completely replaces reads from the connection to the server, so if you define one of these then your subroutine will have to actually do the read. It is for things like this that we have the &quot;Socket&quot; parameter and eponymous accessor method.</p>
<p>Your <i>Readmethod</i> will probably need to know more than this to do whatever it does. It is recommended that you tuck all other pertinent information into a hash, and store a reference to this hash somewhere where your method can get to it, possibly in the <i>Mail::IMAPClient</i> object itself.</p>
<p>See also &quot;Prewritemethod&quot;.</p> <h3>Readmoremethod</h3>
<p><b>Readmoremethod</b> should contain a reference to a subroutine that will replace/enhance the behavior of the internal <b>_read_more()</b> method. The subroutine will be passed the following arguments: first the used Mail::IMAPClient object. Second, a reference to a socket. Third, a timeout value which is used as the timeout value for <b>CORE::select()</b> by default. Depending upon changes/features introduced by Readmethod changes may be required here.</p>
<p>Version note: attribute added in Mail::IMAPClient 3.30</p> <h3>Reconnectretry</h3>
<p>If an IMAP connection sits idle too long, the connection may be closed by the server or firewall, etc. The <b>Reconnectretry</b> parameter, when given a positive integer value, will cause Mail::IMAPClient to retrying IMAP commands up to X times when an EPIPE or ECONNRESET error occurs. This is disabled (0) by default.</p>
<p>See also &quot;Keepalive&quot;</p>
<p>Version note: attribute added in Mail::IMAPClient 3.17</p> <h3>Server</h3>
<p>Example:</p>

<pre>  $Server = $imap-&gt;Server();
  # or:
  $imap-&gt;Server($hostname);
</pre>
<p>Specifies the hostname or IP address of the host running the IMAP server. If provided as part of the &quot;new&quot; method call, then the new IMAP object will automatically be connected at the time of instantiation. (See the &quot;new&quot; method, below.) Can be supplied with the &quot;new&quot; method call or separately by calling the <b>Server</b> object method.</p> <h3>Showcredentials</h3>
<p>Normally debugging output will mask the login credentials when the plain text login mechanism is used. Setting <i>Showcredentials</i> to a true value will suppress this, so that you can see the string being passed back and forth during plain text login. Only set this to true when you are debugging problems with the IMAP LOGIN command, and then turn it off right away when you're finished working on that problem.</p>
<p>Example:</p>

<pre>  print &quot;This is very risky!\n&quot; if $imap-&gt;Showcredentials();
  # or:
  $imap-&gt;Showcredentials(0);    # mask credentials again
</pre> <h3>Socket</h3>
<p><b>PLEASE NOTE</b> The semantics of this method has changed as of version 2.99_04 of this module. If you need the old semantics use &quot;RawSocket&quot;.</p>
<p>Example:</p>

<pre>  $Socket = $imap-&gt;Socket();
  # or:
  $imap-&gt;Socket($socket_fh);
</pre>
<p>The <i>Socket</i> method can be used to obtain the socket handle of the current connection. This may be necessary to do I/O on the connection that is not otherwise supported by Mail::IMAPClient) or to replace the current socket with a new handle (for instance an SSL handle, see IO::Socket::SSL).</p>
<p>If you supply a socket handle yourself, either by doing something like:</p>

<pre>  $imap = Mail::IMAPClient-&gt;new( Socket =&gt; $sock, User =&gt; ... );
</pre>
<p>or by doing something like:</p>

<pre>  $imap = Mail::IMAPClient-&gt;new(
    User =&gt; $user, Password =&gt; $pass, Server =&gt; $host
  );
  $imap-&gt;Socket($ssl);
</pre>
<p>then you are responsible for establishing the connection, i.e. make sure that $ssl in the example is a valid and connected socket.</p>
<p>This method is primarily used to provide a drop-in replacement for IO::Socket::(INET|IP), used by &quot;connect&quot; by default. In fact, this method is called by &quot;connect&quot; itself after having established a suitable IO::Socket::(INET|IP) socket connection towards the target server; for this reason, this method also carries the normal operations associated with &quot;connect&quot;, namely:</p>
<ul> <li>read the initial greeting message from the server;</li> <li>call &quot;login&quot; if the conditions apply (see &quot;connect&quot; for details);</li> <li>leave the <i>Mail::IMAPClient</i> object in a suitable state.</li>
</ul>
<p>For these reasons, the following example will work &quot;out of the box&quot;:</p>

<pre>   use IO::Socket::SSL;
   my $imap = Mail::IMAPClient-&gt;new
    ( User     =&gt; 'your-username',
      Password =&gt; 'your-password',
      Socket   =&gt; IO::Socket::SSL-&gt;new
      (  Proto    =&gt; 'tcp',
         PeerAddr =&gt; 'some.imap.server',
         PeerPort =&gt; 993, # IMAP over SSL standard port
      ),
   );
</pre>
<p>If you need more control over the socket, e.g. you have to implement a fancier authentication method, see &quot;RawSocket&quot;.</p> <h3>Starttls</h3>
<p>If an IMAP connection must start TLS/SSL after connecting to a server then set this attribute. If the value is set to an arrayref then they will be used as arguments to IO::Socket::SSL-&gt;start_SSL. By default this connection is set to blocking while establishing the connection with a timeout of 30 seconds. The socket will be reset to the original blocking/non-blocking value after a successful TLS negotiation has occurred. The arguments used in the call to start_SSL can be controlled by setting this attribute to an ARRAY reference containing the desired arguments.</p>
<p>Version note: attribute added in Mail::IMAPClient 3.22</p> <h3>Socketargs</h3>
<p>The arguments used in the call to IO::Socket::{UNIX|INET|IP|SSL}-&gt;new can be controlled by setting this attribute to an ARRAY reference containing the desired arguments.</p>
<p>For example, to always pass MultiHomed =&gt; 1 to IO::Socket::...-&gt;new the following can be used:</p>

<pre>  $imap = Mail::IMAPClient-&gt;new(
    ..., Socketargs =&gt; [ MultiHomed =&gt; 1 ], ...
  );
</pre>
<p>See also &quot;Ssl&quot; for specific control of the args to IO::Socket::SSL.</p>
<p>Version note: attribute added in Mail::IMAPClient 3.34</p> <h3>Ssl</h3>
<p>If an IMAP connection requires SSL you can set the Ssl attribute to '1' and Mail::IMAPClient will automatically use IO::Socket::SSL instead of IO::Socket::(INET|IP) to connect to the server. This attribute is used in the &quot;connect&quot; method. The arguments used in the call to IO::Socket::SSL-&gt;new can be controlled by setting this attribute to an ARRAY reference containing the desired arguments.</p>
<p>See also &quot;connect&quot; for details on connection initiation and &quot;Socket&quot; and &quot;Rawsocket&quot; if you need to take more control of connection management.</p>
<p>Version note: attribute added in Mail::IMAPClient 3.18</p> <h3>Supportedflags</h3>
<p>Especially when &quot;migrate()&quot; is used, the receiving peer may need to be configured explicitly with the list of supported flags; that may be different from the source IMAP server.</p>
<p>The names are to be specified as an ARRAY. Black-slashes and casing will be ignored.</p>
<p>You may also specify a CODE reference, which will be called for each of the flags separately. In this case, the flags are not (yet) normalized. The returned lists of the CODE calls are shape the resulting flag list.</p> <h3>Timeout</h3>
<p>Example:</p>

<pre>  $Timeout = $imap-&gt;Timeout();
  # or:
  $imap-&gt;Timeout($seconds);
</pre>
<p>Specifies the timeout value in seconds for reads (default is 600). Specifying a <i>Timeout</i> will prevent Mail::IMAPClient from blocking in a read.</p>
<p>Since timeouts are implemented via the Perl select operator, the <i>Timeout</i> parameter may be set to a fractional number of seconds. Setting <i>Timeout</i> to 0 (zero) disables the timeout feature.</p> <h3>Uid</h3>
<p>Example:</p>

<pre>  $Uid = $imap-&gt;Uid();
  # or:
  $imap-&gt;Uid($true_or_false);
</pre>
<p>If &quot;Uid&quot; is set to a true value (i.e. 1) then the behavior of the &quot;fetch&quot;, &quot;search&quot;, &quot;copy&quot;, and &quot;store&quot; methods (and their derivatives) is changed so that arguments that would otherwise be message sequence numbers are treated as message UID's and so that return values (in the case of the &quot;search&quot; method and its derivatives) that would normally be message sequence numbers are instead message UID's.</p>
<p>Internally this is implemented as a switch that, if turned on, causes methods that would otherwise issue an IMAP FETCH, STORE, SEARCH, or COPY client command to instead issue UID FETCH, UID STORE, UID SEARCH, or UID COPY, respectively. The main difference between message sequence numbers and message UID's is that, according to RFC3501, UID's must not change during a session and should not change between sessions, and must never be reused. Sequence numbers do not have that same guarantee and in fact may be reused right away.</p>
<p>Since folder names also have a unique identifier (UIDVALIDITY), which is provided when the folder is &quot;select&quot;ed or &quot;examine&quot;d or by doing something like &quot;$imap-&gt;status($folder,&quot;UIDVALIDITY&quot;), it is possible to uniquely identify every message on the server, although normally you won't need to bother.</p>
<p>The methods currently affected by turning on the &quot;Uid&quot; flag are:</p>

<pre>  copy            fetch
  search          store
  message_string  message_uid
  body_string     flags
  move            size
  parse_headers   thread
</pre>
<p>Note that if for some reason you only want the &quot;Uid&quot; parameter turned on for one command, then you can choose between the following two snippets, which are equivalent:</p>
<p>Example 1:</p>

<pre>  $imap-&gt;Uid(1);
  my @uids = $imap-&gt;search('SUBJECT',&quot;Just a silly test&quot;); #
  $imap-&gt;Uid(0);
</pre>
<p>Example 2:</p>

<pre>  my @uids;
  foreach $r ($imap-&gt;UID(&quot;SEARCH&quot;,&quot;SUBJECT&quot;,&quot;Just a silly test&quot;) {
      chomp $r;
      $r =~ s/\r$//;
      $r =~ s/^\*\s+SEARCH\s+// or next;
      push @uids, grep(/\d/,(split(/\s+/,$r)));
  }
</pre>
<p>In the second example, we used the default method to issue the UID IMAP client command, being careful to use an all-uppercase method name so as not to inadvertently call the &quot;Uid&quot; accessor method. Then we parsed out the message UIDs manually, since we don't have the benefit of the built-in &quot;search&quot; method doing it for us.</p>
<p>Please be very careful when turning the &quot;Uid&quot; parameter on and off throughout a script. If you loose track of whether you've got the &quot;Uid&quot; parameter turned on you might do something sad, like deleting the wrong message. Remember, like all eponymous accessor methods, the <b>Uid</b> method without arguments will return the current value for the &quot;Uid&quot; parameter, so do yourself a favor and check. The safest approach is probably to turn it on at the beginning (or just let it default to being on) and then leave it on. (Remember that leaving it turned off can lead to problems if changes to a folder's contents cause resequencing.)</p>
<p>By default, the &quot;Uid&quot; parameter is turned on.</p> <h3>User</h3>
<p>Example:</p>

<pre>  $User = $imap-&gt;User();
  # or:
  $imap-&gt;User($userid);
</pre>
<p>Specifies the userid to use when logging into the IMAP service. Can be supplied with the &quot;new&quot; method call or separately by calling the <b>User</b> object method.</p>
<p>Parameters can be set during &quot;new&quot; method invocation by passing named parameter/value pairs to the method, or later by calling the parameter's eponymous object method.</p> <h2>Status Methods</h2>
<p>There are several object methods that return the status of the object. They can be used at any time to check the status of an IMAPClient object, but are particularly useful for determining the cause of failure when a connection and login are attempted as part of a single &quot;new&quot; method invocation. The status methods are:</p> <h3>Escaped_history</h3>
<p>Example:</p>

<pre>  my @history = $imap-&gt;Escaped_history;
</pre>
<p>The <b>Escaped_history</b> method is almost identical to the <b>History</b> method. Unlike the <b>History</b> method, however, server output transmitted literally will be wrapped in double quotes, with all double quotes, backslashes escaped. If called in a scalar context, <b>Escaped_history</b> returns an array reference rather than an array.</p>
<p><b>Escaped_history</b> is useful if you are retrieving output and processing it manually, and you are depending on the above special characters to delimit the data. It is not useful when retrieving message contents; use <b>message_string</b> or <b>body_string</b> for that.</p> <h3>Escaped_results</h3>
<p>Example:</p>

<pre>  my @results = $imap-&gt;Escaped_results;
</pre>
<p>The <b>Escaped_results</b> method is almost identical to the <b>Results</b> method. Unlike the <b>Results</b> method, however, server output transmitted literally will be wrapped in double quotes, with all double quotes, backslashes escaped. If called in a scalar context, <b>Escaped_results</b> returns an array reference rather than an array.</p>
<p><b>Escaped_results</b> is useful if you are retrieving output and processing it manually, and you are depending on the above special characters to delimit the data. It is not useful when retrieving message contents; use <b>message_string</b> or <b>body_string</b> for that.</p> <h3>History</h3>
<p>Example:</p>

<pre>  my @history = $imap-&gt;History;
</pre>
<p>The <b>History</b> method is almost identical to the &quot;Results&quot; method. Unlike the &quot;Results&quot; method, however, the IMAP command that was issued to create the results being returned is not included in the returned results. If called in a scalar context, <b>History</b> returns an array reference rather than an array.</p> <h3>IsUnconnected</h3>
<p>returns a true value if the object is currently in an &quot;Unconnected&quot; state.</p> <h3>IsConnected</h3>
<p>returns a true value if the object is currently in either a &quot;Connected&quot;, &quot;Authenticated&quot;, or &quot;Selected&quot; state.</p> <h3>IsAuthenticated</h3>
<p>returns a true value if the object is currently in either an &quot;Authenticated&quot; or &quot;Selected&quot; state.</p> <h3>IsSelected</h3>
<p>returns a true value if the object is currently in a &quot;Selected&quot; state.</p> <h3>LastError</h3>
<p>Internally <b>LastError</b> is implemented just like a parameter (as described in &quot;Parameters&quot;, above). There is a <i>LastError</i> attribute and an eponymous accessor method which returns the <i>LastError</i> text string describing the last error condition encountered by the server.</p>
<p>Note that some errors are more serious than others, so <i>LastError</i>'s value is only meaningful if you encounter an error condition that you don't like. For example, if you use the &quot;exists&quot; method to see if a folder exists and the folder does not exist, then an error message will be recorded in <i>LastError</i> even though this is not a particularly serious error. On the other hand, if you didn't use &quot;exists&quot; and just tried to &quot;select&quot; a non-existing folder, then &quot;select&quot; would return &quot;undef&quot; after setting <i>LastError</i> to something like &quot;NO SELECT failed: Can't open mailbox &quot;mailbox&quot;: no such mailbox&quot;. At this point it would be useful to print out the contents of <i>LastError</i> as you die.</p> <h3>LastIMAPCommand</h3>
<p>New in version 2.0.4, <b>LastIMAPCommand</b> returns the exact IMAP command string to be sent to the server. Useful mainly in constructing error messages when &quot;LastError&quot; just isn't enough.</p> <h3>Report</h3>
<p>The <b>Report</b> method returns an array containing a history of the IMAP session up to the point that <b>Report</b> was called. It is primarily meant to assist in debugging but can also be used to retrieve raw output for manual parsing. The value of the &quot;Clear&quot; parameter controls how many transactions are in the report.</p> <h3>Results</h3>
<p>The <b>Results</b> method returns an array containing the results of one IMAP client command. It accepts one argument, the transaction number of the command whose results are to be returned. If transaction number is unspecified then <b>Results</b> returns the results of the last IMAP client command issued. If called in a scalar context, <b>Results</b> returns an array reference rather than an array.</p> <h3>State</h3>
<p>The <b>State</b> method returns a numerical value that indicates the current status of the IMAPClient object. If invoked with an argument, it will set the object's state to that value. If invoked without an argument, it behaves just like &quot;Status&quot;, below.</p>
<p>Normally you will not have to invoke this function. An exception is if you are bypassing the Mail::IMAPClient module's &quot;connect&quot; and/or &quot;login&quot; modules to set up your own connection (say, for example, over a secure socket), in which case you must manually do what the &quot;connect&quot; and &quot;login&quot; methods would otherwise do for you.</p> <h3>Status</h3>
<p>The <b>Status</b> method returns a numerical value that indicates the current status of the IMAPClient object. (Not to be confused with the &quot;status&quot; method, all lower-case, which is the implementation of the <i>STATUS</i> IMAP client command.)</p> <h3>Transaction</h3>
<p>The <b>Transaction</b> method returns the tag value (or transaction number) of the last IMAP client command.</p> <h2>Custom Authentication Mechanisms</h2>
<p>If you just want to use plain text authentication or any of the supported &quot;Advanced Authentication Mechanisms&quot; then there is no need to read this section.</p>
<p>There are a number of methods and parameters that you can use to build your own authentication mechanism. All of the methods and parameters discussed in this section are described in more detail elsewhere in this document. This section provides a starting point for building your own authentication mechanism.</p>
<p>There are <i>many</i> authentication mechanisms out there, if your preferred mechanism is not currently supported but you manage to get it working please consider donating them to this module. Patches and suggestions are always welcome.</p>
<p>Support for add-on authentication mechanisms in Mail::IMAPClient is pretty straight forward. You create a callback to be used to provide the response to the server's challenge. The &quot;Authcallback&quot; parameter contains a reference to the callback, which can be an anonymous subroutine or a named subroutine. Then, you identify your authentication mechanism, either via the &quot;Authmechanism&quot; parameter or as an argument to &quot;authenticate&quot;.</p>
<p>You may also need to provide a subroutine to encrypt (or whatever) data before it is sent to the server. The &quot;Prewritemethod&quot; parameter must contain a reference to this subroutine. And, you will need to decrypt data from the server; a reference to the subroutine that does this must be stored in the &quot;Readmethod&quot; parameter.</p>
<p>This framework is based on the assumptions that a) the mechanism you are using requires a challenge-response exchange, and b) the mechanism does not fundamentally alter the exchange between client and server but merely wraps the exchange in a layer of encryption. It also assumes that the line-oriented nature of the IMAP conversation is preserved; authentication mechanisms that break up messages into blocks of a predetermined size may still be possible but will certainly be more difficult to implement.</p>
<p>Alternatively, if you have access to <b>imtest</b>, a utility included in the Cyrus IMAP distribution, you can use that utility to broker your communications with the IMAP server. This is quite easy to implement. An example, <i>examples/imtestExample.pl</i>, can be found in the &quot;examples&quot; subdirectory of the source distribution.</p>
<p>The following list summarizes the methods and parameters that you may find useful in implementing advanced authentication:</p>
<dl> 
<dt>The authenticate method</dt> 
<dd>The &quot;authenticate&quot; method uses the &quot;Authmechanism&quot; parameter to determine how to authenticate with the server see the method documentation for details.</dd> 
<dt>Socket and RawSocket</dt> 
<dd>The &quot;Socket&quot; and &quot;RawSocket&quot; methods provide access to the socket connection. The socket is typically automatically created by the &quot;connect&quot; method, but if you are implementing an advanced authentication technique you may choose to set up your own socket connection and then set this parameter manually, bypassing the <b>connect</b> method completely. This is also useful if you want to use IO::Socket::(INET|IP) alternatives like IO::Socket::SSL and need full control. <p>&quot;RawSocket&quot; simply gets/sets the socket without attempting any interaction on it. In this case, you have to be sure to handle all the preliminary operations and manually set the Mail::IMAPClient object in sync with its actual status with respect to this socket (see below for additional parameters regarding this, especially the &quot;State&quot; parameter).</p> <p>Unlike &quot;RawSocket&quot;, &quot;Socket&quot; attempts to carry on preliminary connection phases if the conditions apply. If both parameters are present, this takes the precedence over &quot;RawSocket&quot;. If &quot;Starttls&quot; is set, then the &quot;starttls&quot; method will be called by &quot;Socket&quot;.</p> <p><b>PLEASE NOTE</b> As of version 2.99_04 of this module, semantics for &quot;Socket&quot; have changed to make it more &quot;DWIM&quot;. &quot;RawSocket&quot; was introduced as a replacement for the &quot;Socket&quot; parameter in older version.</p> </dd> 
<dt>State, Server, User, Password, Proxy and Domain Parameters</dt> 
<dd>If you need to make your own connection to the server and perform your authentication manually, then you can set these parameters to keep your Mail::IMAPClient object in sync with its actual status. Of these, only the &quot;State&quot; parameter is always necessary. The others need to be set only if you think your program will need them later.</dd> 
<dt>Authmechanism</dt> 
<dd>Set this to the value that AUTHENTICATE should send to the server as the authentication mechanism. If you are brokering your own authentication then this parameter may be less useful. It exists primarily so that you can set it when you call &quot;new&quot; to instantiate your object. The &quot;new&quot; method will call &quot;connect&quot;, which will call &quot;login&quot;. If &quot;login&quot; sees that you have set an <b>Authmechanism</b> then it will call <b>authenticate</b>, using your <b>Authmechanism</b> and <b>Authcallback</b> parameters as arguments.</dd> 
<dt>Authcallback</dt> 
<dd>The &quot;Authcallback&quot;, if set, holds a pointer to a subroutine (CODEREF). The &quot;login&quot; method will use this as the callback argument to the <b>authenticate</b> method if the <b>Authmechanism</b> and <b>Authcallback</b> parameters are both set. If you set <b>Authmechanism</b> but not <b>Authcallback</b> then the default callback for your mechanism will be used. All supported authentication mechanisms have a default callback; in every other case not supplying the callback results in an error. <p>Most advanced authentication mechanisms require a challenge-response exchange. After the &quot;authenticate&quot; method sends &quot;&lt;tag&gt; AUTHENTICATE &lt;Authmechanism&gt;\015\012&quot; to the IMAP server, the server replies with a challenge. The &quot;authenticate&quot; method then invokes the code whose reference is stored in the <b>Authcallback</b> parameter as follows:</p>  <pre>  $Authcallback-&gt;( $challenge, $imap )
    </pre> <p>where $Authcallback is the code reference stored in the <b>Authcallback</b> parameter, $challenge is the challenge received from the IMAP server, and $imap is a pointer to the Mail::IMAPClient object. The return value from the <b>Authcallback</b> routine should be the response to the challenge, and that return value will be sent by the &quot;authenticate&quot; method to the server.</p> </dd> 
<dt>Prewritemethod/Readmethod</dt> 
<dd>The <b>Prewritemethod</b> can hold a subroutine that will do whatever encryption is necessary and then return the result to the caller so it in turn can be sent to the server. <p>The <b>Readmethod</b> can hold a subroutine to be used to replace <b>sysread</b> usually performed by Mail::IMAPClient.</p> <p>See &quot;Prewritemethod&quot; and &quot;Readmethod&quot; for details.</p> </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Please file bug reports via https://github.com/plobbes/mail-imapclient/issues</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>  Copyright (C) 1999-2003 The Kernen Group, Inc.
  Copyright (C) 2007-2009 Mark Overmeer
  Copyright (C) 2010-2021 Phil Pearl (Lobbes)
  All rights reserved.
</pre>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.0 or, at your option, any later version of Perl 5 you may have available.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See either the GNU General Public License or the Artistic License for more details.</p>
