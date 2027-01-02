---
title: "Getopt::Yath::Term(3)"
name: "getopt-yath-term"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getopt-yath-term/"
description: "Getopt::Yath::Term – Terminal utility methods"
---

<p>Getopt::Yath::Term – Terminal utility methods</p> <h2>DESCRIPTION</h2>
<p>Functions for manipulating text intended for the terminal.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Getopt::Yath::Term qw{
        USE_COLOR
        color
        fit_to_width
        term_size
    };</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$bool = <b>USE_COLOR()</b></dt> 
<dd>True if color can/should be used.</dd> 
<dt>$ansi_escape = color($color_name)</dt> 
<dd>Get the ANSI escape sequence for the specified color, or return an empty string if color cannot be used.</dd> 
<dt>$new_text = fit_to_width($join, $text, %params)</dt> 
<dd>Wrap text to fit nicely in the terminal. $join is the string used to join words (typically &quot; &quot;). $text is a string (split on whitespace) or an arrayref of parts. Supported params:</dd>
</dl> <dl> 
<dt>prefix =&gt; $string</dt> 
<dd>A string to prepend to each output line (e.g., &quot; &quot; for indentation).</dd> 
<dt>width =&gt; $columns</dt> 
<dd>Target width in columns. Defaults to the terminal width minus 20, with a minimum of 80.</dd>
</dl> 
<dl> 
<dt>$cols = <b>term_size()</b></dt> 
<dd>Get the width of the terminal in columns.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Getopt-Yath can be found at &lt;http://github.com/Test-More/Getopt-Yath/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
