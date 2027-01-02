---
title: "Mail::Message::Field::Attribute(3)"
name: "mail-message-field-attribute"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-field-attribute/"
description: "Mail::Message::Field::Attribute – one attribute of a full field"
---

<p>Mail::Message::Field::Attribute – one attribute of a full field</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Field::Attribute
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $field    = $msg-&gt;head-&gt;get('Content-Disposition') or return;
  my $full     = $field-&gt;study;   # full understanding in unicode
  my $filename = $full-&gt;attribute('filename')           or return;
  print ref $filename;     # this class name
  print $filename;         # the attributes content in utf-8
  print $filename-&gt;value;  # same
  print $filename-&gt;string; # print string as was found in the file
  $filename-&gt;print(\*OUT); # print as was found in the file</code></pre><h2>DESCRIPTION</h2>
<p>Attributes within MIME fields can be quite complex, and therefore be slow and consumes a lot of memory. The Mail::Message::Field::Fast and Mail::Message::Field::Flex simplify them the attributes a lot, which may result in erroneous behavior in rare cases. With the increase of non-western languages on Internet, the need for the complex headers becomes more and more in demand.</p>
<p>A &quot;Mail::Message::Field::Attribute&quot; can be found in any structured Mail::Message::Field::Full header field.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Reporter.</p> <h2>OVERLOADED</h2>
<dl> 
<dt>overload: <b>&quot;&quot;</b> stringification</dt> 
<dd>Returns the decoded content of the attribute.</dd> 
<dt>overload: <b>cmp</b> string comparison</dt> 
<dd>When the second argument is a field, then both attribute name (case-sensitive) and the decoded value must be the same. Otherwise, the value is compared.</dd>
</dl> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Reporter.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Reporter.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( &lt;$name, [$value] | STRING&gt;, %options )</dt> 
<dd>Create a new attribute $name with the optional $value. If no $value is specified, the first argument of this method is inspected for an equals sign '='. If that character is present, the argument is taken as &quot;STRING&quot;, containing a preformatted attribute which is processed. Otherwise, the argument is taken as name without $value: set the value later with <b>value()</b>. <p>Whether encoding takes place depends on the %options and the existence of non-ascii characters in the $value. The $name can only contain ascii characters, hence is never encoded.</p> <p>To speed things up, attributes are not derived from the Mail::Reporter base-class. Improves base, see &quot;Constructors&quot; in Mail::Reporter</p>  <pre> -Option           --Default
  charset            'us-ascii'
  language           undef
  use_continuations  &lt;C&lt;true&gt;&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>The $value is translated from utf-8 (Perl internal) to this character set, and the resulting string is encoded if required. &quot;us-ascii&quot; is the normal encoding for e-mail. Valid character sets can be found with Encode::encodings(':all').</dd> 
<dt>language =&gt; STRING</dt> 
<dd>RFC2231 adds the possibility to specify a language with the field. When no language is specified, none is included in the encoding. Valid language names are defined by RFC2130. This module has only limited support for this feature.</dd> 
<dt>use_continuations =&gt; BOOLEAN</dt> 
<dd>Continuations are used to break-up long parameters into pieces which are no longer than 76 characters. Encodings are specified in RFC2231, but not supported by some Mail User Agents.</dd>
</dl> <p>» example:</p>

<pre>  my $fn    = Mail::Message::Field::Attribute-&gt;new(filename =&gt; 'xyz');
  my $fattr = 'Mail::Message::Field::Attribute';  # abbrev
  my $fn    = $fattr-&gt;new(
    filename =&gt; &quot;Re\xC7u&quot;,
    charset  =&gt; 'iso-8859-15',
    language =&gt; 'nl-BE'
  );
  print $fn;
    # --&gt;  filename*=iso-8859-15'nl-BE'Re%C7u
</pre> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Reporter.</p> <h3>Error handling</h3>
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
</dl> <h3>The attribute</h3>
<dl> 
<dt>$obj-&gt;<b>addComponent</b>(STRING)</dt> 
<dd>A component is a parameter as defined by RFC2045, optionally using encoding or continuations as defined by RFC2231. Components of an attribute are found when a field is being parsed. The RFCs are very strict on valid characters, but we cannot be: you have to accept what is coming in if you can. <p>» example:</p>  <pre>  my $param = Mail::Message::Field::Attribute-&gt;new;
  $param-&gt;addComponent(&quot;filename*=iso10646'nl-BE'%Re\47u&quot;);
    </pre> </dd> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Returns the character set which is used for this parameter. If any component is added which contains character set information, this is directly available. Be warned that a character-set is case insensitive.</dd> 
<dt>$obj-&gt;<b>language</b>()</dt> 
<dd>Returns the language which is defined in the argument. If no language is defined &quot;undef&quot; is returned, which should be interpreted as &quot;ANY&quot;</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Returns the name of this attribute.</dd> 
<dt>$obj-&gt;<b>string</b>()</dt> 
<dd>When called in LIST context, the lines are returned to be post-processed one after the other. In SCALAR context, this returns the formatted attribute list.</dd> 
<dt>$obj-&gt;<b>value</b>( [STRING] )</dt> 
<dd>Returns the value of this parameter, optionally after setting it first.</dd>
</dl> <h3>Attribute encoding</h3>
<dl> 
<dt>$obj-&gt;<b>decode</b>()</dt> 
<dd>Translate all known continuations into a value. The produced value is returned and may be utf-8 encoded or a plain string.</dd> 
<dt>$obj-&gt;<b>encode</b>()</dt> 

</dl> <h3>Internals</h3>
<dl> 
<dt>$obj-&gt;<b>mergeComponent</b>($attribute)</dt> 
<dd>Merge the components from the specified attribute into this attribute. This is needed when components of the same attribute are created separately. Merging is required by the field parsing.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Warning: illegal character in parameter name '$name'.</dt> 
<dd>The specified parameter name contains characters which are not permitted by the RFCs. You can better change the name into something which is accepted, or risk applications to corrupt or ignore the message. Cast by new()</dd> 
<dt>Error: too late to merge: value already changed.</dt> 
<dd>Cast by mergeComponent()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
