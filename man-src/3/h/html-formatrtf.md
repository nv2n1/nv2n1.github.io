---
title: "HTML::FormatRTF(3)"
name: "html-formatrtf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formatrtf/"
description: "HTML::FormatRTF – Format HTML as RTF"
---

<p>HTML::FormatRTF – Format HTML as RTF</p> <h2>VERSION</h2>
<p>version 2.16</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::FormatRTF;
  my $out_file = "test.rtf";
  open(RTF, "&gt;$out_file")
   or die "Can't write-open $out_file: $!\nAborting";
  print RTF HTML::FormatRTF-&gt;format_file(
    'test.html',
      'fontname_headings' =&gt; "Verdana",
  );
  close(RTF);</code></pre><h2>DESCRIPTION</h2>
<p>HTML::FormatRTF is a class for objects that you use to convert HTML to RTF. There is currently no proper support for tables or forms.</p>
<p>This is a subclass of HTML::Formatter, whose documentation you should consult for more information on underlying methods such as &quot;new&quot;, &quot;format&quot;, &quot;format_file&quot; etc</p>
<p>You can specify any of the following parameters in the call to &quot;new&quot;, &quot;format_file&quot;, or &quot;format_string&quot;:</p>
<dl> 
<dt>lm</dt> 
<dd>Amount of <i>extra</i> indenting to apply to the left margin, in twips (<i>tw</i>ent<i>i</i>eths of a <i>p</i>oint). Default is 0. <p>So if you wanted the left margin to be an additional half inch larger, you'd set &quot;lm =&gt; 720&quot; (since there's 1440 twips in an inch). If you wanted it to be about 1.5cm larger, you'd set &quot;lw =&gt; 850&quot; (since there's about 567 twips in a centimeter).</p> </dd> 
<dt>rm</dt> 
<dd>Amount of <i>extra</i> indenting to apply to the left margin, in twips (<i>tw</i>ent<i>i</i>eths of a <i>p</i>oint). Default is 0.</dd> 
<dt>normal_halfpoint_size</dt> 
<dd>This is the size of normal text in the document, in <i>half</i>-points. The default value is 22, meaning that normal text is in 11 point.</dd> 
<dt>header_halfpoint_size</dt> 
<dd>This is the size of text used in the document's page-header, in <i>half</i>-points. The default value is 17, meaning that normal text is in 7.5 point. Currently, the header consists just of &quot;p. <i>pagenumber</i>&quot; in the upper-right-hand corner, and cannot be disabled.</dd> 
<dt>head1_halfpoint_size ... head6_halfpoint_size</dt> 
<dd>These control the font size of each heading level, in half-twips. For example, the default for head3_halfpoint_size is 25, meaning that HTML &quot;&lt;h3&gt;...&lt;/h3&gt;&quot; text will be in 12.5 point text (in addition to being underlined and in the heading font).</dd> 
<dt>codeblock_halfpoint_size</dt> 
<dd>This controls the font size (in half-points) of the text used for &quot;&lt;pre&gt;...&lt;/pre&gt;&quot; text. By default, it is 18, meaning 9 point.</dd> 
<dt>fontname_body</dt> 
<dd>This option controls what font is to be used for the body of the text -- that is, everything other than heading text and text in pre/code/tt elements. The default value is currently &quot;Times&quot;. Other handy values I can suggest using are &quot;Georgia&quot; or &quot;Bookman Old Style&quot;.</dd> 
<dt>fontname_code</dt> 
<dd>This option controls what font is to be used for text in pre/code/tt elements. The default value is currently &quot;Courier New&quot;.</dd> 
<dt>fontname_headings</dt> 
<dd>This option controls what font name is to be used for headings. You can use the same font as fontname_body, but I prefer a sans-serif font, so the default value is currently &quot;Arial&quot;. Also consider &quot;Tahoma&quot; and &quot;Verdana&quot;.</dd> 
<dt>document_language</dt> 
<dd>This option controls what Microsoft language number will be specified as the language for this document. The current default value is 1033, for US English. Consult an RTF reference for other language numbers.</dd> 
<dt>hr_width</dt> 
<dd>This option controls how many underline characters will be used for rendering a &quot;&lt;hr&gt;&quot; tag. Its default value is currently 50. You can usually leave this alone, but under some circumstances you might want to use a smaller or larger number.</dd> 
<dt>no_prolog</dt> 
<dd>If this option is set to a true value, HTML::FormatRTF will make a point of <i>not</i> emitting the RTF prolog before the document. By default, this is off, meaning that HTML::FormatRTF <i>will</i> emit the prolog. This option is of interest only to advanced users.</dd> 
<dt>no_trailer</dt> 
<dd>If this option is set to a true value, HTML::FormatRTF will make a point of <i>not</i> emitting the RTF trailer at the end of the document. By default, this is off, meaning that HTML::FormatRTF <i>will</i> emit the bit of RTF that ends the document. This option is of interest only to advanced users.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::Formatter, RTF::Writer</p> <h2>AUTHORS</h2>
<ul> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>Sean M Burke &lt;sburke@cpan.org&gt;</li> <li>Gisle Aas &lt;gisle@ActiveState.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2016 by Nigel Metheringham, 2002-2005 Sean M Burke, 1999-2002 Gisle Aas.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
