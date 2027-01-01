---
title: "Term::Size(3)"
name: "term-size"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-size/"
description: "Term::Size – Retrieve terminal size on Unix"
---

<p>Term::Size – Retrieve terminal size on Unix</p> <h2>SYNOPSIS</h2>
<pre><code>    use Term::Size;
    ($columns, $rows) = Term::Size::chars *STDOUT{IO};
    ($x, $y) = Term::Size::pixels;</code></pre><h2>DESCRIPTION</h2>
<p>Term::Size is a Perl module which provides a straightforward way to retrieve the terminal size.</p>
<p>Both functions take an optional filehandle argument, which defaults to *STDIN{IO}. They both return a list of two values, which are the current width and height, respectively, of the terminal associated with the specified filehandle.</p>
<p>&quot;Term::Size::chars&quot; returns the size in units of characters, whereas &quot;Term::Size::pixels&quot; uses units of pixels.</p>
<p>In a scalar context, both functions return the first element of the list, that is, the terminal width.</p>
<p>The functions may be imported.</p>
<p>If you need to pass a filehandle to either of the Term::Size functions, beware that the *STDOUT{IO} syntax is only supported in Perl 5.004 and later. If you have an earlier version of Perl, or are interested in backwards compatibility, use *STDOUT instead.</p> <h2>EXAMPLES</h2>
<p>1. Refuse to run in a too narrow window.</p>

<pre>    use Term::Size;
    die &quot;Need 80 column screen&quot; if Term::Size::chars *STDOUT{IO} &lt; 80;
</pre>
<p>2. Track window size changes.</p>

<pre>    use Term::Size 'chars';
    my $changed = 1;
    while (1) {
            local $SIG{'WINCH'} = sub { $changed = 1 };
            if ($changed) {
                    ($cols, $rows) = chars;
                    # Redraw, or whatever.
                    $changed = 0;
            }
    }
</pre> <h2>RETURN VALUES</h2>
<p>If there is an error, both functions return &quot;undef&quot; in scalar context, or an empty list in list context.</p>
<p>If the terminal size information is not available, the functions will normally return &quot;(0, 0)&quot;, but this depends on your system. On character only terminals, &quot;pixels&quot; will normally return &quot;(0, 0)&quot;.</p> <h2>CAVEATS</h2>
<p>Term::Size only works on Unix systems, as it relies on the &quot;ioctl&quot; function to retrieve the terminal size. If you need terminal size in Windows, see Term::Size::Win32.</p>
<p>Before version 0.208, &quot;chars&quot; and &quot;pixels&quot; used to return false on error.</p> <h2>SEE ALSO</h2>
<p>Term::Size::Any, Term::Size::Perl, Term::Size::ReadKey, Term::Size::Win32.</p> <h2>AUTHOR</h2>
<p>Tim Goodwin, &lt;tim@uunet.pipex.com&gt;, 1997-04-23.</p> <h2>MANTAINER</h2>
<p>Adriano Ferreira, &lt;ferreira@cpan.org&gt;, 2006-05-19.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 1997-05-13 by Tim Goodwin.</p>
<p>You may redistribute them under the same terms as Perl itself.</p>
