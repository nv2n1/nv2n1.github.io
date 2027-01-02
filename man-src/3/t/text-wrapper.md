---
title: "Text::Wrapper(3)"
name: "text-wrapper"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-wrapper/"
description: "Text::Wrapper – Word wrap text by breaking long lines"
---

<p>Text::Wrapper – Word wrap text by breaking long lines</p> <h2>VERSION</h2>
<p>This document describes version 1.05 of Text::Wrapper, released January 18, 2014.</p> <h2>SYNOPSIS</h2>
<pre><code>    require Text::Wrapper;
    $wrapper = Text::Wrapper-&gt;new(columns =&gt; 60, body_start =&gt; '    ');
    print $wrapper-&gt;wrap($text);
    $wrapper-&gt;columns(70);</code></pre><h2>DESCRIPTION</h2>
<p>Text::Wrapper provides simple word wrapping. It breaks long lines, but does not alter spacing or remove existing line breaks. If you're looking for more sophisticated text formatting, try the Text::Format module.</p>
<p>Reasons to use Text::Wrapper instead of Text::Format:</p>
<ul> <li>Text::Wrapper is significantly smaller.</li> <li>It does not alter existing whitespace or combine short lines. It only breaks long lines.</li>
</ul>
<p>Again, if Text::Wrapper doesn't meet your needs, try Text::Format.</p> <h2>ATTRIBUTES</h2> <h3>body_start</h3>
<p>The text that begins the second and following lines of a paragraph. (Default '')</p> <h3>columns</h3>
<p>The number of columns to use. This includes any text in body_start or par_start. (Default 70)</p> <h3>par_start</h3>
<p>The text that begins the first line of each paragraph. (Default '')</p> <h3>wrap_after</h3>
<p>A line can wrap after any of the characters in this string. Setting this to the empty string means a line will wrap only at whitespace. (Default '-')</p> <h2>METHODS</h2> <h3>wrap</h3>
<pre>  $wrapper-&gt;wrap($text)
</pre>
<p>Returns a word wrapped copy of $text. The original is not altered.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Text::Wrapper requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>None.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Does not handle tabs (they're treated just like spaces).</p>
<p>All characters are treated as being the same width, including zero-width spaces and combining accents.</p>
<p>Does not break words that can't fit on one line.</p> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-Text-Wrapper AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=Text-Wrapper&gt;.</p>
<p>You can follow or contribute to Text-Wrapper's development at &lt;https://github.com/madsen/text-wrapper&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2014 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
