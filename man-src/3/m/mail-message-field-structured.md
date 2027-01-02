---
title: "Mail::Message::Field::Structured(3)"
name: "mail-message-field-structured"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field-structured/"
description: "Mail::Message::Field::Structured – one line of a structured message header"
---

<p>Mail::Message::Field::Structured – one line of a structured message header</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field::Structured
   is a Mail::Message::Field::Full
   is a Mail::Message::Field
   is a Mail::Reporter
 Mail::Message::Field::Structured is extended by
   Mail::Message::Field::Addresses
   Mail::Message::Field::AuthResults
   Mail::Message::Field::DKIM
   Mail::Message::Field::Date
   Mail::Message::Field::URIs
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $f = Mail::Message::Field::Full
             -&gt;new('Content-Type' =&gt; 'text/html');
  my @encode = (charset =&gt; 'jp', use_continuations =&gt; 1);
  $f-&gt;attribute('filename=passwd');
  $f-&gt;attribute(filename =&gt; 'passwd', @encode);
  my $attr = Mail::Message::Field::Attribute-&gt;new(...);
  $f-&gt;attribute($attr);</code></pre><h2>DESCRIPTION</h2>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Field::Full.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Message::Field::Full.</p>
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
<p>Extends &quot;METHODS&quot; in Mail::Message::Field::Full.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Field::Full.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Field</dd> 
<dt>$class-&gt;<b>from</b>($field, %options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Field::Full</dd> 
<dt>$class-&gt;<b>new</b>(($line | $name, $body, @attributes), %options)</dt> 

</dl> <ul> <li><b>new</b>($line) <p>Pass a $line as it could be found in a file: a (possibly folded) line which is terminated by a new-line.</p> </li> <li><b>new</b>($name, $body, @attributes, %options) <p>A set of values which shape the line.</p> </li>
</ul> <p>The $name is a wellformed header name (you may use <b>wellformedName()</b>) to be sure about the casing. The $body is a string, one body object, or an ARRAY of body objects. In case of objects, they must fit to the constructor of the field: the types which are accepted may differ. The @attributes LIST contains Mail::Message::Field::Attribute objects. Finally, there are some %options. Improves base, see &quot;METHODS&quot; in Mail::Message::Field::Full</p>

<pre> -Option    --Defined in                --Default
  attributes                              +[ ]
  charset     Mail::Message::Field::Full  undef
  datum                                   undef
  encoding    Mail::Message::Field::Full  'q'
  force       Mail::Message::Field::Full  false
  language    Mail::Message::Field::Full  undef
</pre>
<dl> 
<dt>attributes =&gt; \@attributes|\%attributes</dt> 
<dd>There are various ways to specify these attributes: pass an ARRAY which list of key-value pairs representing @attributes, or an HASH containing these pairs, or an ARRAY with Mail::Message::Field::Attribute objects.</dd> 
<dt>charset =&gt; $charset</dt> 
 
<dt>datum =&gt; $date</dt> 
<dd>The method name <i>body</i> is very confusing, even in the RFC. In MailBox, for historical reasons, <b>body()</b> returns the part of the field contents before the first semi-colon. <b>foldedBody()</b> and <b>unfoldedBody()</b> address the whole field. <p>There is no common name for the piece of data before the parameters (attributes) in the field-content mentioned in the RFCs, so let's call it &quot;datum&quot;.</p> </dd> 
<dt>encoding =&gt; 'q'|'Q'|'b'|'B'</dt> 
 
<dt>force =&gt; BOOLEAN</dt> 
 
<dt>language =&gt; $language</dt> 

</dl> <p>» example: of a structured field</p>

<pre>  my @attrs   = (Mail::Message::Field::Attribute-&gt;new(...), ...);
  my %options = (extra =&gt; 'the color blue');
  my $t = Mail::Message::Field::Full-&gt;new(To =&gt; \@addrs, @attrs, %options);
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Field::Full.</p>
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
<p>Extends &quot;The field&quot; in Mail::Message::Field::Full.</p>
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
<p>Extends &quot;Access to the body&quot; in Mail::Message::Field::Full.</p>
<dl> 
<dt>$obj-&gt;<b>decodedBody</b>(%options)</dt> 
<dd>Inherited, see &quot;Access to the body&quot; in Mail::Message::Field::Full</dd>
</dl> <h3>Access to the content</h3>
<p>Extends &quot;Access to the content&quot; in Mail::Message::Field::Full.</p>
<dl> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>attrPairs</b>()</dt> 
<dd>Returns a list with attribute name and value pairs.</dd> 
<dt>$obj-&gt;<b>attribute</b>( $object|&lt;STRING, %options&gt;|&lt;$name,$value,%options&gt; )</dt> 
<dd>Add an attribute to the field. The attributes are added left-to-right into the string representation of the field, although the order of the attributes is un-important, according to the RFCs. <p>You may pass a fully prepared Mail::Message::Field::Attribute $object, if you like to do all preparations for correct representation of the data yourself. You may also pass one &quot;STRING&quot;, which is a fully prepared attribute. This &quot;STRING&quot; will not be changed, so be careful about quoting and encodings.</p> <p>As third possibility, you can specify an attribute $name and its $value. An attribute object will be created for you implicitly in both cases where such object is not supplied, passing the %options. See <b>Mail::Message::Field::Attribute::new()</b> about the available %options.</p> <p>The attribute object is returned, however, when continuations are used this may be an object you already know about. &quot;undef&quot; is returned when construction fails (when the attribute is incorrect). Improves base, see &quot;Access to the content&quot; in Mail::Message::Field</p> <p>» example:</p>  <pre>  $f-&gt;attribute(filename =&gt; 'passwd');
  $f-&gt;attribute(filename =&gt; 'passwd', use_continuations =&gt; 0);
  my $attr = Mail::Message::Field::Attribute-&gt;new(...);
  $f-&gt;attribute($attr);
    </pre> </dd> 
<dt>$obj-&gt;<b>attributes</b>()</dt> 
<dd>Returns a list with all attributes, which are all Mail::Message::Field::Attribute objects. The attributes are not ordered in any way. The list may be empty. Double attributes or continuations are folded into one. Improves base, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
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
<dt>$any-&gt;<b>stripCFWS</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>study</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>toDate</b>( [$time] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>toInt</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Field::Full.</p>
<dl> 
<dt>$any-&gt;<b>decode</b>(STRING, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>encode</b>(STRING, %options)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Field::Full</dd>
</dl> <h3>Parsing</h3>
<p>Extends &quot;Parsing&quot; in Mail::Message::Field::Full.</p>
<dl> 
<dt>$obj-&gt;<b>consume</b>( $line | &lt;$name,&lt;$body|$objects&gt;&gt; )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>consumeComment</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>consumeDotAtom</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
<dt>$any-&gt;<b>consumePhrase</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
<dt>$obj-&gt;<b>datum</b>( [$value] )</dt> 
<dd>The part of the field before the semi-colon (&quot;;&quot;).</dd> 
<dt>$obj-&gt;<b>defaultWrapLength</b>( [$length] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>fold</b>( $name, $body, [$maxchars] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>parse</b>(STRING)</dt> 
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
<p>Extends &quot;Error handling&quot; in Mail::Message::Field::Full.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Field::Full.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Message::Field::Full.</p> <h2>DIAGNOSTICS</h2>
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
