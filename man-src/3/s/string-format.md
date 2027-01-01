---
title: "String::Format(3)"
name: "string-format"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-format/"
description: "String::Format – sprintf-like string formatting capabilities with arbitrary format definitions"
---

<p>String::Format – sprintf-like string formatting capabilities with arbitrary format definitions</p> <h2>ABSTRACT</h2>
<p>String::Format allows for sprintf-style formatting capabilities with arbitrary format definitions</p> <h2>SYNOPSIS</h2>
<pre><code>  use String::Format;
  my %fruit = (
        'a' =&gt; "apples",
        'b' =&gt; "bannanas",
        'g' =&gt; "grapefruits",
        'm' =&gt; "melons",
        'w' =&gt; "watermelons",
  );
  my $format = "I like %a, %b, and %g, but not %m or %w.";
  print stringf($format, %fruit);
  
  # prints:
  # I like apples, bannanas, and grapefruits, but not melons or watermelons.</code></pre><h2>DESCRIPTION</h2>
<p>String::Format lets you define arbitrary printf-like format sequences to be expanded. This module would be most useful in configuration files and reporting tools, where the results of a query need to be formatted in a particular way. It was inspired by mutt's index_format and related directives (see &lt;URL:http://www.mutt.org/doc/manual/manual-6.html#index_format&gt;).</p> <h2>FUNCTIONS</h2> <h3>stringf</h3>
<p>String::Format exports a single function called stringf. stringf takes two arguments: a format string (see FORMAT STRINGS, below) and a reference to a hash of name =&gt; value pairs. These name =&gt; value pairs are what will be expanded in the format string.</p> <h2>FORMAT STRINGS</h2>
<p>Format strings must match the following regular expression:</p>

<pre>  qr/
     (%             # leading '%'
      (-)?          # left-align, rather than right
      (\d*)?        # (optional) minimum field width
      (?:\.(\d*))?  # (optional) maximum field width
      ({.*?})?      # (optional) stuff inside
      (\S)          # actual format character
     )/x;
</pre>
<p>If the escape character specified does not exist in %args, then the original string is used. The alignment, minimum width, and maximum width options function identically to how they are defined in <b><a href="/docs/linux/man/3-sprintf/">sprintf</a></b>(3) (any variation is a bug, and should be reported).</p>
<p>Note that Perl's sprintf definition is a little more liberal than the above regex; the deviations were intentional, and all deal with numeric formatting (the #, 0, and + leaders were specifically left out).</p>
<p>The value attached to the key can be a scalar value or a subroutine reference; if it is a subroutine reference, then anything between the '{' and '}' ($5 in the above regex) will be passed as $_[0] to the subroutine reference. This allows for entries such as this:</p>

<pre>  %args = (
      d =&gt; sub { POSIX::strftime($_[0], localtime) }, 
  );
</pre>
<p>Which can be invoked with this format string:</p>

<pre>  &quot;It is %{%M:%S}d right now, on %{%A, %B %e}d.&quot;
</pre>
<p>And result in (for example):</p>

<pre>  It is 17:45 right now, on Monday, February 4.
</pre>
<p>Note that since the string is passed unmolested to the subroutine reference, and strftime would Do The Right Thing with this data, the above format string could be written as:</p>

<pre>  &quot;It is %{%M:%S right now, on %A, %B %e}d.&quot;
</pre>
<p>By default, the formats 'n', 't', and '%' are defined to be a newline, tab, and '%', respectively, if they are not already defined in the hashref of arguments that gets passed it. So we can add carriage returns simply:</p>

<pre>  &quot;It is %{%M:%S right now, on %A, %B %e}d.%n&quot;
</pre>
<p>Because of how the string is parsed, the normal &quot;\n&quot; and &quot;\t&quot; are turned into two characters each, and are not treated as a newline and tab. This is a bug.</p> <h2>FACTORY METHOD</h2>
<p>String::Format also supports a class method, named <b>stringfactory</b>, which will return reference to a &quot;primed&quot; subroutine. stringfatory should be passed a reference to a hash of value; the returned subroutine will use these values as the %args hash.</p>

<pre>  my $self = Some::Groovy::Package-&gt;new($$, $&lt;, $^T);
  my %formats = (
        'i' =&gt; sub { $self-&gt;id      },
        'd' =&gt; sub { $self-&gt;date    },
        's' =&gt; sub { $self-&gt;subject },
        'b' =&gt; sub { $self-&gt;body    },
  );
  my $index_format = String::Format-&gt;stringfactory(\%formats);
  print $index_format-&gt;($format1);
  print $index_format-&gt;($format2);
</pre>
<p>This subroutine reference can be assigned to a local symbol table entry, and called normally, of course:</p>

<pre>  *reformat = String::Format-&gt;stringfactory(\%formats);
  my $reformed = reformat($format_string);
</pre> <h2>LICENSE</h2>
<p>&quot;String::Format&quot; is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2.</p> <h2>AUTHOR</h2>
<p>darren chamberlain &lt;darren@cpan.org&gt;</p>
