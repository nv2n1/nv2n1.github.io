---
title: "Text::Template::Preprocess(3)"
name: "text-template-preprocess"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-template-preprocess/"
description: "Text::Template::Preprocess – Expand template text with embedded Perl"
---

<p>Text::Template::Preprocess – Expand template text with embedded Perl</p> <h2>VERSION</h2>
<p>version 1.61</p> <h2>SYNOPSIS</h2>
<pre><code> use Text::Template::Preprocess;
 my $t = Text::Template::Preprocess-&gt;new(...);  # identical to Text::Template
 # Fill in template, but preprocess each code fragment with pp().
 my $result = $t-&gt;fill_in(..., PREPROCESSOR =&gt; \&amp;pp);
 my $old_pp = $t-&gt;preprocessor(\&amp;new_pp);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Text::Template::Preprocess&quot; provides a new &quot;PREPROCESSOR&quot; option to &quot;fill_in&quot;. If the &quot;PREPROCESSOR&quot; option is supplied, it must be a reference to a preprocessor subroutine. When filling out a template, &quot;Text::Template::Preprocessor&quot; will use this subroutine to preprocess the program fragment prior to evaluating the code.</p>
<p>The preprocessor subroutine will be called repeatedly, once for each program fragment. The program fragment will be in $_. The subroutine should modify the contents of $_ and return. &quot;Text::Template::Preprocess&quot; will then execute contents of $_ and insert the result into the appropriate part of the template.</p>
<p>&quot;Text::Template::Preprocess&quot; objects also support a utility method, &quot;preprocessor()&quot;, which sets a new preprocessor for the object. This preprocessor is used for all subsequent calls to &quot;fill_in&quot; except where overridden by an explicit &quot;PREPROCESSOR&quot; option. &quot;preprocessor()&quot; returns the previous default preprocessor function, or undefined if there wasn't one. When invoked with no arguments, &quot;preprocessor()&quot; returns the object's current default preprocessor function without changing it.</p>
<p>In all other respects, &quot;Text::Template::Preprocess&quot; is identical to &quot;Text::Template&quot;.</p> <h2>WHY?</h2>
<p>One possible purpose: If your files contain a lot of JavaScript, like this:</p>

<pre>        Plain text here...
        { perl code }
        &lt;script language=JavaScript&gt;
              if (br== &quot;n3&quot;) { 
                  // etc.
              }
        &lt;/script&gt;
        { more perl code }
        More plain text...
</pre>
<p>You don't want &quot;Text::Template&quot; to confuse the curly braces in the JavaScript program with executable Perl code. One strategy:</p>

<pre>        sub quote_scripts {
          s(&lt;script(.*?)&lt;/script&gt;)(q{$1})gsi;
        }
</pre>
<p>Then use &quot;PREPROCESSOR =&gt; \&amp;quote_scripts&quot;. This will transform</p> <h2>SEE ALSO</h2>
<p>Text::Template</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;https://https://github.com/mschout/perl-text-template&gt; and may be cloned from &lt;git://https://github.com/mschout/perl-text-template.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/mschout/perl-text-template/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Mark Jason Dominus, Plover Systems</p>
<p>Please send questions and other remarks about this software to &quot;mjd-perl-template+@plover.com&quot;</p>
<p>You can join a very low-volume (&lt;10 messages per year) mailing list for announcements about this package. Send an empty note to &quot;mjd-perl-template-request@plover.com&quot; to join.</p>
<p>For updates, visit &quot;http://www.plover.com/~mjd/perl/Template/&quot;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Mark Jason Dominus &lt;mjd@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
