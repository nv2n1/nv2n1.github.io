---
title: "Mail::Message::Field::Addresses(3)"
name: "mail-message-field-addresses"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field-addresses/"
description: "Mail::Message::Field::Addresses – Fields with e-mail addresses"
---

<p>Mail::Message::Field::Addresses – Fields with e-mail addresses</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field::Addresses
   is a Mail::Message::Field::Structured
   is a Mail::Message::Field::Full
   is a Mail::Message::Field
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $cc = Mail::Message::Field::Full-&gt;new('Cc');
  my $me = Mail::Message::Field::Address-&gt;parse('"Test" &lt;test@mail.box&gt;')
  my $other = Mail::Message::Field::Address-&gt;new(phrase =&gt; 'Other',
        address =&gt; 'other@example.com');
  $cc-&gt;addAddress($me);
  $cc-&gt;addAddress($other, group =&gt; 'them');
  $cc-&gt;addAddress(phrase =&gt; 'third', address =&gt; 'more@any.museum',
    group =&gt; 'them');
  my $group = $cc-&gt;addGroup(name =&gt; 'collegues');
  $group-&gt;addAddress($me);
  $group-&gt;addAddress(phrase =&gt; "You", address =&gt; 'you@example.com');
  my $msg = Mail::Message-&gt;build(Cc =&gt; $cc);
  print $msg-&gt;string;
  my $g  = Mail::Message::Field::AddrGroup-&gt;new(...);
  $cc-&gt;addGroup($g);</code></pre><h2>DESCRIPTION</h2>
<p>All header fields which contain e-mail addresses only. Not all address fields have the same possibilities, but they are all parsed the same: you never know how broken the applications are which produce those messages.</p>
<p>When you try to create constructs which are not allowed for a certain kind of field, you will be warned.</p>
<p>RFC5322 did allow address groups for &quot;To&quot; and &quot;Cc&quot;, but not to be used in (amongst other) &quot;From&quot; and &quot;Sender&quot; fields. This restriction got lifted by RFC6854 (2013). &lt;https://www.rfc-editor.org/rfc/rfc6854&gt;</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Field::Structured.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Message::Field::Structured.</p>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>Inherited, see &quot;OVERLOADED&quot; in Mail::Message::Field::Full</dd> 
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
<p>Extends &quot;METHODS&quot; in Mail::Message::Field::Structured.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Field::Structured.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Field</dd> 
<dt>$class-&gt;<b>from</b>($field, %options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Field::Full</dd> 
<dt>$class-&gt;<b>new</b>()</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Message::Field::Structured  <pre> -Option    --Defined in                      --Default
  attributes  Mail::Message::Field::Structured  &lt;ignored&gt;
  charset     Mail::Message::Field::Full        undef
  datum       Mail::Message::Field::Structured  undef
  encoding    Mail::Message::Field::Full        'q'
  force       Mail::Message::Field::Full        false
  language    Mail::Message::Field::Full        undef
    </pre> </dd>
</dl> <dl> 
<dt>attributes =&gt; \@attributes|\%attributes</dt> 
 
<dt>charset =&gt; $charset</dt> 
 
<dt>datum =&gt; $date</dt> 
 
<dt>encoding =&gt; 'q'|'Q'|'b'|'B'</dt> 
 
<dt>force =&gt; BOOLEAN</dt> 
 
<dt>language =&gt; $language</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Field::Structured.</p>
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
<p>Extends &quot;The field&quot; in Mail::Message::Field::Structured.</p>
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
<p>Extends &quot;Access to the body&quot; in Mail::Message::Field::Structured.</p>
<dl> 
<dt>$obj-&gt;<b>decodedBody</b>(%options)</dt> 
<dd>Inherited, see &quot;Access to the body&quot; in Mail::Message::Field::Full</dd>
</dl> <h3>Access to the content</h3>
<p>Extends &quot;Access to the content&quot; in Mail::Message::Field::Structured.</p>
<dl> 
<dt>$obj-&gt;<b>addAddress</b>( [$address], %options )</dt> 
<dd>Add an $address to the field. The addresses are organized in groups. If no group is specified, the default group is taken to store the address in. If no $address is specified, the option must be sufficient to create a Mail::Message::Field::Address from. See the %options of <b>Mail::Message::Field::Address::new()</b>.  <pre> -Option--Default
  group   ''
    </pre> </dd>
</dl> <dl> 
<dt>group =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>addAttribute</b>(...)</dt> 
<dd>Attributes are not supported for address fields.</dd> 
<dt>$obj-&gt;<b>addGroup</b>($group|%options)</dt> 
<dd>Add a group of addresses to this field. A $group can be specified, which is a Mail::Message::Field::AddrGroup object, or one is created for you using the %options. The group is returned.  <pre> -Option--Default
  name    ''
    </pre> </dd>
</dl> <dl> 
<dt>name =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Returns a list with all addresses defined in any group of addresses: all addresses which are specified on the line. The addresses are Mail::Message::Field::Address objects. Improves base, see &quot;Access to the content&quot; in Mail::Message::Field <p>» example:</p>  <pre>  my @addr = $field-&gt;addresses;
    </pre> </dd> 
<dt>$obj-&gt;<b>attrPairs</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field::Structured</dd> 
<dt>$obj-&gt;<b>attribute</b>( $object|&lt;STRING, %options&gt;|&lt;$name,$value,%options&gt; )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field::Structured</dd> 
<dt>$obj-&gt;<b>attributes</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field::Structured</dd> 
<dt>$obj-&gt;<b>beautify</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>comment</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>createComment</b>(STRING, %options)</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field::Full</dd> 
<dt>$any-&gt;<b>createPhrase</b>(STRING, %options)</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field::Full</dd> 
<dt>$any-&gt;<b>dateToTimestamp</b>(STRING)</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>group</b>($name)</dt> 
<dd>Returns the group of addresses with the specified $name, or &quot;undef&quot; if it does not exist. If $name is &quot;undef&quot;, then the default groep is returned.</dd> 
<dt>$obj-&gt;<b>groupNames</b>()</dt> 
<dd>Returns a list with all group names which are defined.</dd> 
<dt>$obj-&gt;<b>groups</b>()</dt> 
<dd>Returns all address groups which are defined in this field. Each element is a Mail::Message::Field::AddrGroup object.</dd> 
<dt>$any-&gt;<b>stripCFWS</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>study</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>toDate</b>( [$time] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>toInt</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Field::Structured.</p>
<dl> 
<dt>$any-&gt;<b>decode</b>(STRING, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>encode</b>(STRING, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Field::Full</dd>
</dl> <h3>Parsing</h3>
<p>Extends &quot;Parsing&quot; in Mail::Message::Field::Structured.</p>
<dl> 
<dt>$obj-&gt;<b>consume</b>( $line | &lt;$name,&lt;$body|$objects&gt;&gt; )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>consumeAddress</b>(STRING, %options)</dt> 
<dd>Try to destilate address information from the &quot;STRING&quot;. Returned are an address <b>object</b> and the left-over string. If no address was found, the first returned value is &quot;undef&quot;.</dd> 
<dt>$any-&gt;<b>consumeComment</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>consumeDomain</b>(STRING)</dt> 
<dd>Try to get a valid domain representation from &quot;STRING&quot;. Returned are the domain string as found (or &quot;undef&quot;) and the rest of the string.</dd> 
<dt>$obj-&gt;<b>consumeDotAtom</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
<dt>$any-&gt;<b>consumePhrase</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>datum</b>( [$value] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Structured</dd> 
<dt>$obj-&gt;<b>defaultWrapLength</b>( [$length] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>fold</b>( $name, $body, [$maxchars] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>parse</b>($string)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>produceBody</b>()</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>setWrapLength</b>( [$length] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>stringifyData</b>(STRING|ARRAY|$objects)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>unfold</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Field::Structured.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Field::Structured.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message::Field::Structured.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: field content is not numerical: $content</dt> 
<dd>The numeric value of a field is requested (for instance the &quot;Lines&quot; or &quot;Content-Length&quot; fields should be numerical), however the data contains weird characters. Cast by toInt()</dd> 
<dt>Error: field name too long (max $count), in '$name'.</dt> 
<dd>It is not specified in the RFCs how long a field name can be, but at least it should be a few characters shorter than the line wrap. Cast by fold()</dd> 
<dt>Warning: ignoring addressless phrase '$phrase'.</dt> 
<dd>Cast by parse()</dd> 
<dt>Warning: illegal character in charset '$name'.</dt> 
<dd>The field is created with an utf8 string which only contains data from the specified character set. However, that character set can never be a valid name because it contains characters which are not permitted. Cast by encode()</dd> 
<dt>Warning: illegal character in field name $name.</dt> 
<dd>A new field is being created which does contain characters not permitted by the RFCs. Using this field in messages may break other e-mail clients or transfer agents, and therefore mutulate or extinguish your message. Cast by consume()</dd> 
<dt>Warning: illegal character in language '$name'.</dt> 
<dd>The field is created with data which is specified to be in a certain language, however, the name of the language cannot be valid: it contains characters which are not permitted by the RFCs. Cast by encode()</dd> 
<dt>Warning: illegal encoding '$name', using 'q'.</dt> 
<dd>The RFCs only permit base64 (&quot;b &quot; or &quot;B &quot;) or quoted-printable (&quot;q&quot; or &quot;Q&quot;) encoding. Other than these four options are illegal. Cast by encode()</dd> 
<dt>Warning: illegal part in address field $name: $part.</dt> 
<dd>Cast by parse()</dd> 
<dt>Error: no attributes for address fields.</dt> 
<dd>Is is not possible to add attributes to address fields: it is not permitted by the RFCs. Cast by addAttribute()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
