---
title: "Mail::Message::Field(3)"
name: "mail-message-field"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field/"
description: "Mail::Message::Field – one line of a message header"
---

<p>Mail::Message::Field – one line of a message header</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field
   is a Mail::Reporter
 Mail::Message::Field is extended by
   Mail::Message::Field::Fast
   Mail::Message::Field::Flex
   Mail::Message::Field::Full
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $field = Mail::Message::Field-&gt;new(From =&gt; 'fish@tux.aq');
  print $field-&gt;name;
  print $field-&gt;body;
  print $field-&gt;comment;
  print $field-&gt;content;  # body &amp; comment
  $field-&gt;print(\*OUT);
  print $field-&gt;string;
  print "$field\n";
  print $field-&gt;attribute('charset') || 'us-ascii';</code></pre><h2>DESCRIPTION</h2>
<p>This implementation follows the guidelines of rfc2822 as close as possible, and may there produce a different output than implementations based on the obsolete rfc822. However, the old output will still be accepted.</p>
<p>These objects each store one header line, and facilitates access routines to the information hidden in it. Also, you may want to have a look at the added methods of a message:</p>

<pre>  my @from    = $message-&gt;from;
  my $sender  = $message-&gt;sender;
  my $subject = $message-&gt;subject;
  my $msgid   = $message-&gt;messageId;
  my @to      = $message-&gt;to;
  my @cc      = $message-&gt;cc;
  my @bcc     = $message-&gt;bcc;
  my @dest    = $message-&gt;destinations;
  my $other   = $message-&gt;get('Reply-To');
</pre>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Produces the unfolded body of the field, which may be what you expect. This is what makes what the field object seems to be a simple string. The string is produced by <b>unfoldedBody()</b>. <p>» example:</p>  <pre>  print $msg-&gt;get('subject');  # via overloading
  print $msg-&gt;get('subject')-&gt;unfoldedBody; # same
  my $subject = $msg-&gt;get('subject') || 'your mail';
  print &quot;Re: $subject\n&quot;;
    </pre> </dd> 
<dt>overload: <b>'0+'</b> numification</dt> 
<dd>When the field is numeric, the value will be returned. The result is produced by <b>toInt()</b>. If the value is not correct, a 0 is produced, to simplify calculations.</dd> 
<dt>overload: <b>'&lt;=</b>'&gt; numeric comparison</dt> 
<dd>Compare the integer field contents with something else. <p>» example:</p>  <pre>  if($msg-&gt;get('Content-Length') &gt; 10000) ...
  if($msg-&gt;size &gt; 10000) ... ; # same, but better
    </pre> </dd> 
<dt>overload: <b>bool</b> boolean</dt> 
<dd>Always &quot;true&quot;, to make it possible to say if($field).</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>Compare the unfolded body of a field with another field or a string, using the buildin &quot;cmp&quot;.</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Create a copy of this field object.</dd> 
<dt>$class-&gt;<b>new</b>($data)</dt> 
<dd>See <b>Mail::Message::Field::Fast::new()</b>, <b>Mail::Message::Field::Flex::new()</b>, and <b>Mail::Message::Field::Full::new()</b>. By default, a &quot;Fast&quot; field is produced. Improves base, see &quot;Constructors&quot; in Mail::Reporter</dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p>
<dl> 
<dt>$obj-&gt;<b>Name</b>()</dt> 
<dd>Returns the name of this field in original casing. See <b>name()</b> as well.</dd> 
<dt>$obj-&gt;<b>body</b>()</dt> 
<dd>This method may not be what you want: the <b>foldedBody()</b> and <b>unfoldedBody()</b> are probably where you are looking for. Those will return the full content of a field, even when it is structured. <p>Returns the body of the field. When this field is structured, it will be <b>stripped</b> from everything what is behind the first semi-color (&quot;;&quot;). In any case, the string is unfolded. Whether the field is structured is defined by <b>isStructured()</b>.</p> </dd> 
<dt>$obj-&gt;<b>folded</b>()</dt> 
<dd>Returns the folded version of the whole header. When the header is shorter than the wrap length, a list of one line is returned. Otherwise more lines will be returned, all but the first starting with at least one blank. See also <b>foldedBody()</b> to get the same information without the field's name. <p>In scalar context, the lines are delived into one string, which is a little faster because that's the way they are stored internally...</p> <p>» example:</p>  <pre>  my @lines = $field-&gt;folded;
  print $field-&gt;folded;
  print scalar $field-&gt;folded; # faster
    </pre> </dd> 
<dt>$obj-&gt;<b>foldedBody</b>( [$body] )</dt> 
<dd>Returns the body as a set of lines. In scalar context, this will be one line containing newlines. Be warned about the newlines when you do pattern matching on the result of this method. <p>The optional $body argument changes the field's body. The folding of the argument must be correct.</p> </dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Returns the name of this field, with all characters lower-cased for ease of comparison. See <b>Name()</b> as well.</dd> 
<dt>$obj-&gt;<b>unfoldedBody</b>( [$body, [$wrap]] )</dt> 
<dd>Returns the body as one single line, where all folding information (if available) is removed. This line will also NOT end on a new-line. <p>The optional $body argument changes the field's body. The right folding is performed before assignment. The $wrap may be specified to enforce a folding size.</p> <p>» example:</p>  <pre>  my $body = $field-&gt;unfoldedBody;
  print &quot;$field&quot;;   # via overloading
    </pre> </dd> 
<dt>$obj-&gt;<b>wellformedName</b>( [STRING] )</dt> 
<dd>(Instance method class method) As instance method, the current field's name is correctly formatted and returned. When a &quot;STRING&quot; is used, that one is formatted. <p>» example:</p>  <pre>  print Mail::Message::Field-&gt;Name('content-type')
    # --&gt;  Content-Type
  my $field = $head-&gt;get('date');
  print $field-&gt;Name;
    # --&gt;  Date
    </pre> </dd>
</dl> <h3>The field</h3>
<dl> 
<dt>$any-&gt;<b>isStructured</b>( [$name] )</dt> 
<dd>Some fields are described in the RFCs as being <i>structured</i>: having a well described syntax. These fields have common ideas about comments and the like, what they do not share with unstructured fields, like the &quot;Subject&quot; field. <p>» example:</p>  <pre>  my $field = Mail::Message::Field-&gt;new(From =&gt; 'me');
  if($field-&gt;isStructured)
  Mail::Message::Field-&gt;isStructured('From');
    </pre> </dd> 
<dt>$obj-&gt;<b>length</b>()</dt> 
<dd>Returns the total length of the field in characters, which includes the field's name, body and folding characters.</dd> 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Returns the number of lines needed to display this header-line.</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Print the whole header-line to the specified file-handle. One line may result in more than one printed line, because of the folding of long lines. The $fh defaults to the selected handle.</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Returns the number of bytes needed to display this header-line, Same as <b>length()</b>.</dd> 
<dt>$obj-&gt;<b>string</b>( [$wrap] )</dt> 
<dd>Returns the field as string. By default, this returns the same as <b>folded()</b>. However, the optional $wrap will cause to re-fold to take place (without changing the folding stored inside the field).</dd> 
<dt>$obj-&gt;<b>toDisclose</b>()</dt> 
<dd>Returns whether this field can be disclosed to other people, for instance when sending the message to another party. Returns a &quot;true&quot; or &quot;false&quot; condition. See also <b>Mail::Message::Head::Complete::printUndisclosed()</b>.</dd>
</dl> <h3>Access to the content</h3>
<dl> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Returns a list of Mail::Address objects, which represent the e-mail addresses found in this header line. Only applicable to fields which contain addresses. <p>» example:</p>  <pre>  my @addrs = $message-&gt;get('to')-&gt;addresses;
  my @addrs = $message-&gt;to;
  # Better, uses Mail::Message::Field::Addresses
  my @addrs = $message-&gt;study('to')-&gt;addresses;
    </pre> </dd> 
<dt>$obj-&gt;<b>attribute</b>( $name, [$value] )</dt> 
<dd>Get the value of an <b>body</b> attribute, optionally after setting it to a new value. Attributes are part of some header lines, and hide themselves in the comment field. If the attribute does not exist, then &quot;undef&quot; is returned. The attribute is still encoded. <p>» example:</p>  <pre>  my $field = Mail::Message::Field-&gt;new(
    'Content-Type: text/plain; charset=&quot;us-ascii&quot;');
  print $field-&gt;attribute('charset');   # --&gt; us-ascii
  print $field-&gt;attribute('bitmap') || 'no'; # --&gt; no
  $field-&gt;attribute(filename =&gt; '/tmp/xyz');
  $field-&gt;print;
    # --&gt; Content-Type: text/plain; charset=&quot;us-ascii&quot;;
    #       filename=&quot;/tmp/xyz&quot;
    # Automatically folded, and no doubles created.
    </pre> </dd> 
<dt>$obj-&gt;<b>attributes</b>()</dt> 
<dd>Returns a list of key-value pairs, where the values are not yet decoded. Keys may appear more than once and must be interpreted case insensitive (RFC2073 section 5.1) <p>» example:</p>  <pre>  my @pairs = $head-&gt;get('Content-Disposition')-&gt;attributes;
    </pre> </dd> 
<dt>$obj-&gt;<b>comment</b>( [STRING] )</dt> 
<dd>Returns the unfolded comment (part after a semi-colon) in a structured header-line. optionally after setting it to a new &quot;STRING&quot; first. When &quot;undef&quot; is specified as &quot;STRING&quot;, the comment is removed. Whether the field is structured is defined by <b>isStructured()</b>. <p>The <i>comment</i> part of a header field often contains &quot;attributes&quot;. Often it is preferred to use <b>attribute()</b> on them.</p> </dd> 
<dt>$any-&gt;<b>dateToTimestamp</b>(STRING)</dt> 
<dd>Convert a &quot;STRING&quot; which represents and RFC compliant time string into a timestamp like is produced by the local POSIX::time() function. Only applicable to fields which contain a date. <p>Better result:</p>  <pre>  my $df = $msg-&gt;study('Date') or return;
  $df-&gt;time;
    </pre> </dd> 
<dt>$any-&gt;<b>stripCFWS</b>( [STRING] )</dt> 
<dd>Remove the <i>comments</i> and <i>folding white spaces</i> from the &quot;STRING&quot;. Without string and only as instance method, the <b>unfoldedBody()</b> is being stripped and returned. <p>WARNING: This operation is only allowed for structured header fields (which are defined by the various RFCs as being so. You don't want parts within braces which are in the Subject header line to be removed, to give an example.</p> </dd> 
<dt>$obj-&gt;<b>study</b>()</dt> 
<dd>Study the header field in detail: turn on the full parsing and detailed understanding of the content of the fields. Mail::Message::Field::Fast and Mail::Message::Field::Fast objects will be transformed into any Mail::Message::Field::Full object. <p>» example:</p>  <pre>  my $subject = $msg-&gt;head-&gt;get('subject')-&gt;study;
  my $subject = $msg-&gt;get('subject')-&gt;study;   # same
  my $subject = $msg-&gt;head-&gt;study('subject');  # same
  my $subject = $msg-&gt;study('subject');        # same
    </pre> </dd> 
<dt>$any-&gt;<b>toDate</b>( [$time] )</dt> 
<dd>Convert a timestamp into an rfc2822 compliant date format. This differs from the default output of &quot;localtime&quot; in scalar context. Without argument, the &quot;localtime&quot; is used to get the current time. $time can be specified as one numeric (like the result of time()) and as list (like produced by c&lt;<b>localtime()</b>&gt; in list context). <p>Be sure to have your timezone set right, especially when this script runs automatically.</p> <p>» example:</p>  <pre>  my $now = time;
  Mail::Message::Field-&gt;toDate($now);
  Mail::Message::Field-&gt;toDate(time);
  Mail::Message::Field-&gt;toDate(localtime);
  Mail::Message::Field-&gt;toDate;      # same
  # returns something like:
  #     Wed, 28 Aug 2002 10:40:25 +0200
    </pre> </dd> 
<dt>$obj-&gt;<b>toInt</b>()</dt> 
<dd>Returns the value which is related to this field as integer. A check is performed whether this is right.</dd>
</dl> <h3>Parsing</h3>
<dl> 
<dt>$obj-&gt;<b>consume</b>( $line | &lt;$name,&lt;$body|$objects&gt;&gt; )</dt> 
<dd>Accepts a whole field $line, or a pair with the field's $name and $body. In the latter case, the $body data may be specified as array of $objects which are stringified. Returned is a nicely formatted pair of two strings: the field's name and a folded body. <p>This method is called by <b>new()</b>, and usually not by an application program. The details about converting the $objects to a field content are explained in &quot;Specifying field data&quot;.</p> </dd> 
<dt>$obj-&gt;<b>defaultWrapLength</b>( [$length] )</dt> 
<dd>Any field from any header for any message will have this default wrapping. This is maintained in one global variable. Without a specified $length, the current value is returned. The default is 78.</dd> 
<dt>$any-&gt;<b>fold</b>( $name, $body, [$maxchars] )</dt> 
<dd>Make the header field with $name fold into multiple lines. Wrapping is performed by inserting newlines before a blanks in the $body, such that no line exceeds the $maxchars and each line is as long as possible. <p>The RFC requests for folding on nice spots, but this request is mainly ignored because it would make folding too slow.</p> </dd> 
<dt>$obj-&gt;<b>setWrapLength</b>( [$length] )</dt> 
<dd>Force the wrapping of this field to the specified $length characters. The wrapping is performed with <b>fold()</b> and the results stored within the field object. <p>» example: refolding the field</p>  <pre>  $field-&gt;setWrapLength(99);
    </pre> </dd> 
<dt>$obj-&gt;<b>stringifyData</b>(STRING|ARRAY|$objects)</dt> 
<dd>This method implements the translation of user supplied objects into ascii fields. The process is explained in &quot;Specifying field data&quot;.</dd> 
<dt>$obj-&gt;<b>unfold</b>(STRING)</dt> 
<dd>The reverse action of <b>fold()</b>: all lines which form the body of a field are joined into one by removing all line terminators (even the last). Possible leading blanks on the first line are removed as well.</dd>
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
</dl> <h2>DETAILS</h2> <h3>Field syntax</h3>
<p>Fields are stored in the header of a message, which are represented by Mail::Message::Head objects. A field is a combination of a <i>name</i>, <i>body</i>, and <i>attributes</i>. Especially the term &quot;body&quot; is cause for confusion: sometimes the attributes are considered to be part of the body.</p>
<p>The name of the field is followed by a colon (&quot;&quot;:&quot;&quot;, not preceded by blanks, but followed by one blank). Each attribute is preceded by a separate semi-colon (&quot;&quot;;&quot;&quot;). Names of fields are case-insensitive and cannot contain blanks.</p>
<p>» Example: of fields</p>
<p>Correct fields:</p>

<pre>  Field: hi!
  Content-Type: text/html; charset=latin1
</pre>
<p>Incorrect fields, but accepted:</p>

<pre>  Field : wrong, blank before colon
  Field:                 # wrong, empty
  Field:not nice, blank preferred after colon
  One Two: wrong, blank in name
</pre>
<p><i>Folding fields</i></p>
<p>Fields which are long can be folded to span more than one line. The real limit for lines in messages is only at 998 characters, however such long lines are not easy to read without support of an application. Therefore rfc2822 (which defines the message syntax) specifies explicitly that field lines can be re-formatted into multiple sorter lines without change of meaning, by adding new-line characters to any field before any blank or tab.</p>
<p>Usually, the lines are reformatted to create lines which are 78 characters maximum. Some applications try harder to fold on nice spots, like before attributes. Especially the &quot;Received&quot; field is often manually folded into some nice layout. In most cases however, it is preferred to produce lines which are as long as possible but max 78.</p>
<p>BE WARNED that all fields can be subjected to folding, and that you usually want the unfolded value.</p>
<p>» Example: of field folding</p>

<pre>  Subject: this is a short line, and not folded
  Subject: this subject field is much longer, and therefore
   folded into multiple
   lines, although one more than needed.
</pre>
<p><i>Structured fields</i></p>
<p>The rfc2822 describes a large number of header fields explicitly. These fields have a defined meaning. For some of the fields, like the &quot;Subject&quot; field, the meaning is straight forward the contents itself. These fields are the <i>Unstructured Fields</i>.</p>
<p>Other fields have a well defined internal syntax because their content is needed by e-mail applications. For instance, the &quot;To&quot; field contains addresses which must be understood by all applications in the same way. These are the <i>Structured Fields</i>, see <b>isStructured()</b>.</p>
<p><i>Comments in fields</i></p>
<p>Stuctured fields can contain comments, which are pieces of text enclosed in parenthesis. These comments can be placed close to anywhere in the line and must be ignored be the application. Not all applications are capable of handling comments correctly in all circumstances.</p>
<p>» Example: of field comments</p>

<pre>  To: mailbox (Mail::Box mailinglist) &lt;mailbox@overmeer.net&gt;
  Date: Thu, 13 Sep 2001 09:40:48 +0200 (CEST)
  Subject: goodbye (was: hi!)
</pre>
<p>On the first line, the text &quot;Mail::Box mailinglist&quot; is used as comment. Be warned that rfc2822 explicitly states that comments in e-mail address specifications should not be considered to contain any usable information.</p>
<p>On the second line, the timezone is specified as comment. The &quot;Date&quot; field format has no way to indicate the timezone of the sender, but only contains the timezone difference to UTC, however one could decide to add this as comment. Application must ignore this data because the &quot;Date&quot; field is structured.</p>
<p>The last field is unstructured. The text between parentheses is an integral part of the subject line.</p> <h3>Getting a field</h3>
<p>As many programs as there are handling e-mail, as many variations on accessing the header information are requested. Be careful which way you access the data: read the variations described here and decide which solution suites your needs best.</p>
<p><i>Using </i><b><i>get()</i></b><i> field</i></p>
<p>The get() interface is copied from other Perl modules which can handle e-mail messages. Many applications which simply replace Mail::Internet objects by Mail::Message objects will work without modification.</p>
<p>There is more than one get method. The exact results depend on which get you use. When <b>Mail::Message::get()</b> is called, you will get the unfolded, stripped from comments, stripped from attributes contents of the field as <b>string</b>. Character-set encodings will still be in the string. If the same fieldname appears more than once in the header, only the last value is returned.</p>
<p>When <b>Mail::Message::Head::get()</b> is called in scalar context, the last field with the specified name is returned as field <b>object</b>. This object strinigfies into the unfolded contents of the field, including attributes and comments. In list context, all appearances of the field in the header are returned as objects.</p>
<p>BE WARNED that some lines seem unique, but are not according to the official rfc. For instance, &quot;To&quot; fields can appear more than once. If your program calls get('to') in scalar context, some information is lost.</p>
<p>» Example: of using <b>get()</b></p>

<pre>  print $msg-&gt;get('subject') || 'no subject';
  print $msg-&gt;head-&gt;get('subject') || 'no subject';
  my @to = $msg-&gt;head-&gt;get('to');
</pre>
<p><i>Using </i><b><i>study()</i></b><i> field</i></p>
<p>As the name &quot;study&quot; already implies, this way of accessing the fields is much more thorough but also slower. The &quot;study&quot; of a field is like a &quot;get&quot;, but provides easy access to the content of the field and handles character-set decoding correctly.</p>
<p>The <b>Mail::Message::study()</b> method will only return the last field with that name as object. <b>Mail::Message::Head::study()</b> and <b>Mail::Message::Field::study()</b> return all fields when used in list context.</p>
<p>» Example: of using <b>study()</b></p>

<pre>  print $msg-&gt;study('subject') || 'no subject';
  my @rec  = $msg-&gt;head-&gt;study('Received');
  my $from = $msg-&gt;head-&gt;get('From')-&gt;study;
  my $from = $msg-&gt;head-&gt;study('From');  # same
  my @addr = $from-&gt;addresses;
</pre>
<p><i>Using resent groups</i></p>
<p>Some fields belong together in a group of fields. For instance, a set of lines is used to define one step in the mail transport process. Each step adds a &quot;Received&quot; line, and optionally some &quot;Resent-*&quot; lines and &quot;Return-Path&quot;. These groups of lines shall stay together and in order when the message header is processed.</p>
<p>The &quot;Mail::Message::Head::ResentGroup&quot; object simplifies the access to these related fields. These resent groups can be deleted as a whole, or correctly constructed.</p>
<p>» Example: of using resent groups</p>

<pre>  my $rgs = $msg-&gt;head-&gt;resentGroups;
  $rgs[0]-&gt;delete if @rgs;
  $msg-&gt;head-&gt;removeResentGroups;
</pre> <h3>The field's data</h3>
<p>There are many ways to get the fields info as object, and there are also many ways to process this data within the field.</p>
<p><i>Access to the field</i></p>
<ul> <li><b>string()</b> <p>Returns the text of the body exactly as will be printed to file when <b>print()</b> is called, so name, main body, and attributes.</p> </li> <li><b>foldedBody()</b> <p>Returns the text of the body, like <b>string()</b>, but without the name of the field.</p> </li> <li><b>unfoldedBody()</b> <p>Returns the text of the body, like <b>foldedBody()</b>, but then with all new-lines removed. This is the normal way to get the content of unstructured fields. Character-set encodings will still be in place. Fields are stringified into their unfolded representation.</p> </li> <li><b>stripCFWS()</b> <p>Returns the text of structured fields, where new-lines and comments are removed from the string. This is a good start for parsing the field, for instance to find e-mail addresses in them.</p> </li> <li><b>Mail::Message::Field::Full::decodedBody()</b> <p>Studied fields can produce the unfolded text decoded into utf8 strings. This is an expensive process, but the only correct way to get the field's data. More useful for people who are not living in ASCII space.</p> </li> <li>Studied fields <p>Studied fields have powerful methods to provide ways to access and produce the contents of (structured) fields exactly as the involved rfcs prescribe.</p> </li>
</ul>
<p><i>Using simplified field access</i></p>
<p>Some fields are accessed that often that there are support methods to provide simplified access. All these methods are called upon a message directly.</p>
<p>» Example: of simplified field access</p>

<pre>  print $message-&gt;subject;
  print $message-&gt;get('subject') || '';  # same
  my @from = $message-&gt;from; # returns addresses
  $message-&gt;reply-&gt;send if $message-&gt;sender;
</pre>
<p>The &quot;sender&quot; method will return the address specified in the &quot;Sender&quot; field, or the first named in the &quot;From&quot; field. It will return &quot;undef&quot; in case no address is known.</p>
<p><i>Specifying field data</i></p>
<p>Field data can be anything, strongly dependent on the type of field at hand. If you decide to construct the fields very carefully via some Mail::Message::Field::Full extension (like via Mail::Message::Field::Addresses objects), then you will have protection build-in. However, you can bluntly create any Mail::Message::Field object based on some data.</p>
<p>When you create a field, you may specify a string, object, or an array of strings and objects. On the moment, objects are only used to help the construction on e-mail addresses, however you may add some of your own.</p>
<p>The following rules (implemented in <b>stringifyData()</b>) are obeyed given the argument is:</p>
<ul> <li>a string <p>The string must be following the (complicated) rules of the rfc2822, and is made field content as specified. When the string is not terminated by a new-line (&quot;\n&quot;) it will be folded according to the standard rules.</p> </li> <li>a Mail::Address object <p>The most used Perl object to parse and produce address lines. This object does not understand character set encodings in phrases.</p> </li> <li>a Mail::Identity object <p>As part of the User::Identity distribution, this object has full understanding of the meaning of one e-mail address, related to a person. All features defined by rfc2822 are implemented.</p> </li> <li>a User::Identity object <p>A person is specified, which may have more than one Mail::Identity's defined. Some methods, like <b>Mail::Message::reply()</b> and <b>Mail::Message::forward()</b> try to select the right e-mail address smart (see their method descriptions), but in other cases the first e-mail address found is used.</p> </li> <li>a User::Identity::Collection::Emails object <p>All Mail::Identity objects in the collection will be included in the field as a group carying the name of the collection.</p> </li> <li>any other object <p>For all other objects, the stringification overload is used to produce the field content.</p> </li> <li>an ARRAY <p>You may also specify an array with a mixture of any of the above. The elements will be joined as comma-separated list. If you do not want comma's inbetween, you will have to process the array yourself.</p> </li>
</ul>
<p>» Example: specifying simple field data</p>

<pre>  my $f = Mail::Message::Field-&gt;new(Subject =&gt; 'hi!');
  my $b = Mail::Message-&gt;build(Subject =&gt; 'monkey');
</pre>
<p>» Example: s specifying e-mail addresses for a field</p>

<pre>  use Mail::Address;
  my $fish = Mail::Address-&gt;new('Mail::Box', 'fish@tux.aq');
  print $fish-&gt;format;   # ==&gt; Mail::Box &lt;fish@tux.aq&gt;
  my $exa  = Mail::Address-&gt;new(undef, 'me@example.com');
  print $exa-&gt;format;    # ==&gt; me@example.com
  my $b = $msg-&gt;build(To =&gt; &quot;you@example.com&quot;);
  my $b = $msg-&gt;build(To =&gt; $fish);
  my $b = $msg-&gt;build(To =&gt; [ $fish, $exa ]);
  my @all = ($fish, &quot;you@example.com&quot;, $exa);
  my $b = $msg-&gt;build(To =&gt; \@all);
  my $b = $msg-&gt;build(To =&gt; [ &quot;xyz&quot;, @all ]);
</pre>
<p>» Example: specifying identities for a field</p>

<pre>  use User::Identity;
  my $patrik = User::Identity-&gt;new(
    name      =&gt; 'patrik',
    full_name =&gt; &quot;Patrik Fältström&quot;,  # from rfc
    charset   =&gt; &quot;ISO-8859-1&quot;,
  );
  $patrik-&gt;add(email =&gt; &quot;him@home.net&quot;);
  my $b = $msg-&gt;build(To =&gt; $patrik);
  $b-&gt;get('To')-&gt;print;
    # ==&gt; =?ISO-8859-1?Q?Patrik_F=E4ltstr=F6m?=
    #     &lt;him@home.net&gt;
</pre> <h3>Field class implementation</h3>
<p>For performance reasons only, there are three types of fields: the fast, the flexible, and the full understander:</p>
<ul> <li>Mail::Message::Field::Fast <p>&quot;Fast&quot; objects are not derived from a &quot;Mail::Reporter&quot;. The consideration is that fields are so often created, and such a small objects at the same time. The fast field implementation uses an array to store the data: that will be faster than using a hash. Fast fields are not easily inheritable, because the object creation and initiation is merged into one method.</p> </li> <li>Mail::Message::Field::Flex <p>The flexible implementation uses a hash to store the data. The <b>new()</b> and &quot;init&quot; methods are split, so this object is extensible.</p> </li> <li>Mail::Message::Field::Full <p>With a full implementation of all applicable RFCs (about 5), the best understanding of the fields is reached. However, this comes with a serious memory and performance penalty. These objects are created from fast or flex header fields when <b>study()</b> is called.</p> </li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: field content is not numerical: $content</dt> 
<dd>The numeric value of a field is requested (for instance the &quot;Lines&quot; or &quot;Content-Length&quot; fields should be numerical), however the data contains weird characters. Cast by toInt()</dd> 
<dt>Error: field name too long (max $count), in '$name'.</dt> 
<dd>It is not specified in the RFCs how long a field name can be, but at least it should be a few characters shorter than the line wrap. Cast by fold()</dd> 
<dt>Warning: illegal character in field name $name.</dt> 
<dd>A new field is being created which does contain characters not permitted by the RFCs. Using this field in messages may break other e-mail clients or transfer agents, and therefore mutulate or extinguish your message. Cast by consume()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
