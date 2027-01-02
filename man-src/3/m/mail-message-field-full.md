---
title: "Mail::Message::Field::Full(3)"
name: "mail-message-field-full"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field-full/"
description: "Mail::Message::Field::Full – construct one smart line in a message header"
---

<p>Mail::Message::Field::Full – construct one smart line in a message header</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field::Full
   is a Mail::Message::Field
   is a Mail::Reporter
 Mail::Message::Field::Full is extended by
   Mail::Message::Field::Structured
   Mail::Message::Field::Unstructured
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # Getting to understand the complexity of a header field ...
  my $fast = $msg-&gt;head-&gt;get('subject');
  my $full = Mail::Message::Field::Full-&gt;from($fast);
  my $full = $msg-&gt;head-&gt;get('subject')-&gt;study;  # same
  my $full = $msg-&gt;head-&gt;study('subject');       # same
  my $full = $msg-&gt;study('subject');             # same
  # ... or build a complex header field yourself
  my $f = Mail::Message::Field::Full-&gt;new('To');
  my $f = Mail::Message::Field::Full-&gt;new('Subject: hi!');
  my $f = Mail::Message::Field::Full-&gt;new(Subject =&gt; 'hi!');</code></pre><h2>DESCRIPTION</h2>
<p>This is the <i>full</i> implementation of a header field: it has <i>full</i> understanding of all predefined header fields. These objects will be quite slow, because header fields can be very complex. Of course, this class delivers the optimal result, but for a quite large penalty in performance and memory consumption. Are you willing to accept?</p>
<p>This class supports the common header description from RFC2822 (formerly RFC822), the extensions with respect to character set encodings as specified in RFC2047, and the extensions on language specification and long parameter wrapping from RFC2231. If you do not need the latter two, then the Mail::Message::Field::Fast and Mail::Message::Field::Flex are enough for your application.</p>
<p>RFC5322 (&lt;https://www.rfc-editor.org/rfc/rfc5322.html&gt;) describes a long list of obsolete syntax for structured header fields. This mainly refers to disallowing white-spaces and folding on many inconvenient locations. This matches MailBox's natural behavior.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Field.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Message::Field.</p>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>In string context, the decoded body is returned, as if <b>decodedBody()</b> would have been called.</dd> 
<dt>overload: <b>'&quot;&quot;'</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Field</dd> 
<dt>overload: <b>'0+'</b> numification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Field</dd> 
<dt>overload: <b>'&lt;=</b>'&gt; numeric comparison</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Field</dd> 
<dt>overload: <b>bool</b> boolean</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Field</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Field</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Field.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Field</dd> 
<dt>$class-&gt;<b>from</b>($field, %options)</dt> 
<dd>Convert any $field (a Mail::Message::Field object) into a new Mail::Message::Field::Full object. This conversion is done the hard way: the string which is produced by the original object is parsed again. Usually, the string which is parsed is exactly the line (or lines) as found in the original input source, which is a good thing because Full fields are much more careful with the actual content. <p>%options are passed to the constructor (see <b>new()</b>). In any case, some extensions of this Full field class is returned. It depends on which field is created what kind of class we get.</p> <p>» example:</p>  <pre>  my $fast = $msg-&gt;head-&gt;get('subject');
  my $full = Mail::Message::Field::Full-&gt;from($fast);
  my $full = $msg-&gt;head-&gt;get('subject')-&gt;study;  # same
  my $full = $msg-&gt;head-&gt;study('subject');       # same
  my $full = $msg-&gt;get('subject');               # same
    </pre> </dd> 
<dt>$class-&gt;<b>new</b>(($line | $name, [$body], @attributes), %options)</dt> 
<dd>Creating a new field object the correct way is a lot of work, because there is so much freedom in the RFCs, but at the same time so many restrictions. Most fields are implemented, but if you have your own field (and do no want to contribute it to MailBox), then simply call new on your own package. <p>You have the choice to instantiate the object as string or in prepared parts:</p> </dd>
</dl> <ul> <li><b>new</b>($line, %options) <p>Pass a $line as it could be found in a file: a (possibly folded) line which is terminated by a new-line.</p> </li> <li><b>new</b>($name, [$body], @attributes, %options) <p>A set of values which shape the line.</p> </li>
</ul> <p>The $name is a wellformed header name (you may use <b>wellformedName()</b>) to be sure about the casing. The $body is a string, one object, or an ARRAY of objects. In case of objects, they must fit to the constructor of the field: the types which are accepted may differ. The optional ATTRIBUTE list contains Mail::Message::Field::Attribute objects. Finally, there are some OPTIONS. Improves base, see &quot;Constructors&quot; in Mail::Message::Field</p>

<pre> -Option  --Default
  charset   undef
  encoding  'q'
  force     false
  language  undef
</pre>
<dl> 
<dt>charset =&gt; $charset</dt> 
<dd>The body is specified in UTF-8, and must become 7-bits ascii to be transmited. Specify a $charset to which the multi-byte utf8 is converted before it gets encoded. See <b>encode()</b>, which does the job.</dd> 
<dt>encoding =&gt; 'q'|'Q'|'b'|'B'</dt> 
<dd>Non-ascii characters are encoded using Quoted-Printable ('q' or 'Q') or Base64 ('b' or 'B') encoding.</dd> 
<dt>force =&gt; BOOLEAN</dt> 
<dd>Enforce encoding in the specified charset, even when it is not needed because the body does not contain any non-ascii characters.</dd> 
<dt>language =&gt; $language</dt> 
<dd>The $language used can be specified, however is rarely used my mail clients.</dd>
</dl> <p>» example:</p>

<pre>  my $s = Mail::Message::Field::Full-&gt;new('Subject: Hello World');
  my $s = Mail::Message::Field::Full-&gt;new('Subject', 'Hello World');
  my @attrs   = (Mail::Message::Field::Attribute-&gt;new(...), ...);
  my @options = (extra =&gt; 'the color blue');
  my $t = Mail::Message::Field::Full-&gt;new(To =&gt; \@addrs, @attrs, @options);
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$obj-&gt;<b>Name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>body</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>folded</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>foldedBody</b>( [$body] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>unfoldedBody</b>( [$body, [$wrap]] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>wellformedName</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Message::Field</dd>
</dl> <h3>The field</h3>
<p>Extends &quot;The field&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$any-&gt;<b>isStructured</b>( [$name] )</dt> 
<dd>Inherited, see &quot;The field&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>length</b>()</dt> 
<dd>Inherited, see &quot;The field&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>nrLines</b>()</dt> 
<dd>Inherited, see &quot;The field&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;The field&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>size</b>()</dt> 
<dd>Inherited, see &quot;The field&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>string</b>( [$wrap] )</dt> 
<dd>Inherited, see &quot;The field&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>toDisclose</b>()</dt> 
<dd>Inherited, see &quot;The field&quot; in Mail::Message::Field</dd>
</dl> <h3>Access to the body</h3>
<dl> 
<dt>$obj-&gt;<b>decodedBody</b>(%options)</dt> 
<dd>Returns the unfolded body of the field, where encodings are resolved. The returned line will still contain comments and such. The %options are passed to the decoder, see <b>decode()</b>. <p>BE WARNED: if the field is a structured field, the content may change syntax, because of encapsulated special characters. By default, the body is decoded as text, which results in a small difference within comments as well (read the RFC).</p> </dd>
</dl> <h3>Access to the content</h3>
<p>Extends &quot;Access to the content&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>attribute</b>( $name, [$value] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>attributes</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>beautify</b>()</dt> 
<dd>For structured header fields, this removes the original encoding of the field's body (the format as it was offered to <b>parse()</b>), therefore the next request for the field will have to re-produce the read data clean and nice. For unstructured bodies, this method doesn't do a thing.</dd> 
<dt>$obj-&gt;<b>comment</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>createComment</b>(STRING, %options)</dt> 
<dd>Create a comment to become part in a field. Comments are automatically included within parenthesis. Matching pairs of parenthesis are permitted within the &quot;STRING&quot;. When a non-matching parenthesis are used, it is only permitted with an escape (a backslash) in front of them. These backslashes will be added automatically if needed (don't worry!). Backslashes will stay, except at the end, where it will be doubled. <p>The %options are &quot;charset&quot;, &quot;language&quot;, and &quot;encoding&quot; as always. The created comment is returned.</p> </dd> 
<dt>$any-&gt;<b>createPhrase</b>(STRING, %options)</dt> 
<dd>A phrase is a text which plays a well defined role. This is the main difference with comments, which have do specified meaning. Some special characters in the phrase will cause it to be surrounded with double quotes: do not specify them yourself. <p>The %options are &quot;charset&quot;, &quot;language&quot;, and &quot;encoding&quot;, as always.</p> </dd> 
<dt>$any-&gt;<b>dateToTimestamp</b>(STRING)</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>stripCFWS</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>study</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>toDate</b>( [$time] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>toInt</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd>
</dl> <h3>Internals</h3>
<dl> 
<dt>$any-&gt;<b>decode</b>(STRING, %options)</dt> 
<dd>Decode field encoded &quot;STRING&quot; to an utf8 string. The input &quot;STRING&quot; is part of a header field, and as such, may contain encoded words in “&quot;=?...?.?...?=&quot;” format defined by RFC2047. The &quot;STRING&quot; may contain multiple encoded parts, maybe using different character sets. <p>Be warned: you MUST first interpret the field into parts, like phrases and comments, and then decode each part separately, otherwise the decoded text may interfere with your markup characters.</p> <p>Be warned: language information, which is defined in RFC2231, is ignored.</p> <p>Encodings with unknown charsets are left untouched [requires v2.085, otherwise croaked]. Unknown characters within an charset are replaced by a “&quot;?&quot;”.</p>  <pre> -Option --Default
  is_text  true
    </pre> </dd>
</dl> <dl> 
<dt>is_text =&gt; BOOLEAN</dt> 
<dd>Encoding on text is slightly more complicated than encoding structured data, because it contains blanks. Visible blanks have to be ignored between two encoded words in the text, but not when an encoded word follows or precedes an unencoded word. Phrases and comments are texts.</dd>
</dl> <p>» example:</p>

<pre>  print Mail::Message::Field::Full-&gt;decode('=?iso-8859-1?Q?J=F8rgen?=');
     # prints   JE&lt;0slash&gt;rgen
</pre> <dl> 
<dt>$obj-&gt;<b>encode</b>(STRING, %options)</dt> 
<dd>Encode the (possibly utf8 encoded) &quot;STRING&quot; to a string which is acceptable to the RFC2047 definition of a header: only containing us-ascii characters.  <pre> -Option  --Default
  charset   'us-ascii'
  encoding  'q'
  force     false
  language  undef
  name      undef
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>&quot;STRING&quot; is an utf8 string which has to be translated into any byte-wise character set for transport, because MIME-headers can only contain ascii characters.</dd> 
<dt>encoding =&gt; 'q'|'Q'|'b'|'B'</dt> 
<dd>The character encoding to be used. With &quot;q&quot; or &quot;Q&quot;, quoted-printable encoding will be used. With &quot;b &quot; or &quot;B &quot;, base64 encoding will be taken.</dd> 
<dt>force =&gt; BOOLEAN</dt> 
<dd>Encode the string, even when it only contains us-ascii characters. By default, this is off because it decreases readibility of the produced header fields.</dd> 
<dt>language =&gt; STRING</dt> 
<dd>RFC2231 defines how to specify language encodings in encoded words. The &quot;STRING&quot; is a strandard iso language name.</dd> 
<dt>name =&gt; STRING</dt> 
<dd>When the name of the field is given, the first encoded line will be shorter.</dd>
</dl>  <h3>Parsing</h3>
<p>You probably do not want to call these parsing methods yourself: use the standard constructors (<b>new()</b>) and it will be done for you.</p>
<p>Extends &quot;Parsing&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$obj-&gt;<b>consume</b>( $line | &lt;$name,&lt;$body|$objects&gt;&gt; )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>consumeComment</b>(STRING)</dt> 
<dd>Try to read a comment from the &quot;STRING&quot;. When successful, the comment without encapsulating parenthesis is returned, together with the rest of the string.</dd> 
<dt>$obj-&gt;<b>consumeDotAtom</b>(STRING)</dt> 
<dd>Returns three elemens: the atom-text, the rest string, and the concatenated comments. Both atom and comments can be &quot;undef&quot;.</dd> 
<dt>$any-&gt;<b>consumePhrase</b>(STRING)</dt> 
<dd>Take the &quot;STRING&quot;, and try to strip-off a valid phrase. In the obsolete phrase syntax, any sequence of words is accepted as phrase (as long as certain special characters are not used). RFC2822 is stricter: only one word or a quoted string is allowed. As always, the obsolete syntax is accepted, and the new syntax is produced. <p>This method returns two elements: the phrase (or &quot;undef&quot;) followed by the resulting string. The phrase will be removed from the optional quotes. Be warned that “&quot;&quot;” will return an empty, valid phrase.</p> <p>» example:</p>  <pre>  my ($phrase, $rest) = $field-&gt;consumePhrase( q[&quot;hi!&quot; &lt;sales@example.com&gt;] );
    </pre> </dd> 
<dt>$obj-&gt;<b>defaultWrapLength</b>( [$length] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>fold</b>( $name, $body, [$maxchars] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>parse</b>(STRING)</dt> 
<dd>Get the detailed information from the &quot;STRING&quot;, and store the data found in the field object. The accepted input is very field type dependent. Unstructured fields do no parsing whatsoever.</dd> 
<dt>$obj-&gt;<b>produceBody</b>()</dt> 
<dd>Produce the text for the field, based on the information stored within the field object. <p>Usually, you wish the exact same line as was found in the input source of a message. But when you have created a field yourself, it should get formatted. You may call <b>beautify()</b> on a preformatted field to enforce a call to this method when the field is needed later.</p> </dd> 
<dt>$obj-&gt;<b>setWrapLength</b>( [$length] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>stringifyData</b>(STRING|ARRAY|$objects)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>unfold</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message::Field.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: field content is not numerical: $content</dt> 
<dd>The numeric value of a field is requested (for instance the &quot;Lines&quot; or &quot;Content-Length&quot; fields should be numerical), however the data contains weird characters. Cast by toInt()</dd> 
<dt>Error: field name too long (max $count), in '$name'.</dt> 
<dd>It is not specified in the RFCs how long a field name can be, but at least it should be a few characters shorter than the line wrap. Cast by fold()</dd> 
<dt>Warning: illegal character in charset '$name'.</dt> 
<dd>The field is created with an utf8 string which only contains data from the specified character set. However, that character set can never be a valid name because it contains characters which are not permitted. Cast by encode()</dd> 
<dt>Warning: illegal character in field name $name.</dt> 
<dd>A new field is being created which does contain characters not permitted by the RFCs. Using this field in messages may break other e-mail clients or transfer agents, and therefore mutulate or extinguish your message. Cast by consume()</dd> 
<dt>Warning: illegal character in language '$name'.</dt> 
<dd>The field is created with data which is specified to be in a certain language, however, the name of the language cannot be valid: it contains characters which are not permitted by the RFCs. Cast by encode()</dd> 
<dt>Warning: illegal encoding '$name', using 'q'.</dt> 
<dd>The RFCs only permit base64 (&quot;b &quot; or &quot;B &quot;) or quoted-printable (&quot;q&quot; or &quot;Q&quot;) encoding. Other than these four options are illegal. Cast by encode()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
