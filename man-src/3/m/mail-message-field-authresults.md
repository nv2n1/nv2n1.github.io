---
title: "Mail::Message::Field::AuthResults(3)"
name: "mail-message-field-authresults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field-authresults/"
description: "Mail::Message::Field::AuthResults – message header field authentication result"
---

<p>Mail::Message::Field::AuthResults – message header field authentication result</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field::AuthResults
   is a Mail::Message::Field::Structured
   is a Mail::Message::Field::Full
   is a Mail::Message::Field
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $f = Mail::Message::Field-&gt;new('Authentication-Results' =&gt; '...');
  my $g = Mail::Message::Field-&gt;new('Authentication-Results');
  $g-&gt;addResult(method =&gt; 'dkim', result =&gt; 'fail');</code></pre><h2>DESCRIPTION</h2>
<p>Mail Transfer Agents may check the authenticity of an incoming message. They add 'Authentication-Results' headers, maybe more than one. This implementation is based on RFC7601.</p>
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
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Message::Field::Structured  <pre> -Option    --Defined in                      --Default
  attributes  Mail::Message::Field::Structured  &lt;ignored&gt;
  charset     Mail::Message::Field::Full        undef
  datum       Mail::Message::Field::Structured  undef
  encoding    Mail::Message::Field::Full        'q'
  force       Mail::Message::Field::Full        false
  language    Mail::Message::Field::Full        undef
  results                                       []
  server                                        &lt;required&gt;
  version                                       undef
    </pre> </dd>
</dl> <dl> 
<dt>attributes =&gt; \@attributes|\%attributes</dt> 
 
<dt>charset =&gt; $charset</dt> 
 
<dt>datum =&gt; $date</dt> 
 
<dt>encoding =&gt; 'q'|'Q'|'b'|'B'</dt> 
 
<dt>force =&gt; BOOLEAN</dt> 
 
<dt>language =&gt; $language</dt> 
 
<dt>results =&gt; ARRAY</dt> 
<dd>Each authentication method is represented by a HASH, which contains the 'method' and 'result' keys. Sometimes, there is a 'comment'. Properties of form 'ptype.pname' will be there as well.</dd> 
<dt>server =&gt; $domain</dt> 
<dd>Where the authentication tool ran. This should be your local service, otherwise you may accept spoofed headers!</dd> 
<dt>version =&gt; INTEGER</dt> 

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
<dt>$obj-&gt;<b>addAttribute</b>(...)</dt> 
<dd>Attributes are not supported here.</dd> 
<dt>$obj-&gt;<b>addResult</b>(HASH|PAIRS)</dt> 
<dd>Add new results to this header. Invalid results are ignored.</dd> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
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
<dt>$obj-&gt;<b>results</b>()</dt> 
<dd>Returns a LIST of result HASHes. Each HASH at least contains keys 'method', 'method_version', and 'result'.</dd> 
<dt>$obj-&gt;<b>server</b>()</dt> 
<dd>The hostname which ran this authentication tool.</dd> 
<dt>$any-&gt;<b>stripCFWS</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>study</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>toDate</b>( [$time] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>toInt</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>version</b>()</dt> 
<dd>The version of the 'Authentication-Results' header, which may be different from '1' (default) for successors of RFC7601.</dd>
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
<dt>$any-&gt;<b>consumeComment</b>(STRING)</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field::Full</dd> 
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
<dt>Warning: illegal character in charset '$name'.</dt> 
<dd>The field is created with an utf8 string which only contains data from the specified character set. However, that character set can never be a valid name because it contains characters which are not permitted. Cast by encode()</dd> 
<dt>Warning: illegal character in field name $name.</dt> 
<dd>A new field is being created which does contain characters not permitted by the RFCs. Using this field in messages may break other e-mail clients or transfer agents, and therefore mutulate or extinguish your message. Cast by consume()</dd> 
<dt>Warning: illegal character in language '$name'.</dt> 
<dd>The field is created with data which is specified to be in a certain language, however, the name of the language cannot be valid: it contains characters which are not permitted by the RFCs. Cast by encode()</dd> 
<dt>Warning: illegal encoding '$name', using 'q'.</dt> 
<dd>The RFCs only permit base64 (&quot;b &quot; or &quot;B &quot;) or quoted-printable (&quot;q&quot; or &quot;Q&quot;) encoding. Other than these four options are illegal. Cast by encode()</dd> 
<dt>Error: no attributes for Authentication-Results.</dt> 
<dd>Is is not possible to add attributes to this field. Cast by addAttribute()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
