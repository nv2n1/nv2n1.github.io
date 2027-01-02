---
title: "Perl6::Slurp(3)"
name: "perl6-slurp"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl6-slurp/"
description: "Perl6::Slurp – Implements the Perl 6 'slurp' built-in"
---

<p>Perl6::Slurp – Implements the Perl 6 'slurp' built-in</p> <h2>SYNOPSIS</h2>
<pre><code>    use Perl6::Slurp;
    # Slurp a file by name...
    $file_contents = slurp 'filename';
    $file_contents = slurp '&lt;filename';
    $file_contents = slurp '&lt;', 'filename';
    $file_contents = slurp '+&lt;', 'filename';
    # Slurp a file via an (already open!) handle...
    $file_contents = slurp \*STDIN;
    $file_contents = slurp $filehandle;
    $file_contents = slurp IO::File-&gt;new('filename');
    # Slurp a string...
    $str_contents = slurp \$string;
    $str_contents = slurp '&lt;', \$string;
    # Slurp a pipe (not on Windows, alas)...
    $str_contents = slurp 'tail -20 $filename |';
    $str_contents = slurp '-|', 'tail', -20, $filename;
    # Slurp with no source slurps from whatever $_ indicates...
    for (@files) {
        $contents .= slurp;
    }
    # ...or from the entire ARGV list, if $_ is undefined...
    $_ = undef;
    $ARGV_contents = slurp;
    # Specify I/O layers as part of mode...
    $file_contents = slurp '&lt;:raw', $file;
    $file_contents = slurp '&lt;:utf8', $file;
    $file_contents = slurp '&lt;:raw :utf8', $file;
    # Specify I/O layers as separate options...
    $file_contents = slurp $file, {raw=&gt;1};
    $file_contents = slurp $file, {utf8=&gt;1};
    $file_contents = slurp $file, {raw=&gt;1}, {utf8=&gt;1};
    $file_contents = slurp $file, [raw=&gt;1, utf8=&gt;1];
    # Specify input record separator...
    $file_contents = slurp $file, {irs=&gt;"\n\n"};
    $file_contents = slurp '&lt;', $file, {irs=&gt;"\n\n"};
    $file_contents = slurp {irs=&gt;"\n\n"}, $file;
    # Input record separator can be regex...
    $file_contents = slurp $file, {irs=&gt;qr/\n+/};
    $file_contents = slurp '&lt;', $file, {irs=&gt;qr/\n+|\t{2,}};
    # Specify autochomping...
    $file_contents = slurp $file, {chomp=&gt;1};
    $file_contents = slurp {chomp=&gt;1}, $file;
    $file_contents = slurp $file, {chomp=&gt;1, irs=&gt;"\n\n"};
    $file_contents = slurp $file, {chomp=&gt;1, irs=&gt;qr/\n+/};
    # Specify autochomping that replaces irs
    # with another string...
    $file_contents = slurp $file, {irs=&gt;"\n\n", chomp=&gt;"\n"};
    $file_contents = slurp $file, {chomp=&gt;"\n\n"}, {irs=&gt;qr/\n+/};
    # Specify autochomping that replaces
    # irs with a dynamically computed string...
    my $n = 1;
    $file_contents = slurp $file, {chomp=&gt;sub{ "\n#line ".$n++."\n"};
    # Slurp in a list context...
    @lines = slurp 'filename';
    @lines = slurp $filehandle;
    @lines = slurp \$string;
    @lines = slurp '&lt;:utf8', 'filename', {irs=&gt;"\x{2020}", chomp=&gt;"\n"};</code></pre><h2>DESCRIPTION</h2>
<p>&quot;slurp&quot; takes:</p>
<ul> <li>a filename,</li> <li>a filehandle,</li> <li>a typeglob reference,</li> <li>an IO::File object, or</li> <li>a scalar reference,</li>
</ul>
<p>converts it to an input stream (using &quot;open()&quot; if necessary), and reads in the entire stream. If &quot;slurp&quot; fails to set up or read the stream, it throws an exception.</p>
<p>If no data source is specified &quot;slurp&quot; uses the value of $_ as the source. If $_ is undefined, &quot;slurp&quot; uses the @ARGV list, and magically slurps the contents of <i>all</i> the sources listed in @ARGV. Note that the same magic is also applied if you explicitly slurp &lt;*ARGV&gt;, so the following three input operations:</p>

<pre>    $contents = join &quot;&quot;, &lt;ARGV&gt;;
    $contents = slurp \*ARGV;
    $/ = undef;
    $contents = slurp;
</pre>
<p>are identical in effect.</p>
<p>In a scalar context &quot;slurp&quot; returns the stream contents as a single string. If the stream is at EOF, it returns an empty string. In a list context, it splits the contents after the appropriate input record separator and returns the resulting list of strings.</p>
<p>You can set the input record separator (&quot;{ irs =&gt; $your_irs_here}&quot;) for the input operation. The separator can be specified as a string or a regex. Note that an explicit input record separator has no input-terminating effect in a scalar context; &quot;slurp&quot; always reads in the entire input stream, whatever the 'irs' value.</p>
<p>In a list context, changing the separator can change how the input is broken up within the list that is returned.</p>
<p>If an input record separator is not explicitly specified, &quot;slurp&quot; defaults to &quot;\n&quot; (<i>not</i> to the current value of $/ – since Perl 6 doesn't <i>have</i> a $/);</p>
<p>You can also tell &quot;slurp&quot; to automagically &quot;chomp&quot; the input as it is read in, by specifying: (&quot;{ chomp =&gt; 1 }&quot;)</p>
<p>Better still, you can tell &quot;slurp&quot; to automagically &quot;chomp&quot; the input and <i>replace</i> what it chomps with another string, by specifying: (&quot;{ chomp =&gt; &quot;another string&quot; }&quot;)</p>
<p>You can also tell &quot;slurp&quot; to compute the replacement string on-the-fly by specifying a subroutine as the &quot;chomp&quot; value: (&quot;{ chomp =&gt; sub{...} }&quot;). This subroutine is passed the string being chomped off, so for example you could squeeze single newlines to a single space and multiple consecutive newlines to a two newlines with:</p>

<pre>    sub squeeze {
        my ($removed) = @_;
        if ($removed =~ tr/\n/\n/ == 1) { return &quot; &quot; }
        else                            { return &quot;\n\n&quot;; }
    }
    print slurp(\*DATA, {irs=&gt;qr/[ \t]*\n+/, chomp=&gt;\&amp;squeeze}), &quot;\n&quot;;
</pre>
<p>Which would transform:</p>

<pre>    This is the
    first paragraph
    This is the
    second
    paragraph
    This, the
    third
    This one is
    the
    very
    last
</pre>
<p>to:</p>

<pre>    This is the first paragraph
    This is the second paragraph
    This, the third
    This one is the very last
</pre>
<p>Autochomping works in both scalar and list contexts. In scalar contexts every instance of the input record separator will be removed (or replaced) within the returned string. In list context, each list item returned with its terminating separator removed (or replaced).</p>
<p>You can specify I/O layers, either using the Perl 5 notation:</p>

<pre>    slurp &quot;&lt;:layer1 :layer2 :etc&quot;, $filename;
</pre>
<p>or as an array of options:</p>

<pre>    slurp $filename, [layer1=&gt;1, layer2=&gt;1, etc=&gt;1];
    slurp [layer1=&gt;1, layer2=&gt;1, etc=&gt;1], $filename;
</pre>
<p>or as individual options (each of which must be in a separate hash):</p>

<pre>    slurp $filename, {layer1=&gt;1}, {layer2=&gt;1}, {etc=&gt;1};
    slurp {layer1=&gt;1}, {layer2=&gt;1}, {etc=&gt;1}, $filename;
</pre>
<p>(...which, of course, would look much cooler in Perl 6:</p>

<pre>    # Perl 6 only :-(
    slurp $filename, :layer1 :layer2 :etc;
    slurp :layer1 :layer2 :etc, $filename;
</pre>
<p>)</p>
<p>A common mistake is to put all the options together in one hash:</p>

<pre>    slurp $filename, {layer1=&gt;1, layer2=&gt;1, etc=&gt;1};
</pre>
<p>This is almost always a disaster, since the order of I/O layers is usually critical, and placing them all in one hash effectively randomizes that order. Use an array instead:</p>

<pre>    slurp $filename, [layer1=&gt;1, layer2=&gt;1, etc=&gt;1];
</pre> <h2>WARNINGS</h2>
<p>The syntax and semantics of Perl 6 is still being finalized and consequently is at any time subject to change. That means the same caveat applies to this module.</p>
<p>When called with a filename or piped shell command, &quot;slurp()&quot; uses Perl's built- in &quot;open()&quot; to access the file. This means that it is subject to the same platform-specific limitations as &quot;open()&quot;. For example, slurping from piped shell commands may not work under Windows.</p> <h2>DEPENDENCIES</h2>
<p>Requires: Perl 5.8.0</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>COPYRIGHT</h2>
<pre> Copyright (c) 2003-2012, Damian Conway. All Rights Reserved.
 This module is free software. It may be used, redistributed
    and/or modified under the same terms as Perl itself.
</pre>
