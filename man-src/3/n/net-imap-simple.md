---
title: "Net::IMAP::Simple(3)"
name: "net-imap-simple"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-imap-simple/"
description: "Net::IMAP::Simple – Perl extension for simple IMAP account handling."
---

<p>Net::IMAP::Simple – Perl extension for simple IMAP account handling.</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict;
    use warnings;
    use Net::IMAP::Simple;
    use Email::Simple;
    # Create the object
    my $imap = Net::IMAP::Simple-&gt;new('imap.example.com') ||
       die "Unable to connect to IMAP: $Net::IMAP::Simple::errstr\n";
    # Log on
    if(!$imap-&gt;login('user','pass')){
        print STDERR "Login failed: " . $imap-&gt;errstr . "\n";
        exit(64);
    }
    # Print the subject's of all the messages in the INBOX
    my $nm = $imap-&gt;select('INBOX');
    for(my $i = 1; $i &lt;= $nm; $i++){
        if($imap-&gt;seen($i)){
            print "*";
        } else {
            print " ";
        }
        my $es = Email::Simple-&gt;new(join '', @{ $imap-&gt;top($i) } );
        printf("[%03d] %s\n", $i, $es-&gt;header('Subject'));
    }
    $imap-&gt;quit;</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple way to access IMAP accounts.</p> <h2>OBJECT CREATION METHOD</h2>
<pre>    my $imap = Net::IMAP::Simple-&gt;new( $server [ :port ]);
    # OR
    my $imap = Net::IMAP::Simple-&gt;new( $server [, option_name =&gt; option_value ] );
</pre> <h3>new</h3>
<p>This class method constructs a new Net::IMAP::Simple object. It takes one required parameter which is the server to connect to, and additional optional parameters.</p>
<p>The server parameter may specify just the server, or both the server and port number. To specify an alternate port, separate it from the server with a colon (&quot;:&quot;), &quot;example.com:5143&quot;.</p>
<p>On success an object is returned. On failure, nothing is returned and an error message is set to $Net::IMAP::Simple.</p>
<p>See &quot;PREAUTH&quot; below for a special hostname invocation that doesn't use Sockets (internally).</p>
<p>Options are provided as a hash to new():</p>
<dl> 
<dt>port =&gt; int</dt> 
<dd>Assign the port number (default: 143)</dd> 
<dt>timeout =&gt; int (default: 90)</dt> 
<dd>Connection timeout in seconds.</dd> 
<dt>retry =&gt; int (default: 1)</dt> 
<dd>Attempt to retry the connection attmpt (x) times before giving up</dd> 
<dt>retry_delay =&gt; int (default: 5)</dt> 
<dd>Wait (x) seconds before retrying a connection attempt</dd> 
<dt>use_v6 =&gt; BOOL</dt> 
<dd>If set to true, attempt to use IPv6 sockets rather than IPv4 sockets. <p>This option requires the IO::Socket::INET6 module</p> </dd> 
<dt>use_ssl =&gt; BOOL</dt> 
<dd>If set to true, attempt to use IO::Socket::SSL sockets rather than vanilla sockets. <p>Note that no attempt is made to check the certificate validity by default. This is terrible personal security but matches the previous behavior of this module. Please consider using &quot;find_ssl_defaults&quot; below.</p> <p>This option requires the IO::Socket::SSL module</p> </dd> 
<dt>ssl_version =&gt; version</dt> 
<dd>This should be one or more of the following (space separated): SSLv3 SSLv2 TLSv1. If you specify, for example, &quot;SSLv3 SSLv2&quot; then IO::Socket::SSL will attempt auto negotiation. At the time of this writing, the default string was v3/v2 auto negotiation -- it may have changed by the time you read this. <p>Warning: setting this will also set &quot;use_ssl&quot;.</p> </dd> 
<dt>find_ssl_defaults =&gt; []</dt> 
<dd>Looks in some standard places for CA certificate libraries and if found sets reasonable defaults along the lines of the following.  <pre>    ssl_options =&gt; [ SSL_ca_path =&gt; &quot;/etc/ssl/certs/&quot;,
        SSL_verify_mode =&gt; IO::Socket::SSL::SSL_VERIFY_PEER() ]
    </pre> <p>Warning: setting this will also set &quot;use_ssl&quot;.</p> </dd> 
<dt>ssl_options =&gt; []</dt> 
<dd>You may provide your own IO::Socket::SSL options if you desire to do so. It is completely overridden by &quot;find_ssl_defaults&quot; above.</dd> 
<dt>bindaddr =&gt; str</dt> 
<dd>Assign a local address to bind</dd> 
<dt>use_select_cache =&gt; BOOL</dt> 
<dd>Enable select() caching internally</dd> 
<dt>select_cache_ttl =&gt; int</dt> 
<dd>The number of seconds to allow a select cache result live before running &quot;$imap-&gt;select()&quot; again.</dd> 
<dt>debug =&gt; BOOL | \*HANDLE | warn | file:name</dt> 
<dd>Enable debugging output. If &quot;\*HANDLE&quot; is a valid file handle, debugging will be written to it. If it is the string &quot;warn&quot; then the debugging will be written using the warn command. If it is a string of the form &quot;file:name&quot; then the named file will be opened for append and the debugs written to it. Otherwise debugging will be written to &quot;STDOUT&quot;</dd> 
<dt>readline_callback =&gt; CODE</dt> 
<dd>You may choose to pass a callback function for the purpose of pre-processing lines before they are handed to the rest of the Net::IMAP::Simple internals. This can be handy for animating a spinner or modifying the IMAP behavior.</dd>
</dl> <h2>PREAUTH</h2>
<p>Rather than passing a port number and issuing a login, in some situations it may be convenient to authenticate with (for example) ssh and simply invoke (for example) dovecot by hand.</p>
<p>If the server name starts with &quot;cmd:&quot;, then Net::IMAP::Simple will issue the command rather than building sockets. This is a typical setup:</p>

<pre>    my $cmd = &quot;ssh -C mailhost dovecot --exec-mail imap&quot;;
    my $imap = Net::IMAP::Simple-&gt;new(&quot;cmd:$cmd&quot;);
     # $imap-&gt;login(); ... don't need this
    my $number_of_messages = $imap-&gt;select(&quot;INBOX&quot;);
</pre> <h2>METHODS</h2>
<dl> 
<dt>starttls</dt> 
<dd> <pre>    $imap-&gt;starttls;
    </pre> <p>If you start an IMAP session and wish to upgrade to SSL later, you can use this function to start TLS. This function will try to &quot;require&quot; IO::Socket::SSL and Net::SSLeay at runtime.</p> </dd> 
<dt>login</dt> 
<dd> <pre>  my $inbox_msgs = $imap-&gt;login($user, $passwd);
    </pre> <p>This method takes two required parameters, a username and password. This pair is authenticated against the server. If authentication is successful TRUE (1) will be returned</p> <p>Nothing is returned on failure and the errstr() error handler is set with the error message.</p> </dd> 
<dt>status</dt> 
<dd> <pre>    my $num_messages                     = $imap-&gt;status($folder);
    my ($unseen, $recent, $num_messages) = $imap-&gt;status($folder);
    </pre> <p>Issue a &quot;STATUS&quot; command. The &quot;STATUS&quot; command counts messages without altering the state of the named (optionally) mailbox. It returns either the number of messages, or the number of unseen messages, recent, and the total number of messages.</p> <p>$folder is an optional argument. status() will use the current mailbox or &quot;INBOX&quot; if the $folder argument is not provided.</p> <p>This method does not use caching.</p> <p>This method can also query custom status values. The first argument to the function (if any) is assumed to be the folder name, so the folder argument is required when trying to query custom status values.</p>  <pre>    my ($f1, $f2) = $imap-&gt;status($folder, qw(f1 f2));
    my $f2        = $imap-&gt;status($folder, qw(f1 f2));
    </pre> </dd> 
<dt>uidnext</dt> 
<dd> <pre>    my $uidnext = $imap-&gt;uidnext($folder);
    </pre> <p>Return the &quot;UIDNEXT&quot; value for a mailbox. The $folder argument is optional. This is really just an alias for</p>  <pre>    my $uidnext = $imap-&gt;status($folder, qw(uidnext));
    </pre> <p>with the mild difference that it can compute the folder argument for you</p> </dd> 
<dt>uidvalidity</dt> 
<dd> <pre>    my $uidvalidity = $imap-&gt;uidnext($folder);
    </pre> <p>Return the &quot;UIDVALIDITY&quot; value for a mailbox. The $folder argument is optional. This is also an alias for the status call like uidnext() above.</p> </dd> 
<dt>uid</dt> 
<dd>This function is actually an alias for &quot;$imap-&gt;uidsearch($msg_range)&quot;.  <pre>    my($uid)= $imap-&gt;uid($msgno);
    my @uid = $imap-&gt;uid($msg_range); # eg 4:14  or 15,4,14
    </pre> <p>Return the &quot;UID&quot; value(s) for a message. These unique IDs &quot;<i>must</i>&quot; stay the same during the session and &quot;<i>should</i>&quot; stay the same between sessions. Whether they stay the same depends on the &quot;UIDVALIDITY&quot; value; see: above and RFC3501.</p> <p>Warning, although you might thing @uid should contain the &quot;UID&quot;s for 15, then 4, then 14 in the example above; most IMAP servers seem to return the UIDs in increasing order. Normally the sequence numbers are in increasing order also, so it all maches up.</p>  <pre>    my ($uid4, $uid14, $uid15) = $imap-&gt;uid(&quot;15,4,14&quot;); # warning
    </pre> <p>One final note, this gives the size of the search match, not the uid like you might expect:</p>  <pre>    my $uid_search_result_list_size = $imap-&gt;uid('3'); # probably always 1
    </pre> </dd> 
<dt>seq</dt> 
<dd> <pre>    my $seq = $imap-&gt;seq($uids);
    my @seq = $imap-&gt;seq($uids); # eg 58888:58900
    </pre> <p>Rather like uid() above, but maps uids to sequence numbers.</p> </dd> 
<dt>select</dt> 
<dd> <pre>    my $num_messages = $imap-&gt;select($folder);
    </pre> <p>Selects a folder named in the single required parameter. The number of messages in that folder is returned on success. On failure, nothing is returned and the errstr() error handler is set with the error message.</p> </dd> 
<dt>examine</dt> 
<dd>This is very nearly a synonym for select(). The only real difference is that the EXAMINE command is sent to the server instead of SELECT. Net::IMAP::Simple is otherwise unaware of the read-only-ness of the mailbox.</dd> 
<dt>close</dt> 
<dd> <pre>    $imap-&gt;close;
    </pre> <p>Un-selects the current mailbox, leaving no mailbox selected.</p> </dd> 
<dt>messages</dt> 
<dd> <pre>    print &quot;Messages in Junk Mail -- &quot; . $imap-&gt;messages(&quot;INBOX.Junk Mail&quot;) .  &quot;\n&quot;;
    </pre> <p>This method is an alias for &quot;$imap-&gt;select&quot;</p> </dd> 
<dt>flags</dt> 
<dd> <pre>    print &quot;Available server flags: &quot; . join(&quot;, &quot;, $imap-&gt;flags) . &quot;\n&quot;;
    </pre> <p>This method accepts an optional folder name and returns the current available server flags as a list, for the selected folder. If no folder name is provided the last folder &quot;$imap-&gt;select&quot;'ed will be used.</p> <p>This method uses caching.</p> </dd> 
<dt>separator</dt> 
<dd>Returns the folder separator (technically &quot;hierarchy separator&quot;, rfc3501§6.3.8) for the server.</dd> 
<dt>recent</dt> 
<dd> <pre>    print &quot;Recent messages value: &quot; . $imap-&gt;recent . &quot;\n&quot;;
    </pre> <p>This method accepts an optional folder name and returns the 'RECENT' value provided durning a SELECT result set. If no folder name is provided the last folder &quot;$imap-&gt;select&quot;'ed will be used.</p> <p>This method uses caching.</p> <p>See also: search</p> </dd> 
<dt>unseen</dt> 
<dd> <pre>    print &quot;Unseen messages value: &quot; . $imap-&gt;unseen . &quot;\n&quot;;
    </pre> <p>This method accepts an optional folder name and returns the 'UNSEEN' value provided during a SELECT command result. If no folder name is provided the last folder &quot;$imap-&gt;select&quot;'ed will be used. If a folder name <i>is</i> provided, this will issue a SELECT first.</p> <p>This method uses caching.</p> <p>If the server does not provide UNSEEN during SELECT -- surprisingly common -- this method will fall back and use STATUS to determine the unseen count.</p> <p><b>NOTE</b>: This is not the opposite of seen below. The UNSEEN value varies from server to server, but according to the IMAP specification, it should be the <i>number of the first unseen message</i>, in the case the flag is provided. (If the flag is not provided, users would have to use the SEARCH command to find it.)</p> <p>See also: search</p> </dd> 
<dt>current_box</dt> 
<dd> <pre>   print &quot;Current Mail Box folder: &quot; . $imap-&gt;current_box . &quot;\n&quot;;
    </pre> <p>This method returns the current working mail box folder name.</p> </dd> 
<dt>top</dt> 
<dd> <pre>    my $header = $imap-&gt;top( $message_number ); print for @{$header};
    </pre> <p>This method accepts a message number as its required parameter. That message will be retrieved from the currently selected folder. On success this method returns a list reference containing the lines of the header. Nothing is returned on failure and the errstr() error handler is set with the error message.</p> </dd> 
<dt>seen</dt> 
<dd> <pre>    defined( my $seen = $imap-&gt;seen( $message_number ) )
        or warn &quot;problem testing for \Seen: &quot;
              . $imap-&gt;errstr;
    print &quot;msg #$message_number has been \Seen!&quot; if $seen;
    </pre> <p>A message number is the only required parameter for this method. The message's &quot;\Seen&quot; flag will be examined and if the message has been seen a true value is returned. A defined false value is returned if the message does not have the &quot;\Seen&quot; flag set. The undefined value is returned when an error has occurred while checking the flag status.</p> <p><b>NOTE</b>: This is not the opposite of unseen above. This issues a &quot;FETCH&quot; command and checks to see if the given message has been &quot;\Seen&quot; before.</p> </dd> 
<dt>deleted</dt> 
<dd> <pre>    defined( my $deleted = $imap-&gt;deleted( $message_number ) )
        or warn &quot;problem testing for \Deleted: &quot;
              . $imap-&gt;errstr;
    print &quot;msg #$message_number has been \Deleted!&quot; if $deleted;
    </pre> <p>A message number is the only required parameter for this method. The message's &quot;\Deleted&quot; flag will be examined and if the message has been deleted a true value is returned. A defined false value is returned if the message does not have the &quot;\Deleted&quot; flag set. The undefined value is returned when an error has occurred while checking the flag status.</p> </dd> 
<dt>list</dt> 
<dd> <pre>    my $message_size  = $imap-&gt;list($message_number);
    my $mailbox_sizes = $imap-&gt;list;
    </pre> <p>This method returns size information for a message, as indicated in the single optional parameter, or all messages in a mailbox. When querying a single message a scalar value is returned. When listing the entire mailbox a hash is returned. On failure, nothing is returned and the errstr() error handler is set with the error message.</p> </dd> 
<dt>fetch</dt> 
<dd> <pre>  my $headers = $imap-&gt;fetch(&quot;1:5&quot;)
    </pre> <p>Fetch the headers for messages 1-5 in the current folder.</p>  <pre>  for my $midx ( keys %$headers ) {
      for my $hdr in ($headers-&gt;{$midx}) {
          say &quot;$hdr&quot;
          # In many situations the headers will be parsed and may not be simple
          # strings (e.g., with the SimpleX RecDescent parse). The simplest
          # way to get a feel for the output is to use a dumper on it.
      }
  }
    </pre> </dd> 
<dt>get</dt> 
<dd> <pre>  my $message = $imap-&gt;get( $message_number ) or die $imap-&gt;errstr;
  my @message_lines = $map-&gt;get( $message_number ) or die $imap-&gt;errstr;
  my $part = $imap-&gt;get( $message_number, '1.1' ) or die $imap-&gt;errstr;
  my @part_lines = $imap-&gt;get( $message_number, '1.1' ) or die $imap-&gt;errstr;
    </pre> <p>This method fetches a message and returns its lines as an array or, the actual message. On failure, either an empty list is returned and the errstr() error handler is set with the error message.</p> <p>Optionally, a part can be specified in order to fetch a specific portion of a message. This is the raw, encoded body of the message part. The part number is a set of zero or more part specifiers delimited by periods. Every message has at least one part. Specifying a part of '1' returns the raw, encoded body. This is only useful if you know the header information such as encoding.</p> <p>Historically, get() returned the array of lines as a reference to the array instead of returning the message or the array itself. Please note that it still does this, although it may be deprecated in the future.</p> <p>The scalar result returned is actually a blessed arrayref with the stringify member overloaded. If you're intending to use the resulting message as a string more than once, it <i>may</i> make sense to force the stringification first.</p>  <pre>    my $message = $imap-&gt;get(1);
       $message = &quot;$message&quot;; # force stringification
    </pre> <p>It is not normally necessary to do this.</p> </dd> 
<dt>put</dt> 
<dd> <pre>  $imap-&gt;put( $mailbox_name, $message, @flags ) or warn $imap-&gt;errstr;
    </pre> <p>Save a message to the server under the folder named $mailbox_name. You may optionally specify flags for the mail (e.g. &quot;\Seen&quot;, &quot;\Answered&quot;), but they must start with a slash.</p> <p>If $message is an arrayref, the lines will be printed correctly.</p> </dd> 
<dt>put_with_date</dt> 
<dd> <pre>  $imap-&gt;put_with_date( $mailbox_name, $message, $date, @flags ) or warn $imap-&gt;errstr;
    </pre> <p>Save a message to the server under the folder named $mailbox_name just like the put method above, but supplying a date will set the IMAP server internal date for the message if supported per RFC 3501 Section 6.3.11.</p> <p>Note when using this with Gmail it expects the date format to be: DD-Mon-YYYY hh:mm:ss tz for example 31-Dec-2016 12:59:59 -0500</p> </dd> 
<dt>msg_flags</dt> 
<dd> <pre>    my @flags = $imap-&gt;msg_flags( $message_number );
    my $flags = $imap-&gt;msg_flags( $message_number );
    # aught to come out roughly the same
    print &quot;Flags on message #$message_number: @flags\n&quot;;
    print &quot;Flags on message #$message_number: $flags\n&quot;;
    </pre> <p>Detecting errors with this member functions is usually desirable. In the scalar context, detecting an error is synonymous with testing for defined.</p>  <pre>    if( defined( my $flags = $imap-&gt;msg_flags($num) ) ) {
        # it has $flags!
    } else {
        warn &quot;problem listing flags for message #$num: &quot;
           . $imap-&gt;errstr;
    }
    </pre> <p>In list context, you must call waserr() to test for success.</p>  <pre>    my @flags = $imap-&gt;msg_flags($num);
    warn &quot;problem listing flags for msg #$num: &quot;
       . $imap-&gt;errstr if $imap-&gt;waserr;
    </pre> </dd> 
<dt>getfh</dt> 
<dd> <pre>  my $file = $imap-&gt;getfh( $message_number ); print &lt;$file&gt;;
    </pre> <p>On success this method returns a file handle pointing to the message identified by the required parameter. On failure, nothing is returned and the errstr() error handler is set with the error message.</p> </dd> 
<dt>quit</dt> 
<dd> <pre>  $imap-&gt;quit;
  OR
  $imap-&gt;quit(BOOL);
    </pre> <p>This method logs out of the IMAP server, expunges the selected mailbox, and closes the connection. No error message will ever be returned from this method.</p> <p>Optionally if BOOL is TRUE (1) then a hard quit is performed which closes the socket connection. This hard quit will still issue both EXPUNGE and LOGOUT commands however the response is ignored and the socket is closed after issuing the commands.</p> </dd> 
<dt>logout</dt> 
<dd> <pre>  $imap-&gt;logout;
    </pre> <p>This method is just like the quit method except that it does not have a hard quit option and it does not expunge the mailbox before it hangs up and closes the socket.</p> </dd> 
<dt>last</dt> 
<dd> <pre>  my $message_number = $imap-&gt;last;
    </pre> <p>This method returns the message number of the last message in the selected mailbox, since the last time the mailbox was selected. On failure, nothing is returned and the errstr() error handler is set with the error message.</p> </dd> 
<dt>delete</dt> 
<dd> <pre>  print &quot;Gone!&quot; if $imap-&gt;delete( $message_number );
    </pre> <p>This method sets the &quot;\Deleted&quot; flag on the given message (or messages). On success it returns true, false on failure and the errstr() error handler is set with the error message. If the flag was already there, no error is produced. I takes either a message number or &quot;sequence set&quot; as the only argument. Note that messages aren't actually deleted until they are expunged (see expunge_mailbox).</p> </dd> 
<dt>undelete</dt> 
<dd> <pre>  print &quot;Resurrected!&quot; if $imap-&gt;undelete( $message_number );
    </pre> <p>This method removes the &quot;\Deleted&quot; flag on the given message. On success it returns true, false on failure and the errstr() error handler is set with the error message. If the flag wasn't there, no error is produced.</p> </dd> 
<dt>see</dt> 
<dd> <pre>  print &quot;You've seen message #$msgno&quot; if $imap-&gt;see( $messageno );
    </pre> <p>This method sets the &quot;\Seen&quot; flag on the given message. On success it returns true, false on failure and the errstr() error handler is set with the error message. If the flag was already there, no error is produced.</p> </dd> 
<dt>unsee</dt> 
<dd> <pre>  print &quot;You've not seen message #$msgno&quot; if $imap-&gt;unsee( $messageno );
    </pre> <p>This method removes the &quot;\Seen&quot; flag on the given message. On success it returns true, false on failure and the errstr() error handler is set with the error message. If the flag wasn't there, no error is produced.</p> </dd> 
<dt>add_flags</dt> 
<dd>delete and see above really just call this function for those flags.  <pre>   $imap-&gt;add_flags( $msgno, qw(\Seen \Deleted) )
        or die $imap-&gt;errstr;
    </pre> </dd> 
<dt>sub_flags</dt> 
<dd>unsee above really just calls this function for that flag.  <pre>   $imap-&gt;sub_flags( $msgno, '\Seen' ) or die $imap-&gt;errstr;
    </pre> </dd> 
<dt>mailboxes</dt> 
<dd> <pre>  my @boxes   = $imap-&gt;mailboxes;
  my @folders = $imap-&gt;mailboxes(&quot;Mail/%&quot;);
  my @lists   = $imap-&gt;mailboxes(&quot;lists/perl/*&quot;, &quot;/Mail/&quot;);
    </pre> <p>This method returns a list of mailboxes. When called with no arguments it recurses from the IMAP root to get all mailboxes. The first optional argument is a mailbox path and the second is the path reference. RFC 3501 section 6.3.8 has more information.</p> <p>On failure nothing is returned and the errstr() error handler is set with the error message.</p> </dd> 
<dt>mailboxes_subscribed</dt> 
<dd> <pre>  my @boxes   = $imap-&gt;mailboxes_subscribed;
  my @folders = $imap-&gt;mailboxes_subscribed(&quot;Mail/%&quot;);
  my @lists   = $imap-&gt;mailboxes_subscribed(&quot;lists/perl/*&quot;, &quot;/Mail/&quot;);
    </pre> <p>This method returns a list of mailboxes subscribed to. When called with no arguments it recurses from the IMAP root to get all mailboxes. The first optional argument is a mailbox path and the second is the path reference. RFC 3501 has more information.</p> <p>On failure nothing is returned and the errstr() error handler is set with the error message.</p> </dd> 
<dt>create_mailbox</dt> 
<dd> <pre>  print &quot;Created&quot; if $imap-&gt;create_mailbox( &quot;/Mail/lists/perl/advocacy&quot; );
    </pre> <p>This method creates the mailbox named in the required argument. Returns true on success, false on failure and the errstr() error handler is set with the error message.</p> </dd> 
<dt>expunge_mailbox</dt> 
<dd> <pre>  my @expunged = $imap-&gt;expunge_mailbox( &quot;/Mail/lists/perl/advocacy&quot; );
  die $imap-&gt;errstr if $imap-&gt;waserr;
  my $expunged = $imap-&gt;expunge_mailbox( &quot;/Mail/lists/perl/advocacy&quot; )
      or die $imap-&gt;errstr;
    </pre> <p>This method removes all mail marked as deleted in the mailbox named in the required argument. Returns either the number of messages that were expunged, or the indexes of those messages -- which has a questionable usefulness since it tends to return numbers that don't relate to the message numbers marked with the &quot;\Deleted&quot; flags.</p> <p>If 0 messages were expunged without error, the function will return 0E0 so it will still test true, but also evaluate to 0.</p> <p>In list context, you must call waserr() to test for success.</p> </dd> 
<dt>delete_mailbox</dt> 
<dd> <pre>  print &quot;Deleted&quot; if $imap-&gt;delete_mailbox( &quot;/Mail/lists/perl/advocacy&quot; );
    </pre> <p>This method deletes the mailbox named in the required argument. Returns true on success, false on failure and the errstr() error handler is set with the error message.</p> </dd> 
<dt>rename_mailbox</dt> 
<dd> <pre>  print &quot;Renamed&quot; if $imap-&gt;rename_mailbox( $old =&gt; $new );
    </pre> <p>This method renames the mailbox in the first required argument to the mailbox named in the second required argument. Returns true on success, false on failure and the errstr() error handler is set with the error message.</p> </dd> 
<dt>folder_subscribe</dt> 
<dd> <pre>  print &quot;Subscribed&quot; if $imap-&gt;folder_subscribe( &quot;/Mail/lists/perl/advocacy&quot; );
    </pre> <p>This method subscribes to the folder. Returns true on success, false on failure and the errstr() error handler is set with the error message.</p> </dd> 
<dt>folder_unsubscribe</dt> 
<dd> <pre>  print &quot;Unsubscribed&quot; if $imap-&gt;folder_unsubscribe( &quot;/Mail/lists/perl/advocacy&quot; );
    </pre> <p>This method un-subscribes to the folder. Returns true on success, false on failure and the errstr() error handler is set with the error message.</p> </dd> 
<dt>copy</dt> 
<dd> <pre>  print &quot;copied&quot; if $imap-&gt;copy( $message_number, $mailbox );
    </pre> <p>This method copies the message number (or &quot;sequence set&quot;) in the currently selected mailbox to the folder specified in the second argument. Both arguments are required. On success this method returns true. Returns false on failure and the errstr() error handler is set with the error message.</p> </dd> 
<dt>uidcopy</dt> 
<dd> <pre>  print &quot;copied&quot; if $imap-&gt;uidcopy( $message_uid, $mailbox );
    </pre> <p>This method is identical to copy() above, except that it uses UID numbers instead of sequence numbers.</p> </dd> 
<dt>noop</dt> 
<dd> <pre>  $imap-&gt;noop;
    </pre> <p>Performs a null operation. This may be needed to get updates on a mailbox, or ensure that the server does not close the connection as idle. RFC 3501 states that servers' idle timeouts must not be less than 30 minutes.</p> </dd> 
<dt>errstr</dt> 
<dd> <pre> print &quot;Login ERROR: &quot; . $imap-&gt;errstr . &quot;\n&quot; if !$imap-&gt;login($user, $pass);
    </pre> <p>Return the last error string captured for the last operation which failed.</p> </dd> 
<dt>waserr</dt> 
<dd> <pre> my @flags = $imap-&gt;msg_flags(14);
 die $imap-&gt;errstr if $imap-&gt;waserr;
    </pre> <p>Because msg_flags() can optionally return a list, it's not really possible to detect failure in list context. Therefore, you must call waserr() if you wish to detect errors.</p> <p>Few of the Net::IMAP::Simple methods use waserr(). The ones that do will mention it.</p> </dd> 
<dt>list2range</dt> 
<dd>Sometimes you have a long list of sequence numbers which are consecutive and really want to be an IMAP-style range.  <pre>    my @list  = (5..9, 13..38, 55,56,57);
    my $short = $imap-&gt;list2range(@list);
    # $short how says: 5:9,13:38,55:57
    </pre> </dd> 
<dt>range2list</dt> 
<dd>Pretty much the opposite of &quot;list2range&quot;.  <pre>    my @list = $imap-&gt;range2list(&quot;1,3,5:9&quot;);
    # @list is (1,3,5,6,7,8,9);
    </pre> </dd>
</dl> <h2>SEARCHING</h2>
<dl> 
<dt>search</dt> 
<dd>This function returns an array of message numbers (in list context) or the number of matched messages (in scalar context). It takes a single argument: the search. <p>IMAP searching can be a little confusing and this function makes no attempt to parse your searches. If you wish to do searches by hand, please see RFC 3501.</p> <p>IMAP sorting (see RFC 5256) is supported via an optional second argument. The RFC requires the charset be specified, which can be provided via the optional third argument (defaults to UTF-8).</p> <p>Here are a few examples:</p>  <pre>    my @ids = $imap-&gt;search(&quot;UNSEEN&quot;);
    my @ids = $imap-&gt;search('SUBJECT &quot;blarg is \&quot;blarg\&quot;&quot;');
    my @ids = $imap-&gt;search('FROM &quot;joe@aol.com&quot;');
    my @ids = $imap-&gt;search(&quot;DELETED&quot;);
    # example from RFC 3501, search terms are ANDed together
    my @ids = $imap-&gt;search('FLAGGED SINCE 1-Feb-1994 NOT FROM &quot;Smith&quot;');
    # example from RFC 3501, search terms are ORed together
    my @ids = $imap-&gt;search('OR BODY &quot;blard&quot; SUBJECT &quot;blarg&quot;');
    # flagged and ( since x or !from y ):
    my @ids = $imap-&gt;search('FLAGGED OR SINCE x NOT FROM &quot;y&quot;');
      # no typo above, see the RFC
    # example from RFC 5256, sorted by subject and reverse date
    my @ids = $imap-&gt;search('BODY &quot;zaphod&quot;', 'SUBJECT REVERSE DATE');
    </pre> <p>Since this module is meant to be simple, Net::IMAP::Simple has a few search helpers. If you need fancy booleans and things, you'll have to learn search. If you need a quick search for unseen messages, see below.</p> <p>These all return an array of messages or count of messages exactly as the search function does. Some of them take arguments, some do not. They do try to grok your arguments slightly, the mechanics of this (if any) will be mentioned below.</p> </dd>
</dl> <dl> 
<dt>search_seen</dt> 
<dd>Returns numbers of messages that have the \Seen flag.</dd> 
<dt>search_recent</dt> 
<dd>Returns numbers of messages that have the \Recent flag.</dd> 
<dt>search_answered</dt> 
<dd>Returns numbers of messages that have the \Answered flag.</dd> 
<dt>search_deleted</dt> 
<dd>Returns numbers of messages that have the \Deleted flag.</dd> 
<dt>search_flagged</dt> 
<dd>Returns numbers of messages that have the \Flagged flag.</dd> 
<dt>search_draft</dt> 
<dd>Returns numbers of messages that have the \Draft flag.</dd> 
<dt>search_unseen</dt> 
<dd>Returns numbers of messages that do not have the \Seen flag.</dd> 
<dt>search_old</dt> 
<dd>Returns numbers of messages that do not have the \Recent flag.</dd> 
<dt>search_unanswered</dt> 
<dd>Returns numbers of messages that do not have the \Answered flag.</dd> 
<dt>search_undeleted</dt> 
<dd>Returns numbers of messages that do not have the \Deleted flag.</dd> 
<dt>search_unflagged</dt> 
<dd>Returns numbers of messages that do not have the \Flagged flag.</dd> 
<dt>search_smaller</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that are smaller than &quot;&lt;x&gt;&quot; octets. This function will try to force your argument to be a number before passing it to the IMAP server.</dd> 
<dt>search_larger</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that are larger than &quot;&lt;x&gt;&quot; octets. This function will try to force your argument to be a number before passing it to the IMAP server.</dd> 
<dt>search_from</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that have &quot;&lt;x&gt;&quot; in the from header. This function will attempt to force your string into the RFC3501 quoted-string format.</dd> 
<dt>search_to</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that have &quot;&lt;x&gt;&quot; in the to header. This function will attempt to force your string into the RFC3501 quoted-string format.</dd> 
<dt>search_cc</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that have &quot;&lt;x&gt;&quot; in the cc header. This function will attempt to force your string into the RFC3501 quoted-string format.</dd> 
<dt>search_bcc</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that have &quot;&lt;x&gt;&quot; in the bcc header. This function will attempt to force your string into the RFC3501 quoted-string format.</dd> 
<dt>search_subject</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that have &quot;&lt;x&gt;&quot; in the subject header. This function will attempt to force your string into the RFC3501 quoted-string format.</dd> 
<dt>search_body</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that have &quot;&lt;x&gt;&quot; in the message body. This function will attempt to force your string into the RFC3501 quoted-string format.</dd> 
<dt>search_before</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that were received before &quot;&lt;x&gt;&quot;. If you have Date::Manip installed (optional), this function will attempt to force the date into the format &quot;%d-%b-%Y&quot; (date-monthName-year) as RFC3501 requires. If you do not have that module, no attempt will be made to coerce your date into the correct format.</dd> 
<dt>search_since</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that were received after &quot;&lt;x&gt;&quot;. If you have Date::Manip installed (optional), this function will attempt to force the date into the format &quot;%d-%m-%Y&quot; (date-month-year) as RFC3501 requires. If you do not have that module, no attempt will be made to coerce your date into the correct format.</dd> 
<dt>search_sent_before</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that have a header date before &quot;&lt;x&gt;&quot;. If you have Date::Manip installed (optional), this function will attempt to force the date into the format &quot;%d-%m-%Y&quot; (date-month-year) as RFC3501 requires. If you do not have that module, no attempt will be made to coerce your date into the correct format.</dd> 
<dt>search_sent_since</dt> 
<dd>This function takes a single argument we'll call &quot;&lt;x&gt;&quot; and returns numbers of messages that have a header date after &quot;&lt;x&gt;&quot;. If you have Date::Manip installed (optional), this function will attempt to force the date into the format &quot;%d-%m-%Y&quot; (date-month-year) as RFC3501 requires. If you do not have that module, no attempt will be made to coerce your date into the correct format.</dd>
</dl> 
<dl> 
<dt>uidsearch</dt> 
<dd>This function works exactly like search() but it returns UIDs instead of sequence numbers. The convenient shortcuts above are not provided for it.</dd>
</dl> <h2>OTHER NOTES</h2>
<dl> 
<dt>sequence set</dt> 
<dd>Message numbers are never checked before being passed to the IMAP server (this is a &quot;simple&quot; module after all), so in most places where a message number is required, you can instead use so-called <i>sequence sets</i>. Examples:  <pre>    $imap-&gt;copy(   &quot;3,4,9:22&quot;, &quot;ANOTHERBOX&quot; ) or die $imap-&gt;errstr;
    $imap-&gt;delete( &quot;3,4,9:22&quot; ) or die $imap-&gt;errstr;
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>Creator</dt> 
<dd>Joao Fonseca &quot;&lt;joao_g_fonseca@yahoo.com&gt;&quot;</dd> 
<dt>Maintainer 2004</dt> 
<dd>Casey West &quot;&lt;casey@geeknst.com&gt;&quot;</dd> 
<dt>Maintainer 2005</dt> 
<dd>Colin Faber &quot;&lt;cfaber@fpsn.net&gt;&quot;</dd> 
<dt>Maintainer 2009</dt> 
<dd>Paul Miller &quot;&lt;jettero@cpan.org&gt;&quot;</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2010 Paul Miller Copyright (c) 2005 Colin Faber Copyright (c) 2004 Casey West Copyright (c) 1999 Joao Fonseca</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>LICENSE</h2>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
<p>[This software may have had previous licenses, of which the current maintainer is completely unaware. If this is so, it is possible the above license is incorrect or invalid.]</p> <h2>BUGS</h2>
<p>There are probably bugs. But don't worry, the current maintainer takes them very seriously and will usually triage (at least) within a single day.</p>
<p>&lt;https://rt.cpan.org/Dist/Display.html?Queue=Net-IMAP-Simple&gt;</p> <h2>SEE ALSO</h2>
<p>perl, Net::IMAP::Server, IO::Socket::SSL, IO::Socket::INET6</p>
