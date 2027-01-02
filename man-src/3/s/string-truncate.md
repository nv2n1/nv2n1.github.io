---
title: "String::Truncate(3)"
name: "string-truncate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-string-truncate/"
description: "String::Truncate – a module for when strings are too long to be displayed in..."
---

<p>String::Truncate – a module for when strings are too long to be displayed in...</p> <h2>VERSION</h2>
<p>version 1.100603</p> <h2>SYNOPSIS</h2>
<p>This module handles the simple but common problem of long strings and finite terminal width. It can convert:</p><pre><code> "this is your brain" -&gt; "this is your ..."
                      or "...is your brain"
                      or "this is... brain"
                      or "... is your b..."</code></pre><p>It's simple:</p><pre><code> use String::Truncate qw(elide);
 my $brain = "this is your brain";
 elide($brain, 16); # first option
 elide($brain, 16, { truncate =&gt; 'left' });   # second option
 elide($brain, 16, { truncate =&gt; 'middle' }); # third option
 elide($brain, 16, { truncate =&gt; 'ends' });   # fourth option
 String::Trunc::trunc($brain, 16); # =&gt; "this is your bra"</code></pre><h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>FUNCTIONS</h2> <h3>elide</h3>
<pre>  elide($string, $length, \%arg)
</pre>
<p>This function returns the string, if it is less than or equal to $length characters long. If it is longer, it truncates the string and marks the elision.</p>
<p>Valid arguments are:</p>

<pre> truncate - elide at left, right, middle, or ends? (default: right)
 marker   - how to mark the elision (default: ...)
 at_space - if true, strings will be broken at whitespace if possible
</pre> <h3>trunc</h3>
<pre>  trunc($string, $length, \%arg)
</pre>
<p>This acts just like &quot;elide&quot;, but assumes an empty marker, so it actually truncates the string normally.</p> <h2>IMPORTING</h2>
<p>String::Truncate exports both &quot;elide&quot; and &quot;trunc&quot;, and also supports the Exporter-style &quot;:all&quot; tag.</p>

<pre>  use String::Truncate ();        # export nothing
  use String::Truncate qw(elide); # export just elide()
  use String::Truncate qw(:all);  # export both elide() and trunc()
  use String::Truncate qw(-all);  # export both elide() and trunc()
</pre>
<p>When exporting, you may also supply default values:</p>

<pre>  use String::Truncate -all =&gt; defaults =&gt; { length =&gt; 10, marker =&gt; '--' };
  # or
  use String::Truncate -all =&gt; { length =&gt; 10, marker =&gt; '--' };
</pre>
<p>These values affect only the imported version of the functions. You may pass arguments as usual to override them, and you may call the subroutine by its fully-qualified name to get the standard behavior.</p> <h2>BUILDING CODEREFS</h2>
<p>The imported builds and installs lexical closures (code references) that merge in given values to the defaults. You can build your own closures without importing them into your namespace. To do this, use the &quot;elide_with_defaults&quot; and &quot;trunc_with_defaults&quot; routines.</p> <h3>elide_with_defaults</h3>
<pre>  my $elider = String::Truncate::elide_with_defaults(\%arg);
</pre>
<p>This routine, never exported, builds a coderef which behaves like &quot;elide&quot;, but uses default values when needed. All the valid arguments to &quot;elide&quot; are valid here, as well as &quot;length&quot;.</p> <h3>trunc_with_defaults</h3>
<p>This routine behaves exactly like elide_with_defaults, with one obvious exception: it returns code that works like &quot;trunc&quot; rather than &quot;elide&quot;. If a &quot;marker&quot; argument is passed, it is ignored.</p> <h2>SEE ALSO</h2>
<p>Text::Truncate does a very similar thing. So does Text::Elide.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=String-Truncate&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Ian Langworth gave me some good advice about naming things. (Also some bad jokes. Nobody wants String::ETOOLONG, Ian.) Hans Dieter Pearcey suggested allowing defaults just in time for a long bus ride, and I was rescued from boredom by that suggestion</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Ricardo SIGNES &lt;rjbs@codesimply.com&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
