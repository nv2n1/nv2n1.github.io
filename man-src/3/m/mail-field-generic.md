---
title: "Mail::Field::Generic(3)"
name: "mail-field-generic"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-field-generic/"
description: "Mail::Field::Generic – implementation for inspecific fields"
---

<p>Mail::Field::Generic – implementation for inspecific fields</p> <h2>INHERITANCE</h2>
<pre> Mail::Field::Generic
   is a Mail::Field
</pre> <h2>SYNOPSIS</h2>
<pre><code> use Mail::Field;
 my $field = Mail::Field-&gt;new('Subject', 'some subject text');
 my $field = Mail::Field-&gt;new(subject =&gt; 'some subject text');</code></pre><h2>DESCRIPTION</h2>
<p>A generic implementation for header fields without own implementation. This is fine for fields like &quot;Subject&quot;, &quot;X-Mailer&quot;, etc., where the field holds only a string of no particular importance/format.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Field.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Field.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Field.</p>
<dl> 
<dt>Mail::Field::Generic-&gt;<b>combine</b>($fields)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Field</dd> 
<dt>Mail::Field::Generic-&gt;<b>extract</b>( $tag, $head [, $index ] )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Field</dd> 
<dt>Mail::Field::Generic-&gt;<b>new</b>( $tag [, STRING | %options] )</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Field</dd>
</dl> <h3>&quot;Fake&quot; constructors</h3>
<p>Extends &quot;&quot;Fake&quot; constructors&quot; in Mail::Field.</p>
<dl> 
<dt>$obj-&gt;<b>create</b>(%options)</dt> 
<dd> <pre> -Option--Default
  Text    ''
    </pre> </dd>
</dl> <dl> 
<dt>Text =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>parse</b>( [STRING] )</dt> 
<dd>Set the new text, which is empty when no STRING is provided.</dd>
</dl> <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in Mail::Field.</p>
<dl> 
<dt>$obj-&gt;<b>set</b>(%options)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Mail::Field</dd> 
<dt>$obj-&gt;<b>stringify</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Mail::Field</dd> 
<dt>$obj-&gt;<b>tag</b>()</dt> 
 
<dt>Mail::Field::Generic-&gt;<b>tag</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Mail::Field</dd>
</dl> <h3>Smart accessors</h3>
<p>Extends &quot;Smart accessors&quot; in Mail::Field.</p>
<dl> 
<dt>$obj-&gt;<b>text</b>( [STRING] )</dt> 
<dd>Inherited, see &quot;Smart accessors&quot; in Mail::Field</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Mail::Field.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Undefined subroutine &lt;method&gt; called</dt> 
<dd>Mail::Field objects use autoloading to compile new functionality. Apparently, the method called is not implemented for the specific class of the field object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
