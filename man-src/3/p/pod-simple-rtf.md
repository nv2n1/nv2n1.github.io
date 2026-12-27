---
title: "Pod::Simple::RTF(3)"
name: "pod-simple-rtf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-rtf/"
description: "Pod::Simple::RTF – format Pod as RTF"
---

<p>Pod::Simple::RTF -- format Pod as RTF</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MPod::Simple::RTF -e \
   "exit Pod::Simple::RTF-&gt;filter(shift)-&gt;any_errata_seen" \
   thingy.pod &gt; thingy.rtf</code></pre><h2>DESCRIPTION</h2>
<p>This class is a formatter that takes Pod and renders it as RTF, good for viewing/printing in MSWord, WordPad/write.exe, TextEdit, etc.</p>
<p>This is a subclass of Pod::Simple and inherits all its methods.</p> <h2>FORMAT CONTROL ATTRIBUTES</h2>
<p>You can set these attributes on the parser object before you call &quot;parse_file&quot; (or a similar method) on it:</p>
<dl> 
<dt>$parser-&gt;head1_halfpoint_size( <i>halfpoint_integer</i> );</dt> 
 
<dt>$parser-&gt;head2_halfpoint_size( <i>halfpoint_integer</i> );</dt> 
 
<dt>$parser-&gt;head3_halfpoint_size( <i>halfpoint_integer</i> );</dt> 
 
<dt>$parser-&gt;head4_halfpoint_size( <i>halfpoint_integer</i> );</dt> 
<dd>These methods set the size (in half-points, like 52 for 26-point) that these heading levels will appear as.</dd> 
<dt>$parser-&gt;codeblock_halfpoint_size( <i>halfpoint_integer</i> );</dt> 
<dd>This method sets the size (in half-points, like 21 for 10.5-point) that codeblocks (&quot;verbatim sections&quot;) will appear as.</dd> 
<dt>$parser-&gt;header_halfpoint_size( <i>halfpoint_integer</i> );</dt> 
<dd>This method sets the size (in half-points, like 15 for 7.5-point) that the header on each page will appear in. The header is usually just &quot;<i>modulename</i> p. <i>pagenumber</i>&quot;.</dd> 
<dt>$parser-&gt;normal_halfpoint_size( <i>halfpoint_integer</i> );</dt> 
<dd>This method sets the size (in half-points, like 26 for 13-point) that normal paragraphic text will appear in.</dd> 
<dt>$parser-&gt;no_proofing_exemptions( <i>true_or_false</i> );</dt> 
<dd>Set this value to true if you don't want the formatter to try putting a hidden code on all Perl symbols (as best as it can notice them) that labels them as being not in English, and so not worth spellchecking.</dd> 
<dt>$parser-&gt;doc_lang( <i>microsoft_decimal_language_code</i> )</dt> 
<dd>This sets the language code to tag this document as being in. By default, it is currently the value of the environment variable &quot;RTFDEFLANG&quot;, or if that's not set, then the value 1033 (for US English). <p>Setting this appropriately is useful if you want to use the RTF to spellcheck, and/or if you want it to hyphenate right.</p> <p>Here are some notable values:</p>  <pre>  1033  US English
  2057  UK English
  3081  Australia English
  4105  Canada English
  1034  Spain Spanish
  2058  Mexico Spanish
  1031  Germany German
  1036  France French
  3084  Canada French
  1035  Finnish
  1044  Norwegian (Bokmal)
  2068  Norwegian (Nynorsk)
    </pre> </dd>
</dl>
<p>If you are particularly interested in customizing this module's output even more, see the source and/or write to me.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, RTF::Writer, RTF::Cookbook, RTF::Document, RTF::Generator</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
