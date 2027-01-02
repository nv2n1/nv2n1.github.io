---
title: "Mail::Message::Field::Fast(3)"
name: "mail-message-field-fast"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field-fast/"
description: "Mail::Message::Field::Fast – one line of a message header"
---

<p>Mail::Message::Field::Fast – one line of a message header</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field::Fast
   is a Mail::Message::Field
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  See Mail::Message::Field</code></pre><h2>DESCRIPTION</h2>
<p>This is the faster, but less flexible implementation of a header field. The data is stored in an array, and some hacks are made to speeds things up. Be gentle with me, and consider that each message contains many of these lines, so speed is very important here.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Field.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in Mail::Message::Field.</p>
<dl> 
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
<dt>$class-&gt;<b>new</b>(($line | $name, $body, [$attributes]), %options)</dt> 
<dd>The constructor of this object does not follow the usual practise within the Mail::Box suite: it does not use the constructor <b>Mail::Reporter::new()</b>. <p>The method can be used in one of the following ways:</p> </dd>
</dl> <ul> <li><b>new</b>($line, %options) <p>Pass a $line as it could be found in a file: a (possibly folded) line which is terminated by a new-line.</p> </li> <li><b>new</b>($name, $body, [$attributes], %options) <p>A set of values which shape the line.</p> </li>
</ul> <p>Create a new header field object. Specify the whole $line (encoded octets) at once, and it will be split-up for you. I case you already have the parts of the header line, you may specify them separately as $name and field $body.</p>
<p>In case you specify a single $body object, or an ARRAY of objects, these are processed to become suitable to fill a field, usually by simple strification. When you specify one or more Mail::Address objects, these are transformed into a string using their &quot;format&quot; method. You may also add one Mail::Message::Field, whose body is taken. In case of an array, the elements are joined into one string with a comma.</p>
<p>The $attributes can be exactly one string which may contain multiple attributes at once, quoted and formatted as required in RFC2822. As alternative, list of key-value pairs can be used. In this case, the values will get quoted if needed and everything formatted as the protocol demands. Improves base, see &quot;Constructors&quot; in Mail::Message::Field</p>
<p>» example:</p>

<pre>  my $mime = Mail::Message::Field-&gt;new(
    'Content-Type: text/plain; charset=US-ASCII');
  my $mime = Mail::Message::Field-&gt;new(
    'Content-Type' =&gt; 'text/plain; charset=US-ASCII');
  my $mime = Mail::Message::Field-&gt;new(
    'Content-Type' =&gt; 'text/plain', 'charset=US-ASCII');
  my $mime = Mail::Message::Field-&gt;new(
    'Content-Type' =&gt; 'text/plain', charset =&gt; 'Latin1');
  my $mime = Mail::Message::Field-&gt;new(
    To =&gt; Mail::Address-&gt;new('My', 'me@example.com');
  my $mime = Mail::Message::Field-&gt;new( Cc =&gt; [
    Mail::Address-&gt;new('You', 'you@example.com'),
    Mail::Address-&gt;new('His', 'he@example.com')
  ]);
</pre>
<p>But in practice, you can simply call</p>

<pre>  my $head = Mail::Message::Head-&gt;new;
  $head-&gt;add( 'Content-Type' =&gt; 'text/plain', charset =&gt; 'utf8');
</pre>
<p>which implicitly calls this constructor (when needed). You can specify the same things for <b>Mail::Message::Head::Complete::add()</b> as this &quot;new&quot; accepts.</p> <h3>Attributes</h3>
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
</dl> <h3>Access to the content</h3>
<p>Extends &quot;Access to the content&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$obj-&gt;<b>addresses</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>attribute</b>( $name, [$value] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>attributes</b>()</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>comment</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Access to the content&quot; in Mail::Message::Field</dd> 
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
</dl> <h3>Parsing</h3>
<p>Extends &quot;Parsing&quot; in Mail::Message::Field.</p>
<dl> 
<dt>$obj-&gt;<b>consume</b>( $line | &lt;$name,&lt;$body|$objects&gt;&gt; )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$obj-&gt;<b>defaultWrapLength</b>( [$length] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
<dt>$any-&gt;<b>fold</b>( $name, $body, [$maxchars] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Message::Field</dd> 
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
<dt>Warning: illegal character in field name $name.</dt> 
<dd>A new field is being created which does contain characters not permitted by the RFCs. Using this field in messages may break other e-mail clients or transfer agents, and therefore mutulate or extinguish your message. Cast by consume()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
