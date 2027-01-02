---
title: "Mail::Message::Convert::Html(3)"
name: "mail-message-convert-html"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-message-convert-html/"
description: "Mail::Message::Convert::Html – Format messages in HTML"
---

<p>Mail::Message::Convert::Html – Format messages in HTML</p> <h2>INHERITANCE</h2>
<pre> Mail::Message::Convert::Html
   is a Mail::Message::Convert
   is a Mail::Reporter
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Mail::Message::Convert::Html;
  my $Html = Mail::Message::Convert::Html-&gt;new;
  print $html-&gt;fieldToHtml($head);
  print $html-&gt;headToHtmlHead($head);
  print $html-&gt;headToHtmlTable($head);
  print $html-&gt;textToHtml($text);</code></pre><h2>DESCRIPTION</h2>
<p>The package contains various translators which handle HTML or XHTML without the help of external modules. There are more HTML related modules, which do require extra packages to be installed.</p>
<p>Extends &quot;DESCRIPTION&quot; in Mail::Message::Convert.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Mail::Message::Convert.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Mail::Reporter  <pre> -Option     --Defined in            --Default
  fields       Mail::Message::Convert  &lt;see description&gt;
  head_mailto                          true
  produce                              HTML
    </pre> </dd>
</dl> <dl> 
<dt>fields =&gt; $name|$regex|\@names|\@regexes</dt> 
 
<dt>head_mailto =&gt; BOOLEAN</dt> 
<dd>Whether to replace e-mail addresses in some header lines with links.</dd> 
<dt>produce =&gt; 'HTML'|'XHTML'</dt> 
<dd>Produce HTML or XHTML output. The output is slightly different, even html browsers will usually accept the XHTML data.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Mail::Message::Convert.</p> <h3>Converting</h3>
<p>Extends &quot;Converting&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>fieldContentsToHtml</b>( $field, [$subject] )</dt> 
<dd>Format one field from the header to HTML. When the header line usually contains e-mail addresses, the line is scanned and valid addresses are linked with an &quot;mailto:&quot; anchor. The $subject can be specified to be included in that link.</dd> 
<dt>$obj-&gt;<b>fieldToHtml</b>( $field, [$subject] )</dt> 
<dd>Reformat one header line field to HTML. The $field's name is printed in bold, followed by the formatted field content, which is produced by <b>fieldContentsToHtml()</b>.</dd> 
<dt>$obj-&gt;<b>headToHtmlHead</b>($head, $meta)</dt> 
<dd>Translate the selected header lines (fields) to an html page header. Each selected field will get its own meta line with the same name as the line. Furthermore, the &quot;Subject&quot; field will become the &quot;title&quot;, and &quot;From&quot; is used for the &quot;Author&quot;. <p>Besides, you can specify your own meta fields, which will overrule header fields. Empty fields will not be included. When a &quot;title&quot; is specified, this will become the html title, otherwise the &quot;Subject&quot; field is taken. In list context, the lines are separately, where in scalar context the whole text is returned as one.</p> <p>If you need to add lines to the head (for instance, http-equiv lines), then splice them before the last element in the returned list.</p> <p>» example:</p>  <pre>  my @head = $html-&gt;headToHtmlHead(
        $head,
        description =&gt; 'This is a message',
        generator   =&gt; 'Mail::Box',
  );
  splice @head, -1, 0, '&lt;meta http-equiv=...&gt;';
  print @head;
    </pre> </dd> 
<dt>$obj-&gt;<b>headToHtmlTable</b>( $head, [$table_params] )</dt> 
<dd>Produce a display of the <b>selectedFields()</b> of the header in a table shape. The optional $table_params are added as parameters to the produced TABLE tag. In list context, the separate lines are returned. In scalar context, everything is returned as one. <p>» example:</p>  <pre>  print $html-&gt;headToHtmlTable($head, 'width=&quot;50%&quot;');
    </pre> </dd> 
<dt>$obj-&gt;<b>selectedFields</b>($head)</dt> 
<dd>Inherited, see &quot;Converting&quot; in Mail::Message::Convert</dd> 
<dt>$obj-&gt;<b>textToHtml</b>($lines)</dt> 
<dd>Translate one or more $lines from text into HTML. Each line is taken one after the other, and only simple things are translated. &quot;textToHtml&quot; is able to convert large plain texts in a descent fashion. In scalar context, the resulting lines are returned as one.</dd>
</dl> <h3>Error handling</h3>
<p>Extends &quot;Error handling&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>AUTOLOAD</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd> 
<dt>$obj-&gt;<b>notImplemented</b>()</dt> 
<dd>Inherited, see &quot;Error handling&quot; in Mail::Reporter</dd>
</dl> <h3>Cleanup</h3>
<p>Extends &quot;Cleanup&quot; in Mail::Message::Convert.</p>
<dl> 
<dt>$obj-&gt;<b>DESTROY</b>()</dt> 
<dd>Inherited, see &quot;Cleanup&quot; in Mail::Reporter</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: class $package does not implement method $method.</dt> 
<dd>Fatal error: the specific $package (or one of its superclasses) does not implement this method where it should. This message means that some other related classes do implement this method however the class at hand does not. Probably you should investigate this and probably inform the author of the package. Cast by notImplemented()</dd> 
<dt>Error: produce XHTML or HTML, not $what.</dt> 
<dd>Cast by new()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Mail-Message version 4.05, built on April 10, 2026. Website: <i>http://perl.overmeer.net/mailbox/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2001-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
