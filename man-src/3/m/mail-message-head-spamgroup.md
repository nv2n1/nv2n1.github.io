---
title: "Mail::Message::Head::SpamGroup(3)"
name: "mail-message-head-spamgroup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-head-spamgroup/"
description: "Mail::Message::Head::SpamGroup – spam fighting related header fields"
---

<p>Mail::Message::Head::SpamGroup – spam fighting related header fields</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Head::SpamGroup
   is a Mail::Message::Head::FieldGroup
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $sg = Mail::Message::Head::SpamGroup-&gt;new(head =&gt; $head, ...);
  $head-&gt;addSpamGroup($sg);
  my $sg = $head-&gt;addSpamGroup( &lt;options&gt; );
  $sg-&gt;delete;
  my @sgs = $head-&gt;spamGroups;</code></pre><h2>DESCRIPTION</h2>
<p>A <i>spam group</i> is a set of header fields which are added by spam detection and spam fighting software. This class knows various details about that software.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Head::FieldGroup.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Head::FieldGroup.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>clone</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$any-&gt;<b>fighter</b>($name, %options)</dt> 
<dd>Get the settings of a certain spam-fighter, optionally after setting them. The <b>knownFighters()</b> method returns the defined names. The names are case-sensitive. <p>The %options are all passed as settings to the spamfilter, except the few which are listed here specifically.</p>  <pre> -Option --Default
  fields   &lt;required&gt;
  isspam   &lt;required&gt;
  version  undef
    </pre> </dd>
</dl> <dl> 
<dt>fields =&gt; REGEXP</dt> 
<dd>The regular expression which indicates which of the header fields are added by the spam fighter software.</dd> 
<dt>isspam =&gt; CODE</dt> 
<dd>The CODE must return &quot;true&quot; or &quot;false&quot;, to indicate whether the spam fighter thinks that the message contains spam. The CODE ref is called with the spamgroup object (under construction) and the header which is inspected.</dd> 
<dt>version =&gt; CODE</dt> 
<dd>Can be called to collect the official name and the version of the software which is used to detect spam. The CODE ref is called with the spamgroup object (under construction) and the header which is inspected.</dd>
</dl> <p>» example: adding your own spam-fighter definitions</p>

<pre>  Mail::Message::Head::SpamGroup-&gt;fighter( 'MY-OWN',
     fields =&gt; qw/^x-MY-SPAM-DETECTOR-/,
     isspam =&gt; sub { my ($sg, $head) = @_; $head-&gt;fields &gt; 100 },
  );
</pre> <dl> 
<dt>$obj-&gt;<b>from</b>($head|$message, %options)</dt> 
<dd>Returns a list of &quot;Mail::Message::Head::SpamGroup&quot; objects, based on the specified $message or message $head. Improves base, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup  <pre> -Option--Default
  types   undef
    </pre> </dd>
</dl> <dl> 
<dt>types =&gt; ARRAY-OF-NAMES</dt> 
<dd>Only the specified types will be tried. If the ARRAY is empty, an empty list is returned. Without this option, all sets are returned.</dd>
</dl> 
<dl> 
<dt>$any-&gt;<b>habeasSweFieldsCorrect</b>( [$message|$head] )</dt> 
<dd>Returns a &quot;true&quot; value if the $message or $head contains &quot;Habeas-SWE&quot; fields which are correct. Without argument, this is used as instance method on an existing Spam-Group. <p>» example: checking Habeas-SWE fields</p>  <pre>  if(Mail::Message::Head::SpamGroup-&gt;habeasSweFieldsCorrect($message))
  {   $message-&gt;label(spam =&gt; 0);
  }
  my $sg = $message-&gt;head-&gt;spamGroups('Habeas-SWE');
  if($sg-&gt;habeasSweFieldsCorrect) { ... };
  use List::Util 'first';
  if(first {$_-&gt;habeasSweFieldsCorrect} $head-&gt;spamGroups)
  {   ...
  }
    </pre> </dd> 
<dt>$any-&gt;<b>implementedTypes</b>()</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$any-&gt;<b>isSpamGroupFieldName</b>($name)</dt> 
 
<dt>$any-&gt;<b>knownFighters</b>()</dt> 
<dd>Returns an unsorted list of all names representing pre-defined spam-fighter software. You can ask details about them, and register more fighters with the <b>fighter()</b> method.</dd> 
<dt>$class-&gt;<b>new</b>($fields, %options)</dt> 
<dd>Construct an object which maintains one set of fields which were added by spam fighting software. Improves base, see &quot;Constructors&quot; in Mail::Message::Head::FieldGroup  <pre> -Option  --Defined in                     --Default
  head      Mail::Message::Head::FieldGroup  undef
  software  Mail::Message::Head::FieldGroup  undef
  type      Mail::Message::Head::FieldGroup  undef
  version   Mail::Message::Head::FieldGroup  undef
    </pre> </dd>
</dl> <dl> 
<dt>head =&gt; $head</dt> 
 
<dt>software =&gt; STRING</dt> 
 
<dt>type =&gt; STRING</dt> 
 
<dt>version =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>spamDetected</b>( [BOOLEAN] )</dt> 
<dd>Returns (after setting) whether this group of spam headers thinks that this is spam. See <b>Mail::Message::Head::Complete::spamDetected()</b>. <p>» example:</p>  <pre>  die if $head-&gt;spamDetected;
  foreach my $sg ($head-&gt;spamGroups)
  {   print $sg-&gt;type.&quot; found spam\n&quot; if $sg-&gt;spamDetected;
  }
    </pre> </dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Head::FieldGroup.</p> <h3>The header</h3>
<p>Extends &quot;The header&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>( &lt;$field, $value&gt; | $object )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>addFields</b>( [$fieldnames] )</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>attach</b>($head)</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>delete</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>fieldNames</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>fields</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>head</b>()</dt> 
<dd>Inherited, see &quot;The header&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Access to the header</h3>
<p>Extends &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>software</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>version</b>()</dt> 
<dd>Inherited, see &quot;Access to the header&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Internals</h3>
<p>Extends &quot;Internals&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>collectFields</b>( [$name] )</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>detected</b>($type, $software, $version)</dt> 
<dd>Inherited, see &quot;Internals&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>details</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Message::Head::FieldGroup</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>print</b>( [$fh] )</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Message::Head::FieldGroup</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Head::FieldGroup.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
