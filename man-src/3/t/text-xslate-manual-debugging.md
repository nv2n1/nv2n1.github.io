---
title: "Text::Xslate::Manual::Debugging(3)"
name: "text-xslate-manual-debugging"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-manual-debugging/"
description: "Text::Xslate::Manual::Debugging – Debugging techniques for Xslate templates"
---

<p>Text::Xslate::Manual::Debugging – Debugging techniques for Xslate templates</p> <h2>DESCRIPTION</h2>
<p>This document describes techniques for debugging templates.</p> <h3>Setting &quot;verbose =&gt; 2&quot;</h3>
<p>Try &quot;verbose =&gt; 2&quot; in the first step. This option enables full warnings, especially warnings related to &quot;undef&quot;.</p> <h3>File names and line numbers</h3>
<p>Xslate messages include file names, line numbers, and, if possible, source code lines which seems problems.</p>
<p>You can also access the file name and the line number in templates by &quot;__FILE__&quot; and &quot;__LINE__&quot; tokens just like as Perl.</p>
<p>If you want reports files and lines from your registered functions, &quot;Text::Xslate-&gt;current_file&quot; and &quot;Text::Xslate-&gt;current_line&quot; in callbacks are the same as &quot;__FILE__&quot; and &quot;__LINE__&quot; in templates respectively.</p>

<pre>    sub my_sqrt {
        my($n) = @_;
        if($n &lt; 1) {
            # return a message instead of warnings
            return sprintf &quot;!!! Can't take sqrt of $n at %s line %d !!!&quot;,
                Text::Xslate-&gt;current_file, Text::Xslate-&gt;current_line;
        }
        return sqrt($n);
    }
    my $tx = Text::Xslate-&gt;new(
        function =&gt; { sqrt =&gt; \&amp;my_sqrt },
    );
</pre> <h3>To dump values</h3>
<p>You can use any dumping modules via the &quot;function&quot; option, but Xslate has a builtin &quot;dump&quot; filter to dump template values.</p>

<pre>    &lt;: $value | dump # Dump $value with Data::Dumper :&gt;
</pre> <h3>Detection of missing variables (or typos or variable names)</h3>
<p>Xslate itself has warning system for use of uninitialized values, but sometimes it is not enough.</p>
<p>If you want fill in some string, e.g. <b>FILL ME</b>, for missing variables, you can use the hash_with_default() utility. For example:</p>

<pre>    use Text::Xslate::Util qw(hash_with_default);
    $tx-&gt;render($name, hash_with_default(\%vars, sub { &quot;FILL ME '@_' &quot; }) );
</pre>
<p>Note that this is really <b>slow</b> because it is a tied-hash wrapper.</p> <h3>Customization of error messages</h3>
<p>You can customize error handlers by &quot;warn_handler&quot; and &quot;die_handler&quot;. In these handlers, you can call &quot;Text::Xslate-&gt;print()&quot; method in order to add your custom messages to the output buffer, which makes debugging easier.</p>

<pre>    #!perl -w
    use strict;
    use Text::Xslate;
    my %vpath = (
        hello =&gt; 'Hello, &lt;: $lang :&gt; world!' . &quot;\n&quot;,
    );
    my $tx = Text::Xslate-&gt;new(
        path         =&gt; \%vpath,
        verbose      =&gt; 2,
        warn_handler =&gt; sub { Text::Xslate-&gt;print('[[', @_, ']]') },
    );
    print $tx-&gt;render('hello', { });
    # =&gt; Hello, [[use nil to print at ...]] world!
</pre> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
<p>Text::Xslate::Manual</p>
