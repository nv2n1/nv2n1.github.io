---
title: "Filter::Simple(3)"
name: "filter-simple"
section: "3"
letter: "f"
url: "/docs/linux/man/3-filter-simple/"
description: "Filter::Simple – Simplified source filtering"
---

<p>Filter::Simple – Simplified source filtering</p> <h2>SYNOPSIS</h2>
<pre><code> # in MyFilter.pm:
     package MyFilter;
     use Filter::Simple;
     FILTER { ... };
     # or just:
     #
     # use Filter::Simple sub { ... };
 # in user's code:
     use MyFilter;
     # this code is filtered
     no MyFilter;
     # this code is not</code></pre><h2>DESCRIPTION</h2> <h3>The Problem</h3>
<p>Source filtering is an immensely powerful feature of recent versions of Perl. It allows one to extend the language itself (e.g. the Switch module), to simplify the language (e.g. Language::Pythonesque), or to completely recast the language (e.g. Lingua::Romana::Perligata). Effectively, it allows one to use the full power of Perl as its own, recursively applied, macro language.</p>
<p>The excellent Filter::Util::Call module (by Paul Marquess) provides a usable Perl interface to source filtering, but it is often too powerful and not nearly as simple as it could be.</p>
<p>To use the module it is necessary to do the following:</p>
<dl> 
<dt>1.</dt> 
<dd>Download, build, and install the Filter::Util::Call module. (If you have Perl 5.7.1 or later, this is already done for you.)</dd> 
<dt>2.</dt> 
<dd>Set up a module that does a &quot;use Filter::Util::Call&quot;.</dd> 
<dt>3.</dt> 
<dd>Within that module, create an &quot;import&quot; subroutine.</dd> 
<dt>4.</dt> 
<dd>Within the &quot;import&quot; subroutine do a call to &quot;filter_add&quot;, passing it either a subroutine reference.</dd> 
<dt>5.</dt> 
<dd>Within the subroutine reference, call &quot;filter_read&quot; or &quot;filter_read_exact&quot; to &quot;prime&quot; $_ with source code data from the source file that will &quot;use&quot; your module. Check the status value returned to see if any source code was actually read in.</dd> 
<dt>6.</dt> 
<dd>Process the contents of $_ to change the source code in the desired manner.</dd> 
<dt>7.</dt> 
<dd>Return the status value.</dd> 
<dt>8.</dt> 
<dd>If the act of unimporting your module (via a &quot;no&quot;) should cause source code filtering to cease, create an &quot;unimport&quot; subroutine, and have it call &quot;filter_del&quot;. Make sure that the call to &quot;filter_read&quot; or &quot;filter_read_exact&quot; in step 5 will not accidentally read past the &quot;no&quot;. Effectively this limits source code filters to line-by-line operation, unless the &quot;import&quot; subroutine does some fancy pre-pre-parsing of the source code it's filtering.</dd>
</dl>
<p>For example, here is a minimal source code filter in a module named BANG.pm. It simply converts every occurrence of the sequence &quot;BANG\s+BANG&quot; to the sequence &quot;die 'BANG' if $BANG&quot; in any piece of code following a &quot;use BANG;&quot; statement (until the next &quot;no BANG;&quot; statement, if any):</p>

<pre>    package BANG;
    use Filter::Util::Call ;
    sub import {
        filter_add( sub {
        my $caller = caller;
        my ($status, $no_seen, $data);
        while ($status = filter_read()) {
            if (/^\s*no\s+$caller\s*;\s*?$/) {
                $no_seen=1;
                last;
            }
            $data .= $_;
            $_ = &quot;&quot;;
        }
        $_ = $data;
        s/BANG\s+BANG/die 'BANG' if \$BANG/g
            unless $status &lt; 0;
        $_ .= &quot;no $class;\n&quot; if $no_seen;
        return 1;
        })
    }
    sub unimport {
        filter_del();
    }
    1 ;
</pre>
<p>This level of sophistication puts filtering out of the reach of many programmers.</p> <h3>A Solution</h3>
<p>The Filter::Simple module provides a simplified interface to Filter::Util::Call; one that is sufficient for most common cases.</p>
<p>Instead of the above process, with Filter::Simple the task of setting up a source code filter is reduced to:</p>
<dl> 
<dt>1.</dt> 
<dd>Download and install the Filter::Simple module. (If you have Perl 5.7.1 or later, this is already done for you.)</dd> 
<dt>2.</dt> 
<dd>Set up a module that does a &quot;use Filter::Simple&quot; and then calls &quot;FILTER { ... }&quot;.</dd> 
<dt>3.</dt> 
<dd>Within the anonymous subroutine or block that is passed to &quot;FILTER&quot;, process the contents of $_ to change the source code in the desired manner.</dd>
</dl>
<p>In other words, the previous example, would become:</p>

<pre>    package BANG;
    use Filter::Simple;
    FILTER {
        s/BANG\s+BANG/die 'BANG' if \$BANG/g;
    };
    1 ;
</pre>
<p>Note that the source code is passed as a single string, so any regex that uses &quot;^&quot; or &quot;$&quot; to detect line boundaries will need the &quot;/m&quot; flag.</p> <h3>Disabling or changing &lt;no&gt; behaviour</h3>
<p>By default, the installed filter only filters up to a line consisting of one of the three standard source &quot;terminators&quot;:</p>

<pre>    no ModuleName;  # optional comment
</pre>
<p>or:</p>

<pre>    __END__
</pre>
<p>or:</p>

<pre>    __DATA__
</pre>
<p>but this can be altered by passing a second argument to &quot;use Filter::Simple&quot; or &quot;FILTER&quot; (just remember: there's <i>no</i> comma after the initial block when you use &quot;FILTER&quot;).</p>
<p>That second argument may be either a &quot;qr&quot;'d regular expression (which is then used to match the terminator line), or a defined false value (which indicates that no terminator line should be looked for), or a reference to a hash (in which case the terminator is the value associated with the key 'terminator'.</p>
<p>For example, to cause the previous filter to filter only up to a line of the form:</p>

<pre>    GNAB esu;
</pre>
<p>you would write:</p>

<pre>    package BANG;
    use Filter::Simple;
    FILTER {
        s/BANG\s+BANG/die 'BANG' if \$BANG/g;
    }
    qr/^\s*GNAB\s+esu\s*;\s*?$/;
</pre>
<p>or:</p>

<pre>    FILTER {
        s/BANG\s+BANG/die 'BANG' if \$BANG/g;
    }
    { terminator =&gt; qr/^\s*GNAB\s+esu\s*;\s*?$/ };
</pre>
<p>and to prevent the filter's being turned off in any way:</p>

<pre>    package BANG;
    use Filter::Simple;
    FILTER {
        s/BANG\s+BANG/die 'BANG' if \$BANG/g;
    }
    &quot;&quot;;    # or: 0
</pre>
<p>or:</p>

<pre>    FILTER {
        s/BANG\s+BANG/die 'BANG' if \$BANG/g;
    }
    { terminator =&gt; &quot;&quot; };
</pre>
<p><b>Note that, no matter what you set the terminator pattern to,</b> <b>the actual terminator itself </b><b><i>must</i></b><b> be contained on a single source line.</b></p> <h3>All-in-one interface</h3>
<p>Separating the loading of Filter::Simple:</p>

<pre>    use Filter::Simple;
</pre>
<p>from the setting up of the filtering:</p>

<pre>    FILTER { ... };
</pre>
<p>is useful because it allows other code (typically parser support code or caching variables) to be defined before the filter is invoked. However, there is often no need for such a separation.</p>
<p>In those cases, it is easier to just append the filtering subroutine and any terminator specification directly to the &quot;use&quot; statement that loads Filter::Simple, like so:</p>

<pre>    use Filter::Simple sub {
        s/BANG\s+BANG/die 'BANG' if \$BANG/g;
    };
</pre>
<p>This is exactly the same as:</p>

<pre>    use Filter::Simple;
    BEGIN {
        Filter::Simple::FILTER {
            s/BANG\s+BANG/die 'BANG' if \$BANG/g;
        };
    }
</pre>
<p>except that the &quot;FILTER&quot; subroutine is not exported by Filter::Simple.</p> <h3>Filtering only specific components of source code</h3>
<p>One of the problems with a filter like:</p>

<pre>    use Filter::Simple;
    FILTER { s/BANG\s+BANG/die 'BANG' if \$BANG/g };
</pre>
<p>is that it indiscriminately applies the specified transformation to the entire text of your source program. So something like:</p>

<pre>    warn 'BANG BANG, YOU'RE DEAD';
    BANG BANG;
</pre>
<p>will become:</p>

<pre>    warn 'die 'BANG' if $BANG, YOU'RE DEAD';
    die 'BANG' if $BANG;
</pre>
<p>It is very common when filtering source to only want to apply the filter to the non-character-string parts of the code, or alternatively to <i>only</i> the character strings.</p>
<p>Filter::Simple supports this type of filtering by automatically exporting the &quot;FILTER_ONLY&quot; subroutine.</p>
<p>&quot;FILTER_ONLY&quot; takes a sequence of specifiers that install separate (and possibly multiple) filters that act on only parts of the source code. For example:</p>

<pre>    use Filter::Simple;
    FILTER_ONLY
        code      =&gt; sub { s/BANG\s+BANG/die 'BANG' if \$BANG/g },
        quotelike =&gt; sub { s/BANG\s+BANG/CHITTY CHITTY/g };
</pre>
<p>The &quot;code&quot; subroutine will only be used to filter parts of the source code that are not quotelikes, POD, or &quot;__DATA__&quot;. The &quot;quotelike&quot; subroutine only filters Perl quotelikes (including here documents).</p>
<p>The full list of alternatives is:</p>
<dl> 
<dt>&quot;code&quot;</dt> 
<dd>Filters only those sections of the source code that are not quotelikes, POD, or &quot;__DATA__&quot;.</dd> 
<dt>&quot;code_no_comments&quot;</dt> 
<dd>Filters only those sections of the source code that are not quotelikes, POD, comments, or &quot;__DATA__&quot;.</dd> 
<dt>&quot;executable&quot;</dt> 
<dd>Filters only those sections of the source code that are not POD or &quot;__DATA__&quot;.</dd> 
<dt>&quot;executable_no_comments&quot;</dt> 
<dd>Filters only those sections of the source code that are not POD, comments, or &quot;__DATA__&quot;.</dd> 
<dt>&quot;quotelike&quot;</dt> 
<dd>Filters only Perl quotelikes (as interpreted by &amp;Text::Balanced::extract_quotelike).</dd> 
<dt>&quot;string&quot;</dt> 
<dd>Filters only the string literal parts of a Perl quotelike (i.e. the contents of a string literal, either half of a &quot;tr///&quot;, the second half of an &quot;s///&quot;).</dd> 
<dt>&quot;regex&quot;</dt> 
<dd>Filters only the pattern literal parts of a Perl quotelike (i.e. the contents of a &quot;qr//&quot; or an &quot;m//&quot;, the first half of an &quot;s///&quot;).</dd> 
<dt>&quot;all&quot;</dt> 
<dd>Filters everything. Identical in effect to &quot;FILTER&quot;.</dd>
</dl>
<p>Except for &quot;FILTER_ONLY code =&gt; sub {...}&quot;, each of the component filters is called repeatedly, once for each component found in the source code.</p>
<p>Note that you can also apply two or more of the same type of filter in a single &quot;FILTER_ONLY&quot;. For example, here's a simple macro-preprocessor that is only applied within regexes, with a final debugging pass that prints the resulting source code:</p>

<pre>    use Regexp::Common;
    FILTER_ONLY
        regex =&gt; sub { s/!\[/[^/g },
        regex =&gt; sub { s/%d/$RE{num}{int}/g },
        regex =&gt; sub { s/%f/$RE{num}{real}/g },
        all   =&gt; sub { print if $::DEBUG };
</pre> <h3>Filtering only the code parts of source code</h3>
<p>Most source code ceases to be grammatically correct when it is broken up into the pieces between string literals and regexes. So the 'code' and 'code_no_comments' component filter behave slightly differently from the other partial filters described in the previous section.</p>
<p>Rather than calling the specified processor on each individual piece of code (i.e. on the bits between quotelikes), the 'code...' partial filters operate on the entire source code, but with the quotelike bits (and, in the case of 'code_no_comments', the comments) &quot;blanked out&quot;.</p>
<p>That is, a 'code...' filter <i>replaces</i> each quoted string, quotelike, regex, POD, and __DATA__ section with a placeholder. The delimiters of this placeholder are the contents of the $; variable at the time the filter is applied (normally &quot;\034&quot;). The remaining four bytes are a unique identifier for the component being replaced.</p>
<p>This approach makes it comparatively easy to write code preprocessors without worrying about the form or contents of strings, regexes, etc.</p>
<p>For convenience, during a 'code...' filtering operation, Filter::Simple provides a package variable ($Filter::Simple::placeholder) that contains a pre-compiled regex that matches any placeholder...and captures the identifier within the placeholder. Placeholders can be moved and re-ordered within the source code as needed.</p>
<p>In addition, a second package variable (@Filter::Simple::components) contains a list of the various pieces of $_, as they were originally split up to allow placeholders to be inserted.</p>
<p>Once the filtering has been applied, the original strings, regexes, POD, etc. are re-inserted into the code, by replacing each placeholder with the corresponding original component (from @components). Note that this means that the @components variable must be treated with extreme care within the filter. The @components array stores the &quot;back- translations&quot; of each placeholder inserted into $_, as well as the interstitial source code between placeholders. If the placeholder backtranslations are altered in @components, they will be similarly changed when the placeholders are removed from $_ after the filter is complete.</p>
<p>For example, the following filter detects concatenated pairs of strings/quotelikes and reverses the order in which they are concatenated:</p>

<pre>    package DemoRevCat;
    use Filter::Simple;
    FILTER_ONLY code =&gt; sub {
        my $ph = $Filter::Simple::placeholder;
        s{ ($ph) \s* [.] \s* ($ph) }{ $2.$1 }gx
    };
</pre>
<p>Thus, the following code:</p>

<pre>    use DemoRevCat;
    my $str = &quot;abc&quot; . q(def);
    print &quot;$str\n&quot;;
</pre>
<p>would become:</p>

<pre>    my $str = q(def).&quot;abc&quot;;
    print &quot;$str\n&quot;;
</pre>
<p>and hence print:</p>

<pre>    defabc
</pre> <h3>Using Filter::Simple with an explicit &quot;import&quot; subroutine</h3>
<p>Filter::Simple generates a special &quot;import&quot; subroutine for your module (see &quot;How it works&quot;) which would normally replace any &quot;import&quot; subroutine you might have explicitly declared.</p>
<p>However, Filter::Simple is smart enough to notice your existing &quot;import&quot; and Do The Right Thing with it. That is, if you explicitly define an &quot;import&quot; subroutine in a package that's using Filter::Simple, that &quot;import&quot; subroutine will still be invoked immediately after any filter you install.</p>
<p>The only thing you have to remember is that the &quot;import&quot; subroutine <i>must</i> be declared <i>before</i> the filter is installed. If you use &quot;FILTER&quot; to install the filter:</p>

<pre>    package Filter::TurnItUpTo11;
    use Filter::Simple;
    FILTER { s/(\w+)/\U$1/ };
</pre>
<p>that will almost never be a problem, but if you install a filtering subroutine by passing it directly to the &quot;use Filter::Simple&quot; statement:</p>

<pre>    package Filter::TurnItUpTo11;
    use Filter::Simple sub{ s/(\w+)/\U$1/ };
</pre>
<p>then you must make sure that your &quot;import&quot; subroutine appears before that &quot;use&quot; statement.</p> <h3>Using Filter::Simple and Exporter together</h3>
<p>Likewise, Filter::Simple is also smart enough to Do The Right Thing if you use Exporter:</p>

<pre>    package Switch;
    use base Exporter;
    use Filter::Simple;
    @EXPORT    = qw(switch case);
    @EXPORT_OK = qw(given  when);
    FILTER { $_ = magic_Perl_filter($_) }
</pre>
<p>Immediately after the filter has been applied to the source, Filter::Simple will pass control to Exporter, so it can do its magic too.</p>
<p>Of course, here too, Filter::Simple has to know you're using Exporter before it applies the filter. That's almost never a problem, but if you're nervous about it, you can guarantee that things will work correctly by ensuring that your &quot;use base Exporter&quot; always precedes your &quot;use Filter::Simple&quot;.</p> <h3>How it works</h3>
<p>The Filter::Simple module exports into the package that calls &quot;FILTER&quot; (or &quot;use&quot;s it directly) -- such as package &quot;BANG&quot; in the above example -- two automagically constructed subroutines -- &quot;import&quot; and &quot;unimport&quot; -- which take care of all the nasty details.</p>
<p>In addition, the generated &quot;import&quot; subroutine passes its own argument list to the filtering subroutine, so the BANG.pm filter could easily be made parametric:</p>

<pre>    package BANG;
    use Filter::Simple;
    FILTER {
        my ($die_msg, $var_name) = @_;
        s/BANG\s+BANG/die '$die_msg' if \${$var_name}/g;
    };
    # and in some user code:
    use BANG &quot;BOOM&quot;, &quot;BAM&quot;;  # &quot;BANG BANG&quot; becomes: die 'BOOM' if $BAM
</pre>
<p>The specified filtering subroutine is called every time a &quot;use BANG&quot; is encountered, and passed all the source code following that call, up to either the next &quot;no BANG;&quot; (or whatever terminator you've set) or the end of the source file, whichever occurs first. By default, any &quot;no BANG;&quot; call must appear by itself on a separate line, or it is ignored.</p> <h2>AUTHOR</h2>
<p>Damian Conway</p> <h2>CONTACT</h2>
<p>Filter::Simple is now maintained by the Perl5-Porters. Please submit bug via the &quot;perlbug&quot; tool that comes with your perl. For usage instructions, read &quot;perldoc perlbug&quot; or possibly &quot;man perlbug&quot;. For mostly anything else, please contact &lt;perl5-porters@perl.org&gt;.</p>
<p>Maintainer of the CPAN release is Steffen Mueller &lt;smueller@cpan.org&gt;. Contact him with technical difficulties with respect to the packaging of the CPAN module.</p>
<p>Praise of the module, flowers, and presents still go to the author, Damian Conway &lt;damian@conway.org&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre>    Copyright (c) 2000-2014, Damian Conway. All Rights Reserved.
    This module is free software. It may be used, redistributed
    and/or modified under the same terms as Perl itself.
</pre>
