---
title: "Locale::Maketext::Cookbook(3)"
name: "locale-maketext-cookbook"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-cookbook/"
description: "Locale::Maketext::Cookbook – recipes for using Locale::Maketext"
---

<p>Locale::Maketext::Cookbook – recipes for using Locale::Maketext</p> <h2>INTRODUCTION</h2>
<p>This is a work in progress. Not much progress by now :-)</p> <h2>ONESIDED LEXICONS</h2>
<p><i>Adapted from a suggestion by Dan Muey</i></p>
<p>It may be common (for example at your main lexicon) that the hash keys and values coincide. Like that</p>

<pre>    q{Hello, tell me your name}
      =&gt; q{Hello, tell me your name}
</pre>
<p>It would be nice to just write:</p>

<pre>    q{Hello, tell me your name} =&gt; ''
</pre>
<p>and have this magically inflated to the first form. Among the advantages of such representation, that would lead to smaller files, less prone to mistyping or mispasting, and handy to someone translating it which can simply copy the main lexicon and enter the translation instead of having to remove the value first.</p>
<p>That can be achieved by overriding &quot;init&quot; in your class and working on the main lexicon with code like that:</p>

<pre>    package My::I18N;
    ...
    sub init {
        my $lh = shift; # a newborn handle
        $lh-&gt;SUPER::init();
        inflate_lexicon(\%My::I18N::en::Lexicon);
        return;
    }
    sub inflate_lexicon {
        my $lex = shift;
        while (my ($k, $v) = each %$lex) {
            $v = $k if !defined $v || $v eq '';
        }
    }
</pre>
<p>Here we are assuming &quot;My::I18N::en&quot; to own the main lexicon.</p>
<p>There are some downsides here: the size economy will not stand at runtime after this init() runs. But it should not be that critical, since if you don't have space for that, you won't have space for any other language besides the main one as well. You could do that too with ties, expanding the value at lookup time which should be more time expensive as an option.</p> <h2>DECIMAL PLACES IN NUMBER FORMATTING</h2>
<p><i>After CPAN RT #36136 (&lt;https://rt.cpan.org/Ticket/Display.html?id=36136&gt;)</i></p>
<p>The documentation of Locale::Maketext advises that the standard bracket method &quot;numf&quot; is limited and that you must override that for better results. It even suggests the use of Number::Format.</p>
<p>One such defect of standard &quot;numf&quot; is to not be able to use a certain decimal precision. For example,</p>

<pre>    $lh-&gt;maketext('pi is [numf,_1]', 355/113);
</pre>
<p>outputs</p>

<pre>    pi is 3.14159292035398
</pre>
<p>Since pi ≈ 355/116 is only accurate to 6 decimal places, you would want to say:</p>

<pre>    $lh-&gt;maketext('pi is [numf,_1,6]', 355/113);
</pre>
<p>and get &quot;pi is 3.141592&quot;.</p>
<p>One solution for that could use &quot;Number::Format&quot; like that:</p>

<pre>    package Wuu;
    use base qw(Locale::Maketext);
    use Number::Format;
    # can be overridden according to language conventions
    sub _numf_params {
        return (
            -thousands_sep  =&gt; '.',
            -decimal_point  =&gt; ',',
            -decimal_digits =&gt; 2,
        );
    }
    # builds a Number::Format
    sub _numf_formatter {
        my ($lh, $scale) = @_;
        my @params = $lh-&gt;_numf_params;
        if ($scale) { # use explicit scale rather than default
            push @params, (-decimal_digits =&gt; $scale);
        }
        return Number::Format-&gt;new(@params);
    }
    sub numf {
        my ($lh, $n, $scale) = @_;
        # get the (cached) formatter
        my $nf = $lh-&gt;{__nf}{$scale} ||= $lh-&gt;_numf_formatter($scale);
        # format the number itself
        return $nf-&gt;format_number($n);
    }
    package Wuu::pt;
    use base qw(Wuu);
</pre>
<p>and then</p>

<pre>    my $lh = Wuu-&gt;get_handle('pt');
    $lh-&gt;maketext('A [numf,_1,3] km de distância', 1550.2222);
</pre>
<p>would return &quot;A 1.550,222 km de distância&quot;.</p>
<p>Notice that the standard utility methods of &quot;Locale::Maketext&quot; are irremediably limited because they could not aim to do everything that could be expected from them in different languages, cultures and applications. So extending &quot;numf&quot;, &quot;quant&quot;, and &quot;sprintf&quot; is natural as soon as your needs exceed what the standard ones do.</p>
