---
title: "Mail::Box::Parser::Lines(3)"
name: "mail-box-parser-lines"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-box-parser-lines/"
description: "Mail::Box::Parser::Lines – reading messages from file using Perl"
---

<p>Mail::Box::Parser::Lines – reading messages from file using Perl</p> <h2>INHERITANCE</h2>
<pre> Mail::Box::Parser::Lines
   is a Mail::Box::Parser
   is a Mail::Reporter
</pre>  <h2>DESCRIPTION</h2>
<p>This &quot;Mail::Box::Parser::Lines&quot; implements parsing of messages in Perl, with an ARRAY as source.</p>
<p><b>Hint:</b> Useful when the message is already in memory. When you plan to use this yourself, you probably need to use Mail::Message::Construct::Read.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Box::Parser.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Box::Parser.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;METHODS&quot; in Mail::Box::Parser  <pre> -Option           --Defined in       --Default
  fix_header_errors  Mail::Box::Parser  false
  lines                                 &lt;required&gt;
  source                                &lt;required&gt;
  trusted            Mail::Box::Parser  false
    </pre> </dd>
</dl> <dl> 
<dt>fix_header_errors =&gt; BOOLEAN</dt> 
 
<dt>lines =&gt; \@lines</dt> 
 
<dt>source =&gt; $name</dt> 
 
<dt>trusted =&gt; BOOLEAN</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$any-&gt;<b>defaultParserType</b>( [$class] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>fixHeaderErrors</b>( [BOOLEAN] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>lines</b>()</dt> 
<dd>Returns an ARRAY with the remaining lines.</dd> 
<dt>$obj-&gt;<b>source</b>()</dt> 
<dd>The name of the source.</dd> 
<dt>$obj-&gt;<b>trusted</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Mail::Box::Parser</dd>
</dl> <h3>Parsing</h3>
<p>Extends &quot;Parsing&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$obj-&gt;<b>bodyAsFile</b>( $fh [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>bodyAsList</b>( [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>bodyAsString</b>( [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>bodyDelayed</b>( [$chars, [$lines]] )</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>lineSeparator</b>()</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>readHeader</b>()</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd> 
<dt>$obj-&gt;<b>stop</b>()</dt> 
<dd>Inherited, see &quot;Parsing&quot; in Mail::Box::Parser</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Box::Parser.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: parser $type does not extend $pkg.</dt> 
<dd>Cast by defaultParserType()</dd> 
<dt>Warning: unexpected end of header in $source:\n $line</dt> 
<dd>Cast by readHeader()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
