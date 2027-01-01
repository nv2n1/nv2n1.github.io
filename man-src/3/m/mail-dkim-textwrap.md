---
title: "Mail::DKIM::TextWrap(3)"
name: "mail-dkim-textwrap"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-dkim-textwrap/"
description: "Mail::DKIM::TextWrap – text wrapping module written for use with DKIM"
---

<p>Mail::DKIM::TextWrap – text wrapping module written for use with DKIM</p> <h2>VERSION</h2>
<p>version 1.20230212</p> <h2>DESCRIPTION</h2>
<p>This is a general-purpose text-wrapping module that I wrote because I had some specific needs with Mail::DKIM that none of the contemporary text-wrapping modules offered.</p>
<p>Specifically, it offers the ability to change wrapping options in the middle of a paragraph. For instance, with a DKIM signature:</p>

<pre>  DKIM-Signature: a=rsa; c=simple; h=first:second:third:fourth;
          b=Xr2mo2wmb1LZBwmEJElIPezal7wQQkRQ8WZtxpofkNmXTjXf8y2f0
</pre>
<p>the line-breaks can be inserted next to any of the colons of the h= tag, or any character of the b= tag. The way I implemented this was to serialize the signature one element at a time, changing the text-wrapping options at the start and end of each tag.</p> <h2>SYNOPSIS (FOR MAIL::DKIM USERS)</h2>
<pre>  use Mail::DKIM::TextWrap;
</pre>
<p>Just add the above line to any program that uses Mail::DKIM::Signer and your signatures will automatically be wrapped to 72 characters.</p> <h2>SYNOPSIS (FOR OTHER USERS)</h2>
<pre>  my $output = &quot;&quot;;
  my $tw = Mail::DKIM::TextWrap-&gt;new(
                  Margin =&gt; 10,
                  Output =&gt; \$output,
              );
  $tw-&gt;add(&quot;Mary had a little lamb, whose fleece was white as snow.\n&quot;);
  $tw-&gt;finish;
  print $output;
</pre> <h2>TEXT WRAPPING OPTIONS</h2>
<p>Text wrapping options can be specified when calling <b>new()</b>, or by simply changing the property as needed. For example, to change the number of characters allowed per line:</p>

<pre>  $tw-&gt;{Margin} = 20;
</pre>
<dl> 
<dt>Break</dt> 
<dd>a regular expression matching characters where a line break can be inserted. Line breaks are inserted AFTER a matching substring. The default is &quot;/\s/&quot;.</dd> 
<dt>BreakBefore</dt> 
<dd>a regular expression matching characters where a line break can be inserted. Line breaks are inserted BEFORE a matching substring. Usually, you want to use Break, rather than BreakBefore. The default is &quot;undef&quot;.</dd> 
<dt>Margin</dt> 
<dd>specifies how many characters to allow per line. The default is 72. If no place to line-break is found on a line, the line will extend beyond this margin.</dd> 
<dt>Separator</dt> 
<dd>the text to insert when a linebreak is needed. The default is &quot;\n&quot;. If you want to set a following-line indent (e.g. all lines but the first begin with four spaces), use something like &quot;\n &quot;.</dd> 
<dt>Swallow</dt> 
<dd>a regular expression matching characters that can be omitted when a line break occurs. For example, if you insert a line break between two words, then you are replacing a &quot;space&quot; with the line break, so you are omitting the space. On the other hand, if you insert a line break between two parts of a hyphenated word, then you are breaking at the hyphen, but you still want to display the hyphen. The default is &quot;/\s/&quot;.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3><b>new()</b> - create a new text-wrapping object</h3>
<pre>  my $tw = Mail::DKIM::TextWrap-&gt;new(
                      Output =&gt; \$output,
                      %wrapping_options,
                  );
</pre>
<p>The text-wrapping object encapsulates the current options and the current state of the text stream. In addition to specifying text wrapping options as described in the section above, the following options are recognized:</p>
<dl> 
<dt>Output</dt> 
<dd>a scalar reference, or a glob reference, to specify where the &quot;wrapped&quot; text gets output to. If not specified, the default of STDOUT is used.</dd>
</dl> <h2>METHODS</h2> <h3><b>add()</b> - process some text that can be wrapped</h3>
<pre>  $tw-&gt;add(&quot;Mary had a little lamb.\n&quot;);
</pre>
<p>You can <b>add()</b> all the text at once, or <b>add()</b> the text in parts by calling <b>add()</b> multiple times.</p> <h3><b>finish()</b> - call when no more text is to be added</h3>
<pre>  $tw-&gt;finish;
</pre>
<p>Call this when finished adding text, so that any remaining text in TextWrap's buffers will be output.</p> <h3><b>flush()</b> - output the current partial word, if any</h3>
<pre>  $tw-&gt;flush;
</pre>
<p>Call this whenever changing TextWrap's parameters in the middle of a string of words. It explicitly allows a line-break at the current position in the string, regardless of whether it matches the current break pattern.</p> <h2>AUTHORS</h2>
<ul> <li>Jason Long &lt;jason@long.name&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Bron Gondwana &lt;brong@fastmailteam.com&gt; (ARC)</li>
</ul> <h2>THANKS</h2>
<p>Work on ensuring that this module passes the ARC test suite was generously sponsored by Valimail (https://www.valimail.com/)</p> <h2>COPYRIGHT AND LICENSE</h2>
<ul> <li>Copyright (C) 2013 by Messiah College</li> <li>Copyright (C) 2010 by Jason Long</li> <li>Copyright (C) 2017 by Standcore LLC</li> <li>Copyright (C) 2020 by FastMail Pty Ltd</li>
</ul>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.6 or, at your option, any later version of Perl 5 you may have available.</p>
