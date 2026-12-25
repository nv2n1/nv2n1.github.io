---
title: "Text::Iconv(3)"
name: "text-iconv"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-iconv/"
description: "Text::Iconv – Perl interface to iconv() codeset conversion function"
---

<p>Text::Iconv – Perl interface to iconv() codeset conversion function</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Iconv;
  $converter = Text::Iconv-&gt;new("fromcode", "tocode");
  $converted = $converter-&gt;convert("Text to convert");</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Text::Iconv</b> module provides a Perl interface to the <b>iconv()</b> function as defined by the Single UNIX Specification.</p>
<p>The <b>convert()</b> method converts the encoding of characters in the input string from the <i>fromcode</i> codeset to the <i>tocode</i> codeset, and returns the result.</p>
<p>Settings of <i>fromcode</i> and <i>tocode</i> and their permitted combinations are implementation-dependent. Valid values are specified in the system documentation; the <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1) utility should also provide a <b>-l</b> option that lists all supported codesets.</p> <h3>Utility methods</h3>
<p><b>Text::Iconv</b> objects also provide the following methods:</p>
<p><b>retval()</b> returns the return value of the underlying <b>iconv()</b> function for the last conversion; according to the Single UNIX Specification, this value indicates &quot;the number of non-identical conversions performed.&quot; Note, however, that iconv implementations vary widely in the interpretation of this specification.</p>
<p>This method can be called after calling <b>convert()</b>, e.g.:</p>

<pre>  $result = $converter-&gt;convert(&quot;lorem ipsum dolor sit amet&quot;);
  $retval = $converter-&gt;retval;
</pre>
<p>When called before the first call to <b>convert()</b>, or if an error occured during the conversion, <b>retval()</b> returns <b>undef</b>.</p>
<p><b>get_attr()</b>: This method is only available with GNU libiconv, otherwise it throws an exception. The <b>get_attr()</b> method allows you to query various attributes which influence the behavior of <b>convert()</b>. The currently supported attributes are <i>trivialp</i>, <i>transliterate</i>, and <i>discard_ilseq</i>, e.g.:</p>

<pre>  $state = $converter-&gt;get_attr(&quot;transliterate&quot;);
</pre>
<p>See <b>iconvctl</b>(3) for details. To ensure portability to other iconv implementations you should first check for the availability of this method using <b>eval {}</b>, e.g.:</p>

<pre>    eval { $conv-&gt;get_attr(&quot;trivialp&quot;) };
    if ($@)
    {
      # get_attr() is not available
    }
    else
    {
      # get_attr() is available
    }
</pre>
<p>This method should be considered experimental.</p>
<p><b>set_attr()</b>: This method is only available with GNU libiconv, otherwise it throws an exception. The <b>set_attr()</b> method allows you to set various attributes which influence the behavior of <b>convert()</b>. The currently supported attributes are <i>transliterate</i> and <i>discard_ilseq</i>, e.g.:</p>

<pre>  $state = $converter-&gt;set_attr(&quot;transliterate&quot;);
</pre>
<p>See <b>iconvctl</b>(3) for details. To ensure portability to other iconv implementations you should first check for the availability of this method using <b>eval {}</b>, cf. the description of <b>set_attr()</b> above.</p>
<p>This method should be considered experimental.</p> <h2>ERRORS</h2>
<p>If the conversion can't be initialized an exception is raised (using <b>croak()</b>).</p> <h3>Handling of conversion errors</h3>
<p><i>Text::Iconv</i> provides a class attribute <b>raise_error</b> and a corresponding class method for setting and getting its value. The handling of errors during conversion depends on the setting of this attribute. If <b>raise_error</b> is set to a true value, an exception is raised; otherwise, the <b>convert()</b> method only returns <b>undef</b>. By default <b>raise_error</b> is false. Example usage:</p>

<pre>  Text::Iconv-&gt;raise_error(1);     # Conversion errors raise exceptions
  Text::Iconv-&gt;raise_error(0);     # Conversion errors return undef
  $a = Text::Iconv-&gt;raise_error(); # Get current setting
</pre> <h3>Per-object handling of conversion errors</h3>
<p>As an experimental feature, <i>Text::Iconv</i> also provides an instance attribute <b>raise_error</b> and a corresponding method for setting and getting its value. If <b>raise_error</b> is <b>undef</b>, the class-wide settings apply. If <b>raise_error</b> is 1 or 0 (true or false), the object settings override the class-wide settings.</p>
<p>Consult <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3) for details on errors that might occur.</p> <h3>Conversion of <b>undef</b></h3>
<p>Converting <b>undef</b>, e.g.,</p>

<pre>  $converted = $converter-&gt;convert(undef);
</pre>
<p>always returns <b>undef</b>. This is not considered an error.</p> <h2>NOTES</h2>
<p>The supported codesets, their names, the supported conversions, and the quality of the conversions are all system-dependent.</p> <h2>AUTHOR</h2>
<p>Michael Piotrowski &lt;mxp@dynalabs.de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), <b><a href="/docs/linux/man/3-iconv/">iconv</a></b>(3)</p>
