---
title: "Mail::Message::Head::Complete(3)"
name: "mail-message-head-complete"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head-complete/"
description: "Mail::Message::Head::Complete – the header of one message"
---

<p>Mail::Message::Head::Complete – the header of one message</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head::Complete
   is a Mail::Message::Head
   is a Mail::Reporter
 Mail::Message::Head::Complete is extended by
   Mail::Message::Head::Partial
   Mail::Message::Replace::MailHeader
 Mail::Message::Head::Complete is realized by
   Mail::Message::Head::Delayed
   Mail::Message::Head::Subset
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $head = Mail::Message::Head::Complete-&gt;new;
  See Mail::Message::Head</code></pre><h2>DESCRIPTION</h2>
<p>Message headers can be in various states: unread, partially read, and fully read. This class represents a header of which all fields are known for sure: the complete set.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Head.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Message::Head.</p>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringifaction</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Head</dd> 
<dt>overload: <b>bool</b> true/false</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Head</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Head.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$class-&gt;<b>build</b>( [PAIR|$field], ... )</dt> 
<dd>Undefined values are interpreted as empty field values, and therefore skipped. Improves base, see &quot;Constructors&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>clone</b>( [@names|ARRAY|Regexps] )</dt> 
<dd>Make a copy of the header, optionally limited only to the header lines specified by @names. See <b>grepNames()</b> on the way these fields can be used. <p>» example:</p>  <pre>  my $newhead = $head-&gt;clone('Subject', 'Received');
    </pre> </dd> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Head.</p> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>isDelayed</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>isEmpty</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>isModified</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>knownNames</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>message</b>( [$message] )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>modified</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Return the number of lines needed to display this header (including the trailing newline)</dd> 
<dt>$obj-&gt;<b>orderedFields</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Return the number of bytes needed to display this header (including the trailing newline). On systems which use CRLF as line separator, the number of lines in the header (see <b>nrLines()</b>) must be added to find the actual size in the file.</dd> 
<dt>$obj-&gt;<b>wrap</b>($integer)</dt> 
<dd>Re-fold all fields from the header to contain at most $integer number of characters per line. <p>» example: re-folding a header</p>  <pre>  $msg-&gt;head-&gt;wrap(78);
    </pre> </dd>
</dl> <h3>Access to the header</h3>
<p>Extends &quot;Access to the header&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>( $field | $line | &lt;$name, $body, [$attrs]&gt; )</dt> 
<dd>Add a field to the header. If a field is added more than once, all values are stored in the header, in the order they are added. <p>When a $field object is specified (some Mail::Message::Field instance), that will be added. Another possibility is to specify a raw header $line, or a header line nicely split-up in $name and $body, in which case the field constructor is called for you.</p> <p>$line or $body specifications which are terminated by a new-line are considered to be correctly folded. Lines which are not terminated by a new-line will be folded when needed: new-lines will be added where required. It is strongly advised to let MailBox do the folding for you.</p> <p>The return value of this method is the Mail::Message::Field object which is created (or was specified).</p> <p>» example:</p>  <pre>  my $head  = Mail::Message::Head-&gt;new;
  $head-&gt;add('Subject: hi!');
  $head-&gt;add(From =&gt; 'me@home');
  my $field = Mail::Message::Field-&gt;new('To: you@there');
  $head-&gt;add($field);
  my Mail::Message::Field $s = $head-&gt;add(Sender =&gt; 'I');
    </pre> </dd> 
<dt>$obj-&gt;<b>addListGroup</b>($object)</dt> 
<dd>A <i>list group</i> is a set of header fields which contain data about a mailing list which was used to transmit the message. See Mail::Message::Head::ListGroup for details about the implementation of the $object. <p>When you have a list group prepared, you can add it later using this method. You will get your private copy of the list group data in return, because the same group can be used for multiple messages.</p> <p>» example: of adding a list group to a header</p>  <pre>  my $lg = Mail::Message::Head::ListGroup-&gt;new(...);
  my $own_lg = $msg-&gt;head-&gt;addListGroup($lg);
    </pre> </dd> 
<dt>$obj-&gt;<b>addResentGroup</b>($resent_group|$data)</dt> 
<dd>Add a $resent_group (a Mail::Message::Head::ResentGroup object) to the header. If you specify $data, that is used to create such group first. If no &quot;Received&quot; line is specified, it will be created for you. <p>These header lines have nothing to do with the user's sense of &quot;reply&quot; or &quot;forward&quot; actions: these lines trace the e-mail transport mechanism.</p> <p>» example:</p>  <pre>  my $rg = Mail::Message::Head::ResentGroup-&gt;new(head =&gt; $head, ...);
  $head-&gt;addResentGroup($rg);
  my $rg = $head-&gt;addResentGroup(From =&gt; 'me');
    </pre> </dd> 
<dt>$obj-&gt;<b>addSpamGroup</b>($object)</dt> 
<dd>A <i>spam fighting group</i> is a set of header fields which contains data which is used to fight spam. See Mail::Message::Head::SpamGroup for details about the implementation of the $object. <p>When you have a spam group prepared, you can add it later using this method. You will get your private copy of the spam group data in return, because the same group can be used for multiple messages.</p> <p>» example: of adding a spam group to a header</p>  <pre>  my $sg = Mail::Message::Head::SpamGroup-&gt;new(...);
  my $own_sg = $msg-&gt;head-&gt;addSpamGroup($sg);
    </pre> </dd> 
<dt>$obj-&gt;<b>count</b>($name)</dt> 
<dd>Count the number of fields with this $name. Most fields will return 1: only one occurrence in the header. As example, the &quot;Received&quot; fields are usually present more than once.</dd> 
<dt>$obj-&gt;<b>delete</b>($name)</dt> 
<dd>Remove the field with the specified name. If the header contained multiple lines with the same name, they will be replaced all together. This method simply calls <b>reset()</b> without replacement fields. READ THE IMPORTANT WARNING IN <b>removeField()</b></dd> 
<dt>$obj-&gt;<b>get</b>( $name, [$index] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>grepNames</b>( [@names|ARRAY|Regexps] )</dt> 
<dd>Filter from all header fields those with names which start will any of the specified list. When no names are specified, all fields will be returned. The list is ordered as they where read from file, or added later. <p>The @names are considered regular expressions, and will all be matched case insensitive and attached to the front of the string only. You may also specify one or more prepared regexes.</p> <p>» example:</p>  <pre>  my @f  = $head-&gt;grepNames();       # same as $head-&gt;orderedFields
  my @f  = $head-&gt;grepNames('X-', 'Subject', ');
  my @to = $head-&gt;grepNames('To\b'); # will only select To
    </pre> </dd> 
<dt>$obj-&gt;<b>listGroup</b>()</dt> 
<dd>Returns a <i>list group</i> description: the set of headers which form the information about mailing list software used to transport the message. See also <b>addListGroup()</b> and <b>removeListGroup()</b>. <p>» example: use of <b>listGroup()</b></p>  <pre>  if(my $lg = $msg-&gt;head-&gt;listGroup)
  {  $lg-&gt;print(\*STDERR);
     $lg-&gt;delete;
  }
  $msg-&gt;head-&gt;removeListGroup;
    </pre> </dd> 
<dt>$obj-&gt;<b>names</b>()</dt> 
<dd>Returns a full ordered list of known field names, as defined in the header. Fields which were <b>reset()</b> to be empty will still be listed here.</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Print all headers to the specified $fh, by default the selected filehandle. See <b>printUndisclosed()</b> to limit the headers to include only the public headers. <p>» example:</p>  <pre>  $head-&gt;print(\*OUT);
  $head-&gt;print;         # to selected file
  open my ($fh), '&gt;:raw', $filename;
  $head-&gt;print($fh);
    </pre> </dd> 
<dt>$obj-&gt;<b>printSelected</b>($fh, &lt;STRING|Regexp&gt;, ...)</dt> 
<dd>Like the usual <b>print()</b>, the header lines are printed to the specified $fh. In this case, however, only the fields with names as specified by &quot;STRING&quot; (case insensative) or Regexp are printed. They will stay the in-order of the source header. <p>» example: printing only a subset of the fields</p>  <pre>  $head-&gt;printSelected(STDOUT, qw/Subject From To/, qr/^x\-(spam|xyz)\-/i)
    </pre> </dd> 
<dt>$obj-&gt;<b>printUndisclosed</b>( [$fh] )</dt> 
<dd>Like the usual <b>print()</b>, the header lines are printed to the specified $fh, by default the selected filehandle. In this case, however, &quot;Bcc&quot; and &quot;Resent-Bcc&quot; lines are included.</dd> 
<dt>$obj-&gt;<b>removeContentInfo</b>()</dt> 
<dd>Remove all body related fields from the header. The header will become partial.</dd> 
<dt>$obj-&gt;<b>removeField</b>($field)</dt> 
<dd>Remove the specified $field object from the header. This is useful when there are possible more than one fields with the same name, and you need to remove exactly one of them. Also have a look at <b>delete()</b>, <b>reset()</b>, and <b>set()</b>. <p>See also <b>Mail::Message::Head::Partial::removeFields()</b> (mind the 's' at the end of the name), which accepts a string or regular expression as argument to select the fields to be removed.</p> <p><b>Warning</b>: for performance reasons, the header administration uses weak references (see Scalar::Util method <b>weaken()</b>&gt; to figure-out which fields have been removed. A header is a HASH of fields for fast search plus an ARRAY of weak references to remember the order of the fields, required for printing. If the field is removed from the HASH, the weak-ref is set to &quot;undef&quot; and the field not printed.</p> <p>However... it is easy to disturb this process. Example: <br/> my $msg = ....; # subject ref-count = 1 + 0 = 1 <br/> $msg-&gt;head-&gt;delete('Subject'); # subject ref-count = 0 = 0: clean-up <br/> $msg-&gt;print; # subject doesn't show: ok</p> <p>But <br/> my $msg = ....; # subject ref-count = 1 + 0 = 1 <br/> my $s = $msg-&gt;head-&gt;get('subject'); # ref-count = 1 + 1 + 0 = 2 <br/> $msg-&gt;head-&gt;delete('Subject'); # subject ref-count = 1 + 0 = 1: no clean-up <br/> $msg-&gt;print; # subject DOES show: not ok <br/> undef $s; # ref-count becomes 0: clean-up <br/> $msg-&gt;print; # subject doesn't show: ok</p> <p>To avoid the latter situation, do not catch the field object, but only the field content. SAVE are all methods which return the text: <br/> my $s = $msg-&gt;head-&gt;get('subject')-&gt;body; <br/> my $s = $msg-&gt;head-&gt;get('subject')-&gt;unfoldedBody; <br/> my $s = $msg-&gt;head-&gt;get('subject')-&gt;foldedBody; <br/> my $s = $msg-&gt;head-&gt;get('subject')-&gt;foldedBody; <br/> my $s = $msg-&gt;get('subject'); <br/> my $s = $msg-&gt;subject; <br/> my $s = $msg-&gt;string;</p> </dd> 
<dt>$obj-&gt;<b>removeFields</b>( &lt;STRING|Regexp&gt;, ... )</dt> 
<dd>The header object is turned into a Mail::Message::Head::Partial object which has a set of fields removed. Read about the implications and the possibilities in <b>Mail::Message::Head::Partial::removeFields()</b>.</dd> 
<dt>$obj-&gt;<b>removeFieldsExcept</b>( &lt;STRING|Regexp&gt;, ... )</dt> 
<dd>The header object is turned into a Mail::Message::Head::Partial object which has a set of fields removed. Read about the implications and the possibilities in <b>Mail::Message::Head::Partial::removeFieldsExcept()</b>.</dd> 
<dt>$obj-&gt;<b>removeListGroup</b>()</dt> 
<dd>Removes all fields related to mailing list administration at once. The header object is turned into a Mail::Message::Head::Partial object. Read about the implications and the possibilities in <b>Mail::Message::Head::Partial::removeListGroup()</b>.</dd> 
<dt>$obj-&gt;<b>removeResentGroups</b>()</dt> 
<dd>Removes all resent groups at once. The header object is turned into a Mail::Message::Head::Partial object. Read about the implications and the possibilities in <b>Mail::Message::Head::Partial::removeResentGroups()</b>.</dd> 
<dt>$obj-&gt;<b>removeSpamGroups</b>()</dt> 
<dd>Removes all fields which were added by various spam detection software at once. The header object is turned into a Mail::Message::Head::Partial object. Read about the implications and the possibilities in <b>Mail::Message::Head::Partial::removeSpamGroups()</b>.</dd> 
<dt>$obj-&gt;<b>resentGroups</b>()</dt> 
<dd>Returns a list of Mail::Message::Head::ResentGroup objects which each represent one intermediate point in the message's transmission in the order as they appear in the header: the most recent one first. See also <b>addResentGroup()</b> and <b>removeResentGroups()</b>. <p>A resent group contains a set of header fields whose names start with &quot;Resent-*&quot;. Before the first &quot;Resent&quot; line is <i>trace</i> information, which is composed of an optional &quot;Return-Path&quot; field and an required &quot;Received&quot; field.</p> </dd> 
<dt>$obj-&gt;<b>reset</b>($name, @fields)</dt> 
<dd>Replace the values in the header fields named by $name with the values specified in the list of @fields. A single name can correspond to multiple repeated fields. READ THE IMPORTANT WARNING IN <b>removeField()</b> <p>Removing fields which are part of one of the predefined field groups is not a smart idea. You can better remove these fields as group, all together. For instance, the 'Received' lines are part of resent groups, 'X-Spam' is past of a spam group, and &quot;List-Post&quot; belongs to a list group. You can delete a whole group with <b>Mail::Message::Head::FieldGroup::delete()</b>, or with methods which are provided by Mail::Message::Head::Partial.</p> <p>If FIELDS is empty, the corresponding $name fields will be removed. The location of removed fields in the header order will be remembered. Fields with the same name which are added later will appear at the remembered position. This is equivalent to the <b>delete()</b> method.</p> <p>» example:</p>  <pre>  # reduce number of 'Keywords' lines to last 5)
  my @keywords = $head-&gt;get('Keywords');
  $head-&gt;reset('Keywords', @keywords[-5..-1]) if @keywords &gt; 5;
  # Reduce the number of Received lines to only the last added one.
  my @rgs = $head-&gt;resentGroups;
  shift @rgs;     # keep this one (later is added in front)
  $_-&gt;delete foreach @rgs;
    </pre> </dd> 
<dt>$obj-&gt;<b>set</b>( $field | $line | &lt;$name, $body, [$attrs]&gt; )</dt> 
<dd>The &quot;set&quot; method is similar to the <b>add()</b> method, and takes the same options. However, existing values for fields will be removed before a new value is added. READ THE IMPORTANT WARNING IN <b>removeField()</b></dd> 
<dt>$obj-&gt;<b>spamDetected</b>()</dt> 
<dd>Returns whether one of the spam groups defines a report about spam. If there are not header fields in the message which relate to spam-detection software, &quot;undef&quot; is returned. The spamgroups which report spam are returned. <p>» example:</p>  <pre>  $message-&gt;delete if $message-&gt;spamDetected;
  defined $message-&gt;spamDetected
     or call_spamassassin($message);
    </pre> </dd> 
<dt>$obj-&gt;<b>spamGroups</b>( [$names] )</dt> 
<dd>Returns a list of Mail::Message::Head::SpamGroup objects, each collecting some lines which contain spam fighting information. When any $names are given, then only these groups are returned. See also <b>addSpamGroup()</b> and <b>removeSpamGroups()</b>. <p>In scalar context, with exactly one NAME specified, that group will be returned. With more $names or without $names, a list will be returned (which defaults to the length of the list in scalar context).</p> <p>» example: use of <b>listGroup()</b></p>  <pre>  my @sg = $msg-&gt;head-&gt;spamGroups;
  $sg[0]-&gt;print(\*STDERR);
  $sg[-1]-&gt;delete;
  my $sg = $msg-&gt;head-&gt;spamGroups('SpamAssassin');
    </pre> </dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>Returns the whole header as one scalar (in scalar context) or list of lines (list context). Triggers completion.</dd> 
<dt>$obj-&gt;<b>study</b>( $name, [$index] )</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head</dd>
</dl> <h3>About the body</h3>
<p>Extends &quot;About the body&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>guessBodySize</b>()</dt> 
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>guessTimeStamp</b>()</dt> 
<dd>Make a guess about when the message was origanally posted, based on the information found in the header's &quot;Date&quot; field. <p>For some kinds of folders, <b>Mail::Message::guessTimestamp()</b> may produce a better result, for instance by looking at the modification time of the file in which the message is stored. Also some protocols, like POP can supply that information.</p> </dd> 
<dt>$obj-&gt;<b>isMultipart</b>()</dt> 
<dd>Inherited, see &quot;About the body&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>recvstamp</b>()</dt> 
<dd>Returns an indication about when the message was sent, but only using the &quot;Date&quot; field in the header as last resort: we do not trust the sender of the message to specify the correct date. See <b>timestamp()</b> when you do trust the sender. <p>Many spam producers fake a date, which mess up the order of receiving things. The timestamp which is produced is derived from the Received headers, if they are present, and &quot;undef&quot; otherwise.</p> <p>The timestamp is encoded as &quot;time&quot; is on your system (see perldoc -f time), and as such usable for the &quot;gmtime&quot; and &quot;localtime&quot; methods.</p> <p>» example: of time-sorting folders with received messages</p>  <pre>  my $folder = $mgr-&gt;open('InBox');
  my @messages = sort {$a-&gt;recvstamp &lt;=&gt; $b-&gt;recvstamp}
                    $folder-&gt;messages;
    </pre> <p>» example: of time-sorting messages of mixed origin</p>  <pre>  my $folder = $mgr-&gt;open('MyFolder');
  # Pre-calculate timestamps to be sorted (for speed)
  my @stamps = map +[ ($_-&gt;timestamp || 0), $_ ],
    $folder-&gt;messages;
  my @sorted =
    map { $_-&gt;[1] }      # get the message for the stamp
      sort {$a-&gt;[0] &lt;=&gt; $b-&gt;[0]}   # stamps are numerics
         @stamps;
    </pre> </dd> 
<dt>$obj-&gt;<b>timestamp</b>()</dt> 
<dd>Returns an indication about when the message was sent, with as little guessing as possible. In this case, the date as specified by the sender is trusted. See <b>recvstamp()</b> when you do not want to trust the sender. <p>The timestamp is encoded as &quot;time&quot; is on your system (see perldoc -f time), and as such usable for the &quot;gmtime&quot; and &quot;localtime&quot; methods.</p> </dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>addNoRealize</b>($field)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>addOrderedFields</b>($fields)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>createFromLine</b>()</dt> 
<dd>For some mail-folder types separate messages by a line starting with '&quot;From &quot;'. If a message is moved to such folder from a folder-type which does not support these separators, this method is called to produce one.</dd> 
<dt>$obj-&gt;<b>createMessageId</b>()</dt> 
<dd>Creates a message-id for this message. This method will be run when a new message is created, or a message is discovered without the message-id header field. Message-ids are required for detection of message-threads. See <b>messageIdPrefix()</b>.</dd> 
<dt>$obj-&gt;<b>fileLocation</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>load</b>()</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$any-&gt;<b>messageIdPrefix</b>( [$prefix, [$hostname]|CODE] )</dt> 
<dd>When options are provided, it sets a new way to create message-ids, as used by <b>createMessageId()</b>. You have two choices: either by providing a $prefix and optionally a $hostname, or a &quot;CODE&quot; reference. <p>The &quot;CODE&quot; reference will be called with the header as first argument. You must ensure yourself that the returned value is RFC compliant.</p> <p>The $prefix defaults to &quot;mailbox-$$&quot;, the $hostname defaults to the return of Net::Domains's function hostfqdn(), or when not installed, the Sys::Hostname's function hostname(). Inbetween the two, a nano-second time provided by Time::HiRes is used. If that module is not available, &quot;time&quot; is called at the start of the program, and incremented for each newly created id.</p> <p>In any case, a subroutine will be created to be used. A reference to that will be returned. When the method is called without arguments, but no subroutine is defined yet, one will be created.</p> <p>» example: setting a message prefix</p>  <pre>  $head-&gt;messageIdPrefix('prefix');
  Mail::Message::Head::Complete-&gt;messageIdPrefix('prefix');
  my $code = $head-&gt;messageIdPrefix('mailbox', 'nohost');
  sub new_msgid()
  {   my $head = shift;
      &quot;myid-$$-${(rand 10000)}@example.com&quot;;
  }
  $many_msg-&gt;messageIdPrefix(\&amp;new_msgid);
  Mail::Message::Head::Complete-&gt;messageIdPrefix(&amp;new_msgid);
    </pre> </dd> 
<dt>$obj-&gt;<b>moveLocation</b>($distance)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>read</b>($parser)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd> 
<dt>$obj-&gt;<b>setNoRealize</b>($field)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Head.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message::Head.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: cannot remove field $name from header: not found.</dt> 
<dd>You ask to remove a field which is not known in the header. Using <b>delete()</b>, <b>reset()</b>, or <b>set()</b> to do the job will not result in warnings: those methods check the existence of the field first. Cast by removeField()</dd> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: field objects have an implied name ($name)</dt> 
<dd>Cast by build()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
