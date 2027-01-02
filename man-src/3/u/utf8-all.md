---
title: "utf8::all(3)"
name: "utf8-all"
section: "3"
letter: "u"
url: "/docs/linux/man/3-utf8-all/"
description: "utf8::all – turn on Unicode - all of it"
---

<p>utf8::all – turn on Unicode - all of it</p> <h2>VERSION</h2>
<p>version 0.026</p> <h2>SYNOPSIS</h2>
<pre><code>    use utf8::all;                      # Turn on UTF-8, all of it.
    open my $in, '&lt;', 'contains-utf8';  # UTF-8 already turned on here
    print length 'føø bār';             # 7 UTF-8 characters
    my $utf8_arg = shift @ARGV;         # @ARGV is UTF-8 too (only for main)</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;use utf8&quot; pragma tells the Perl parser to allow UTF-8 in the program text in the current lexical scope. This also means that you can now use literal Unicode characters as part of strings, variable names, and regular expressions.</p>
<p>&quot;utf8::all&quot; goes further:</p>
<ul> <li>&quot;charnames&quot; are imported so &quot;\N{...}&quot; sequences can be used to compile Unicode characters based on names.</li> <li>On Perl &quot;v5.11.0&quot; or higher, the &quot;use feature 'unicode_strings'&quot; is enabled.</li> <li>&quot;use feature fc&quot; and &quot;use feature unicode_eval&quot; are enabled on Perl 5.16.0 and higher.</li> <li>Filehandles are opened with UTF-8 encoding turned on by default (including &quot;STDIN&quot;, &quot;STDOUT&quot;, and &quot;STDERR&quot; when &quot;utf8::all&quot; is used from the &quot;main&quot; package). Meaning that they automatically convert UTF-8 octets to characters and vice versa. If you <i>don't</i> want UTF-8 for a particular filehandle, you'll have to set binmode $filehandle.</li> <li>@ARGV gets converted from UTF-8 octets to Unicode characters (when &quot;utf8::all&quot; is used from the &quot;main&quot; package). This is similar to the behaviour of the &quot;-CA&quot; perl command-line switch (see perlrun).</li> <li>&quot;readdir&quot;, &quot;readlink&quot;, &quot;readpipe&quot; (including the &quot;qx//&quot; and backtick operators), and &quot;glob&quot; (including the &quot;&lt;&gt;&quot; operator) now all work with and return Unicode characters instead of (UTF-8) octets (again only when &quot;utf8::all&quot; is used from the &quot;main&quot; package).</li>
</ul> <h3>Lexical Scope</h3>
<p>The pragma is lexically-scoped, so you can do the following if you had some reason to:</p>

<pre>    {
        use utf8::all;
        open my $out, '&gt;', 'outfile';
        my $utf8_str = 'føø bār';
        print length $utf8_str, &quot;\n&quot;; # 7
        print $out $utf8_str;         # out as utf8
    }
    open my $in, '&lt;', 'outfile';      # in as raw
    my $text = do { local $/; &lt;$in&gt;};
    print length $text, &quot;\n&quot;;         # 10, not 7!
</pre>
<p>Instead of lexical scoping, you can also use &quot;no utf8::all&quot; to turn off the effects.</p>
<p>Note that the effect on @ARGV and the &quot;STDIN&quot;, &quot;STDOUT&quot;, and &quot;STDERR&quot; file handles is always global and can not be undone!</p> <h3>Enabling/Disabling Global Features</h3>
<p>As described above, the default behaviour of &quot;utf8::all&quot; is to convert @ARGV and to open the &quot;STDIN&quot;, &quot;STDOUT&quot;, and &quot;STDERR&quot; file handles with UTF-8 encoding, and override the &quot;readlink&quot; and &quot;readdir&quot; functions and &quot;glob&quot; operators when &quot;utf8::all&quot; is used from the &quot;main&quot; package.</p>
<p>If you want to disable these features even when &quot;utf8::all&quot; is used from the &quot;main&quot; package, add the option &quot;NO-GLOBAL&quot; (or &quot;LEXICAL-ONLY&quot;) to the use line. E.g.:</p>

<pre>    use utf8::all 'NO-GLOBAL';
</pre>
<p>If on the other hand you want to enable these global effects even when &quot;utf8::all&quot; was used from another package than &quot;main&quot;, use the option &quot;GLOBAL&quot; on the use line:</p>

<pre>    use utf8::all 'GLOBAL';
</pre> <h3>UTF-8 Errors</h3>
<p>&quot;utf8::all&quot; will handle invalid code points (i.e., utf-8 that does not map to a valid unicode &quot;character&quot;), as a fatal error.</p>
<p>For &quot;glob&quot;, &quot;readdir&quot;, and &quot;readlink&quot;, one can change this behaviour by setting the attribute &quot;$utf8::all::UTF8_CHECK&quot;.</p> <h2>ATTRIBUTES</h2> <h3>$utf8::all::UTF8_CHECK</h3>
<p>By default &quot;utf8::all&quot; marks decoding errors as fatal (default value for this setting is &quot;Encode::FB_CROAK&quot;). If you want, you can change this by setting $utf8::all::UTF8_CHECK. The value &quot;Encode::FB_WARN&quot; reports the encoding errors as warnings, and &quot;Encode::FB_DEFAULT&quot; will completely ignore them. Please see Encode for details. Note: &quot;Encode::LEAVE_SRC&quot; is <i>always</i> enforced.</p>
<p>Important: Only controls the handling of decoding errors in &quot;glob&quot;, &quot;readdir&quot;, and &quot;readlink&quot;.</p> <h2>INTERACTION WITH AUTODIE</h2>
<p>If you use autodie, which is a great idea, you need to use at least version <b>2.12</b>, released on June 26, 2012 &lt;https://metacpan.org/source/PJF/autodie-2.12/Changes#L3&gt;. Otherwise, autodie obliterates the IO layers set by the open pragma. See RT #54777 &lt;https://rt.cpan.org/Ticket/Display.html?id=54777&gt; and GH #7 &lt;https://github.com/doherty/utf8-all/issues/7&gt;.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/doherty/utf8-all/issues&gt;.</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>COMPATIBILITY</h2>
<p>The filesystems of Dos, Windows, and OS/2 do not (fully) support UTF-8. The &quot;readlink&quot; and &quot;readdir&quot; functions and &quot;glob&quot; operators will therefore not be replaced on these systems.</p> <h2>SEE ALSO</h2>
<ul> <li>File::Find::utf8 for fully utf-8 aware File::Find functions.</li> <li>Cwd::utf8 for fully utf-8 aware Cwd functions.</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Michael Schwern &lt;mschwern@cpan.org&gt;</li> <li>Mike Doherty &lt;doherty@cpan.org&gt;</li> <li>Hayo Baan &lt;info@hayobaan.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Michael Schwern &lt;mschwern@cpan.org&gt;; he originated it.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
