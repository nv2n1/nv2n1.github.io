---
title: "Text::Reform(3)"
name: "text-reform"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-reform/"
description: "Text::Reform – Manual text wrapping and reformatting"
---

<p>Text::Reform – Manual text wrapping and reformatting</p> <h2>VERSION</h2>
<p>This document describes version 1.20 of Text::Reform, released 2009-09-06.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Text::Reform;
        print form $template,
                   $data, $to, $fill, $it, $with;
        use Text::Reform qw( tag );
        print tag 'B', $enboldened_text;</code></pre><h2>DESCRIPTION</h2> <h3>The &quot;form&quot; sub</h3>
<p>The &quot;form()&quot; subroutine may be exported from the module. It takes a series of format (or &quot;picture&quot;) strings followed by replacement values, interpolates those values into each picture string, and returns the result. The effect is similar to the inbuilt perl &quot;format&quot; mechanism, although the field specification syntax is simpler and some of the formatting behaviour is more sophisticated.</p>
<p>A picture string consists of sequences of the following characters:</p>
<dl> 
<dt>&lt;</dt> 
<dd>Left-justified field indicator. A series of two or more sequential &lt;'s specify a left-justified field to be filled by a subsequent value. A single &lt; is formatted as the literal character '&lt;'</dd> 
<dt>&gt;</dt> 
<dd>Right-justified field indicator. A series of two or more sequential &gt;'s specify a right-justified field to be filled by a subsequent value. A single &gt; is formatted as the literal character '&gt;'</dd> 
<dt>&lt;&lt;&lt;&gt;&gt;&gt;</dt> 
<dd>Fully-justified field indicator. Field may be of any width, and brackets need not balance, but there must be at least 2 '&lt;' and 2 '&gt;'.</dd> 
<dt>^</dt> 
<dd>Centre-justified field indicator. A series of two or more sequential ^'s specify a centred field to be filled by a subsequent value. A single ^ is formatted as the literal character '^'</dd> 
<dt>&gt;&gt;&gt;.&lt;&lt;&lt;&lt;</dt> 
<dd>A numerically formatted field with the specified number of digits to either side of the decimal place. See &quot;Numerical formatting&quot; below.</dd> 
<dt>[</dt> 
<dd>Left-justified block field indicator. Just like a &lt; field, except it repeats as required on subsequent lines. See below. A single [ is formatted as the literal character '['</dd> 
<dt>]</dt> 
<dd>Right-justified block field indicator. Just like a &gt; field, except it repeats as required on subsequent lines. See below. A single ] is formatted as the literal character ']'</dd> 
<dt>[[[]]]</dt> 
<dd>Fully-justified block field indicator. Just like a &lt;&lt;&lt;&gt;&gt;&gt; field, except it repeats as required on subsequent lines. See below. Field may be of any width, and brackets need not balance, but there must be at least 2 '[' and 2 ']'.</dd> 
<dt>|</dt> 
<dd>Centre-justified block field indicator. Just like a ^ field, except it repeats as required on subsequent lines. See below. A single | is formatted as the literal character '|'</dd> 
<dt>]]].[[[[</dt> 
<dd>A numerically formatted block field with the specified number of digits to either side of the decimal place. Just like a &gt;&gt;&gt;.&lt;&lt;&lt;&lt; field, except it repeats as required on subsequent lines. See below.</dd> 
<dt>~</dt> 
<dd>A one-character wide block field.</dd> 
<dt>\</dt> 
<dd>Literal escape of next character (e.g. &quot;\~&quot; is formatted as '~', not a one character wide block field).</dd> 
<dt>Any other character</dt> 
<dd>That literal character.</dd>
</dl>
<p>Any substitution value which is &quot;undef&quot; (either explicitly so, or because it is missing) is replaced by an empty string.</p> <h3>Controlling line filling.</h3>
<p>Note that, unlike the a perl &quot;format&quot;, &quot;form&quot; preserves whitespace (including newlines) unless called with certain options.</p>
<p>The &quot;squeeze&quot; option (when specified with a true value) causes any sequence of spaces and/or tabs (but not newlines) in an interpolated string to be replaced with a single space.</p>
<p>A true value for the &quot;fill&quot; option causes (only) newlines to be squeezed.</p>
<p>To minimize all whitespace, you need to specify both options. Hence:</p>

<pre>        $format = &quot;EG&gt; [[[[[[[[[[[[[[[[[[[[[&quot;;
        $data   = &quot;h  e\t l lo\nworld\t\t\t\t\t&quot;;
        print form $format, $data;              # all whitespace preserved:
                                                #
                                                # EG&gt; h  e            l lo
                                                # EG&gt; world
        print form {squeeze=&gt;1},                # only newlines preserved:
                   $format, $data;              #
                                                # EG&gt; h e l lo
                                                # EG&gt; world
        print form {fill=&gt;1},                   # only spaces/tabs preserved:
                    $format, $data;             #
                                                # EG&gt; h  e        l lo world
        print form {squeeze=&gt;1, fill=&gt;1},       # no whitespace preserved:
                   $format, $data;              #
                                                # EG&gt; h e l lo world
</pre>
<p>Whether or not filling or squeezing is in effect, &quot;form&quot; can also be directed to trim any extra whitespace from the end of each line it formats, using the &quot;trim&quot; option. If this option is specified with a true value, every line returned by &quot;form&quot; will automatically have the substitution &quot;s/[ \t]+$//gm&quot; applied to it.</p>
<p>Hence:</p>

<pre>        print length form &quot;[[[[[[[[[[&quot;, &quot;short&quot;;
        # 11
        print length form {trim=&gt;1}, &quot;[[[[[[[[[[&quot;, &quot;short&quot;;
        # 6
</pre>
<p>It is also possible to control the character used to fill lines that are too short, using the 'filler' option. If this option is specified the value of the 'filler' flag is used as the fill string, rather than the default &quot; &quot;.</p>
<p>For example:</p>

<pre>        print form { filler=&gt;'*' },
                &quot;Pay bearer: ^^^^^^^^^^^^^^^^^^^&quot;,
                '$123.45';
</pre>
<p>prints:</p>

<pre>        Pay bearer: ******$123.45******
</pre>
<p>If the filler string is longer than one character, it is truncated to the appropriate length. So:</p>

<pre>        print form { filler=&gt;'--&gt;' },
                &quot;Pay bearer: ]]]]]]]]]]]]]]]]]]]&quot;,
                ['$1234.50', '$123.45', '$12.34'];
</pre>
<p>prints:</p>

<pre>        Pay bearer: -&gt;--&gt;--&gt;--&gt;$1234.50
        Pay bearer: --&gt;--&gt;--&gt;--&gt;$123.45
        Pay bearer: &gt;--&gt;--&gt;--&gt;--&gt;$12.34
</pre>
<p>If the value of the 'filler' option is a hash, then it's 'left' and 'right' entries specify separate filler strings for each side of an interpolated value. So:</p>

<pre>        print form { filler=&gt;{left=&gt;'-&gt;', right=&gt;'*'} },
                &quot;Pay bearer: &lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&quot;,
                '$123.45',
                &quot;Pay bearer: &gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&gt;&quot;,
                '$123.45',
                &quot;Pay bearer: ^^^^^^^^^^^^^^^^^^&quot;,
                '$123.45';
</pre>
<p>prints:</p>

<pre>        Pay bearer: $123.45***********
        Pay bearer: &gt;-&gt;-&gt;-&gt;-&gt;-&gt;$123.45
        Pay bearer: &gt;-&gt;-&gt;$123.45******
</pre> <h3>Temporary and permanent default options</h3>
<p>If &quot;form&quot; is called with options, but no template string or data, it resets it's defaults to the options specified. If called in a void context:</p>

<pre>        form { squeeze =&gt; 1, trim =&gt; 1 };
</pre>
<p>the options become permanent defaults.</p>
<p>However, when called with only options in non-void context, &quot;form&quot; resets its defaults to those options and returns an object. The reset default values persist only until that returned object is destroyed. Hence to temporarily reset &quot;form&quot;'s defaults within a single subroutine:</p>

<pre>        sub single {
                my $tmp = form { squeeze =&gt; 1, trim =&gt; 1 };
                # do formatting with the obove defaults
        } # form's defaults revert to previous values as $tmp object destroyed
</pre> <h3>Multi-line format specifiers and interleaving</h3>
<p>By default, if a format specifier contains two or more lines (i.e. one or more newline characters), the entire format specifier is repeatedly filled as a unit, until all block fields have consumed their corresponding arguments. For example, to build a simple look-up table:</p>

<pre>        my @values   = (1..12);
        my @squares  = map { sprintf &quot;%.6g&quot;, $_**2    } @values;
        my @roots    = map { sprintf &quot;%.6g&quot;, sqrt($_) } @values;
        my @logs     = map { sprintf &quot;%.6g&quot;, log($_)  } @values;
        my @inverses = map { sprintf &quot;%.6g&quot;, 1/$_     } @values;
        print form
        &quot;  N      N**2    sqrt(N)      log(N)      1/N&quot;,
        &quot;=====================================================&quot;,
        &quot;| [[  |  [[[  |  [[[[[[[[[[ | [[[[[[[[[ | [[[[[[[[[ |
        -----------------------------------------------------&quot;,
        \@values, \@squares, \@roots, \@logs, \@inverses;
</pre>
<p>The multiline format specifier:</p>

<pre>        &quot;| [[  |  [[[  |  [[[[[[[[[[ | [[[[[[[[[ | [[[[[[[[[ |
        -----------------------------------------------------&quot;,
</pre>
<p>is treated as a single logical line. So &quot;form&quot; alternately fills the first physical line (interpolating one value from each of the arrays) and the second physical line (which puts a line of dashes between each row of the table) producing:</p>

<pre>          N      N**2    sqrt(N)      log(N)      1/N
        =====================================================
        | 1   |  1    |  1          | 0         | 1         |
        -----------------------------------------------------
        | 2   |  4    |  1.41421    | 0.693147  | 0.5       |
        -----------------------------------------------------
        | 3   |  9    |  1.73205    | 1.09861   | 0.333333  |
        -----------------------------------------------------
        | 4   |  16   |  2          | 1.38629   | 0.25      |
        -----------------------------------------------------
        | 5   |  25   |  2.23607    | 1.60944   | 0.2       |
        -----------------------------------------------------
        | 6   |  36   |  2.44949    | 1.79176   | 0.166667  |
        -----------------------------------------------------
        | 7   |  49   |  2.64575    | 1.94591   | 0.142857  |
        -----------------------------------------------------
        | 8   |  64   |  2.82843    | 2.07944   | 0.125     |
        -----------------------------------------------------
        | 9   |  81   |  3          | 2.19722   | 0.111111  |
        -----------------------------------------------------
        | 10  |  100  |  3.16228    | 2.30259   | 0.1       |
        -----------------------------------------------------
        | 11  |  121  |  3.31662    | 2.3979    | 0.0909091 |
        -----------------------------------------------------
        | 12  |  144  |  3.4641     | 2.48491   | 0.0833333 |
        -----------------------------------------------------
</pre>
<p>This implies that formats and the variables from which they're filled need to be interleaved. That is, a multi-line specification like this:</p>

<pre>        print form
        &quot;Passed:                      ##
           [[[[[[[[[[[[[[[             # single format specification
        Failed:                        # (needs two sets of data)
           [[[[[[[[[[[[[[[&quot;,          ##
        \@passes, \@fails;            ##  data for previous format
</pre>
<p>would print:</p>

<pre>        Passed:
           &lt;pass 1&gt;
        Failed:
           &lt;fail 1&gt;
        Passed:
           &lt;pass 2&gt;
        Failed:
           &lt;fail 2&gt;
        Passed:
           &lt;pass 3&gt;
        Failed:
           &lt;fail 3&gt;
</pre>
<p>because the four-line format specifier is treated as a single unit, to be repeatedly filled until all the data in @passes and @fails has been consumed.</p>
<p>Unlike the table example, where this unit filling correctly put a line of dashes between lines of data, in this case the alternation of passes and fails is probably <i>not</i> the desired effect.</p>
<p>Judging by the labels, it is far more likely that the user wanted:</p>

<pre>        Passed:
           &lt;pass 1&gt;
           &lt;pass 2&gt;
           &lt;pass 3&gt;
        Failed:
           &lt;fail 4&gt;
           &lt;fail 5&gt;
           &lt;fail 6&gt;
</pre>
<p>To achieve that, either explicitly interleave the formats and their data sources:</p>

<pre>        print form 
        &quot;Passed:&quot;,               ## single format (no data required)
        &quot;   [[[[[[[[[[[[[[[&quot;,    ## single format (needs one set of data)
            \@passes,            ## data for previous format
        &quot;Failed:&quot;,               ## single format (no data required)
        &quot;   [[[[[[[[[[[[[[[&quot;,    ## single format (needs one set of data)
            \@fails;             ## data for previous format
</pre>
<p>or instruct &quot;form&quot; to do it for you automagically, by setting the 'interleave' flag true:</p>

<pre>        print form {interleave=&gt;1}
        &quot;Passed:                 ##
           [[[[[[[[[[[[[[[        # single format
        Failed:                   # (needs two sets of data)
           [[[[[[[[[[[[[[[&quot;,     ##
                                 ## data to be automagically interleaved
        \@passes, \@fails;        # as necessary between lines of previous
                                 ## format
</pre> <h3>How &quot;form&quot; hyphenates</h3>
<p>Any line with a block field repeats on subsequent lines until all block fields on that line have consumed all their data. Non-block fields on these lines are replaced by the appropriate number of spaces.</p>
<p>Words are wrapped whole, unless they will not fit into the field at all, in which case they are broken and (by default) hyphenated. Simple hyphenation is used (i.e. break at the <i>N-1</i>th character and insert a '-'), unless a suitable alternative subroutine is specified instead.</p>
<p>Words will not be broken if the break would leave less than 2 characters on the current line. This minimum can be varied by setting the 'minbreak' option to a numeric value indicating the minimum total broken characters (including hyphens) required on the current line. Note that, for very narrow fields, words will still be broken (but <i>unhyphenated</i>). For example:</p>

<pre>        print form '~', 'split';
</pre>
<p>would print:</p>

<pre>        s
        p
        l
        i
        t
</pre>
<p>whilst:</p>

<pre>        print form {minbreak=&gt;1}, '~', 'split';
</pre>
<p>would print:</p>

<pre>        s-
        p-
        l-
        i-
        t
</pre>
<p>Alternative breaking subroutines can be specified using the &quot;break&quot; option in a configuration hash. For example:</p>

<pre>        form { break =&gt; \&amp;my_line_breaker }
             $format_str,
             @data;
</pre>
<p>&quot;form&quot; expects any user-defined line-breaking subroutine to take three arguments (the string to be broken, the maximum permissible length of the initial section, and the total width of the field being filled). The &quot;hypenate&quot; sub must return a list of two strings: the initial (broken) section of the word, and the remainder of the string respectively).</p>
<p>For example:</p>

<pre>        sub tilde_break = sub($$$)
        {
                (substr($_[0],0,$_[1]-1).'~', substr($_[0],$_[1]-1));
        }
        form { break =&gt; \&amp;tilde_break }
             $format_str,
             @data;
</pre>
<p>makes '~' the hyphenation character, whilst:</p>

<pre>        sub wrap_and_slop = sub($$$)
        {
                my ($text, $reqlen, $fldlen) = @_;
                if ($reqlen==$fldlen) { $text =~ m/\A(\s*\S*)(.*)/s }
                else                  { (&quot;&quot;, $text) }
        }
        form { break =&gt; \&amp;wrap_and_slop }
             $format_str,
             @data;
</pre>
<p>wraps excessively long words to the next line and &quot;slops&quot; them over the right margin if necessary.</p>
<p>The Text::Reform package provides three functions to simplify the use of variant hyphenation schemes. The exportable subroutine &quot;Text::Reform::break_wrap&quot; generates a reference to a subroutine implementing the &quot;wrap-and-slop&quot; algorithm shown in the last example, which could therefore be rewritten:</p>

<pre>        use Text::Reform qw( form break_wrap );
        form { break =&gt; break_wrap }
             $format_str,
             @data;
</pre>
<p>The subroutine &quot;Text::Reform::break_with&quot; takes a single string argument and returns a reference to a sub which hyphenates by cutting off the text at the right margin and appending the string argument. Hence the first of the two examples could be rewritten:</p>

<pre>        use Text::Reform qw( form break_with );
        form { break =&gt; break_with('~') }
             $format_str,
             @data;
</pre>
<p>The subroutine &quot;Text::Reform::break_at&quot; takes a single string argument and returns a reference to a sub which hyphenates by breaking immediately after that string. For example:</p>

<pre>        use Text::Reform qw( form break_at );
        form { break =&gt; break_at('-') }
               &quot;[[[[[[[[[[[[[[&quot;,
               &quot;The Newton-Raphson methodology&quot;;
        # returns:
        #
        #       &quot;The Newton-
        #        Raphson 
        #        methodology&quot;
</pre>
<p>Note that this differs from the behaviour of &quot;break_with&quot;, which would be:</p>

<pre>        form { break =&gt; break_with('-') }
               &quot;[[[[[[[[[[[[[[&quot;,
               &quot;The Newton-Raphson methodology&quot;;
        # returns:
        #
        #       &quot;The Newton-R-
        #        aphson metho-
        #        dology&quot;
</pre>
<p>Hence &quot;break_at&quot; is generally a better choice.</p>
<p>&quot;break_at&quot; also takes an 'except' option, which tells the resulting subroutine not to break in the middle of certain strings. For example:</p>

<pre>        form { break =&gt; break_at('-', {except=&gt;qr/Newton-Raphson/}) }
               &quot;[[[[[[[[[[[[[[&quot;,
               &quot;The Newton-Raphson methodology&quot;;
        # returns:
        #
        #       &quot;The
    #        Newton-Raphson 
        #        methodology&quot;
</pre>
<p>This option is particularly useful for preserving URLs.</p>
<p>The subroutine &quot;Text::Reform::break_TeX&quot; returns a reference to a sub which hyphenates using Jan Pazdziora's TeX::Hyphen module. For example:</p>

<pre>        use Text::Reform qw( form break_wrap );
        form { break =&gt; break_TeX }
             $format_str,
             @data;
</pre>
<p>Note that in the previous examples there is no leading '\&amp;' before &quot;break_wrap&quot;, &quot;break_with&quot;, or &quot;break_TeX&quot;, since each is being directly <i>called</i> (and returns a reference to some other suitable subroutine);</p> <h3>The &quot;form&quot; formatting algorithm</h3>
<p>The algorithm &quot;form&quot; uses is:</p>

<pre>        1. If interleaving is specified, split the first string in the
           argument list into individual format lines and add a
           terminating newline (unless one is already present).
           Otherwise, treat the entire string as a single &quot;line&quot; (like
           /s does in regexes)
        2. For each format line...
                2.1. determine the number of fields and shift
                     that many values off the argument list and
                     into the filling list. If insufficient
                     arguments are available, generate as many 
                     empty strings as are required.
                2.2. generate a text line by filling each field
                     in the format line with the initial contents
                     of the corresponding arg in the filling list
                     (and remove those initial contents from the arg).
                2.3. replace any &lt;,&gt;, or ^ fields by an equivalent
                     number of spaces. Splice out the corresponding
                     args from the filling list.
                2.4. Repeat from step 2.2 until all args in the
                     filling list are empty.
        3. concatenate the text lines generated in step 2
        4. repeat from step 1 until the argument list is empty
</pre> <h3>&quot;form&quot; examples</h3>
<p>As an example of the use of &quot;form&quot;, the following:</p>

<pre>        $count = 1;
        $text = &quot;A big long piece of text to be formatted exquisitely&quot;;
        print form q
        q{       ||||  &lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;   },
        $count, $text,
        q{       ----------------   },
        q{       ^^^^  ]]]]]]]]]]|  },
        $count+11, $text,
        q{                       =  
                 ]]].[[[            },
        &quot;123 123.4\n123.456789&quot;;
</pre>
<p>produces the following output:</p>

<pre>                 1    A big long
                ----------------
                 12     piece of|
                      text to be|
                       formatted|
                      exquisite-|
                              ly|
                                =
                123.0
                                =
                123.4
                                =
                123.456
</pre>
<p>Note that block fields in a multi-line format string, cause the entire multi-line format to be repeated as often as necessary.</p>
<p>Picture strings and replacement values are interleaved in the traditional &quot;format&quot; format, but care is needed to ensure that the correct number of substitution values are provided. Another example:</p>

<pre>        $report = form
                'Name           Rank    Serial Number',
                '====           ====    =============',
                '&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;  ^^^^    &lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;',
                 $name,         $rank,  $serial_number,
                ''
                'Age    Sex     Description',
                '===    ===     ===========',
                '^^^    ^^^     [[[[[[[[[[[',
                 $age,  $sex,   $description;
</pre> <h3>How &quot;form&quot; consumes strings</h3>
<p>Unlike &quot;format&quot;, within &quot;form&quot; non-block fields <i>do</i> consume the text they format, so the following:</p>

<pre>        $text = &quot;a line of text to be formatted over three lines&quot;;
        print form &quot;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;\n  &lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;\n    &lt;&lt;&lt;&lt;&lt;&lt;\n&quot;,
                    $text,        $text,        $text;
</pre>
<p>produces:</p>

<pre>        a line of
          text to
            be fo-
</pre>
<p>not:</p>

<pre>        a line of
          a line 
            a line
</pre>
<p>To achieve the latter effect, convert the variable arguments to independent literals (by double-quoted interpolation):</p>

<pre>        $text = &quot;a line of text to be formatted over three lines&quot;;
        print form &quot;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;\n  &lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;\n    &lt;&lt;&lt;&lt;&lt;&lt;\n&quot;,
                   &quot;$text&quot;,      &quot;$text&quot;,      &quot;$text&quot;;
</pre>
<p>Although values passed from variable arguments are progressively consumed <i>within</i> &quot;form&quot;, the values of the original variables passed to &quot;form&quot; are <i>not</i> altered. Hence:</p>

<pre>        $text = &quot;a line of text to be formatted over three lines&quot;;
        print form &quot;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;\n  &lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;\n    &lt;&lt;&lt;&lt;&lt;&lt;\n&quot;,
                    $text,        $text,        $text;
        print $text, &quot;\n&quot;;
</pre>
<p>will print:</p>

<pre>        a line of
          text to
            be fo-
        a line of text to be formatted over three lines
</pre>
<p>To cause &quot;form&quot; to consume the values of the original variables passed to it, pass them as references. Thus:</p>

<pre>        $text = &quot;a line of text to be formatted over three lines&quot;;
        print form &quot;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;\n  &lt;&lt;&lt;&lt;&lt;&lt;&lt;&lt;\n    &lt;&lt;&lt;&lt;&lt;&lt;\n&quot;,
                    \$text,       \$text,       \$text;
        print $text, &quot;\n&quot;;
</pre>
<p>will print:</p>

<pre>        a line of
          text to
            be fo-
        rmatted over three lines
</pre>
<p>Note that, for safety, the &quot;non-consuming&quot; behaviour takes precedence, so if a variable is passed to &quot;form&quot; both by reference <i>and</i> by value, its final value will be unchanged.</p> <h3>Numerical formatting</h3>
<p>The &quot;&gt;&gt;&gt;.&lt;&lt;&lt;&quot; and &quot;]]].[[[&quot; field specifiers may be used to format numeric values about a fixed decimal place marker. For example:</p>

<pre>        print form '(]]]]].[[)', &lt;&lt;EONUMS;
                   1
                   1.0
                   1.001
                   1.009
                   123.456
                   1234567
                   one two
        EONUMS
</pre>
<p>would print:</p>

<pre>        (    1.0 )
        (    1.0 )
        (    1.00)
        (    1.01)
        (  123.46)
        (#####.##)
        (?????.??)
        (?????.??)
</pre>
<p>Fractions are rounded to the specified number of places after the decimal, but only significant digits are shown. That's why, in the above example, 1 and 1.0 are formatted as &quot;1.0&quot;, whilst 1.001 is formatted as &quot;1.00&quot;.</p>
<p>You can specify that the maximal number of decimal places always be used by giving the configuration option 'numeric' a value that matches /\bAllPlaces\b/i. For example:</p>

<pre>        print form { numeric =&gt; AllPlaces },
                   '(]]]]].[[)', &lt;&lt;'EONUMS';
                   1
                   1.0
        EONUMS
</pre>
<p>would print:</p>

<pre>        (    1.00)
        (    1.00)
</pre>
<p>Note that although decimal digits are rounded to fit the specified width, the integral part of a number is never modified. If there are not enough places before the decimal place to represent the number, the entire number is replaced with hashes.</p>
<p>If a non-numeric sequence is passed as data for a numeric field, it is formatted as a series of question marks. This querulous behaviour can be changed by giving the configuration option 'numeric' a value that matches /\bSkipNaN\b/i in which case, any invalid numeric data is simply ignored. For example:</p>

<pre>        print form { numeric =&gt; 'SkipNaN' }
                   '(]]]]].[[)',
                   &lt;&lt;EONUMS;
                   1
                   two three
                   4
        EONUMS
</pre>
<p>would print:</p>

<pre>        (    1.0 )
        (    4.0 )
</pre> <h3>Filling block fields with lists of values</h3>
<p>If an argument corresponding to a field is an array reference, then &quot;form&quot; automatically joins the elements of the array into a single string, separating each element with a newline character. As a result, a call like this:</p>

<pre>        @values = qw( 1 10 100 1000 );
        print form &quot;(]]]].[[)&quot;, \@values;
</pre>
<p>will print out</p>

<pre>         (   1.00)
         (  10.00)
         ( 100.00)
         (1000.00)
</pre>
<p>as might be expected.</p>
<p>Note however that arrays must be passed by reference (so that &quot;form&quot; knows that the entire array holds data for a single field). If the previous example had not passed @values by reference:</p>

<pre>        @values = qw( 1 10 100 1000 );
        print form &quot;(]]]].[[)&quot;, @values;
</pre>
<p>the output would have been:</p>

<pre>         (   1.00)
         10
         100
         1000
</pre>
<p>This is because @values would have been interpolated into &quot;form&quot;'s argument list, so only $value[0] would have been used as the data for the initial format string. The remaining elements of @value would have been treated as separate format strings, and printed out &quot;verbatim&quot;.</p>
<p>Note too that, because arrays must be passed using a reference, their original contents are consumed by &quot;form&quot;, just like the contents of scalars passed by reference.</p>
<p>To avoid having an array consumed by &quot;form&quot;, pass it as an anonymous array:</p>

<pre>        print form &quot;(]]]].[[)&quot;, [@values];
</pre> <h3>Headers, footers, and pages</h3>
<p>The &quot;form&quot; subroutine can also insert headers, footers, and page-feeds as it formats. These features are controlled by the &quot;header&quot;, &quot;footer&quot;, &quot;pagefeed&quot;, &quot;pagelen&quot;, and &quot;pagenum&quot; options.</p>
<p>The &quot;pagenum&quot; option takes a scalar value or a reference to a scalar variable and starts page numbering at that value. If a reference to a scalar variable is specified, the value of that variable is updated as the formatting proceeds, so that the final page number is available in it after formatting. This can be useful for multi-part reports.</p>
<p>The &quot;pagelen&quot; option specifies the total number of lines in a page (including headers, footers, and page-feeds).</p>
<p>The &quot;pagewidth&quot; option specifies the total number of columns in a page.</p>
<p>If the &quot;header&quot; option is specified with a string value, that string is used as the header of every page generated. If it is specified as a reference to a subroutine, that subroutine is called at the start of every page and its return value used as the header string. When called, the subroutine is passed the current page number.</p>
<p>Likewise, if the &quot;footer&quot; option is specified with a string value, that string is used as the footer of every page generated. If it is specified as a reference to a subroutine, that subroutine is called at the <i>start</i> of every page and its return value used as the footer string. When called, the footer subroutine is passed the current page number.</p>
<p>Both the header and footer options can also be specified as hash references. In this case the hash entries for keys &quot;left&quot;, &quot;centre&quot; (or &quot;center&quot;), and &quot;right&quot; specify what is to appear on the left, centre, and right of the header/footer. The entry for the key &quot;width&quot; specifies how wide the footer is to be. If the &quot;width&quot; key is omitted, the &quot;pagewidth&quot; configuration option (which defaults to 72 characters) is used.</p>
<p>The &quot;left&quot;, &quot;centre&quot;, and &quot;right&quot; values may be literal strings, or subroutines (just as a normal header/footer specification may be.) See the second example, below.</p>
<p>Another alternative for header and footer options is to specify them as a subroutine that returns a hash reference. The subroutine is called for each page, then the resulting hash is treated like the hashes described in the preceding paragraph. See the third example, below.</p>
<p>The &quot;pagefeed&quot; option acts in exactly the same way, to produce a pagefeed which is appended after the footer. But note that the pagefeed is not counted as part of the page length.</p>
<p>All three of these page components are recomputed at the start of each new page, before the page contents are formatted (recomputing the header and footer first makes it possible to determine how many lines of data to format so as to adhere to the specified page length).</p>
<p>When the call to &quot;form&quot; is complete and the data has been fully formatted, the footer subroutine is called one last time, with an extra argument of 1. The string returned by this final call is used as the final footer.</p>
<p>So for example, a 60-line per page report, starting at page 7, with appropriate headers and footers might be set up like so:</p>

<pre>        $page = 7;
        form { header =&gt; sub { &quot;Page $_[0]\n\n&quot; },
               footer =&gt; sub { my ($pagenum, $lastpage) = @_;
                               return &quot;&quot; if $lastpage;
                               return &quot;-&quot;x50 . &quot;\n&quot;
                                             .form &quot;&gt;&quot;x50, &quot;...&quot;.($pagenum+1);
                              },
               pagefeed =&gt; &quot;\n\n&quot;,
               pagelen  =&gt; 60
               pagenum =&gt; \$page,
             },
             $template,
             @data;
</pre>
<p>Note the recursive use of &quot;form&quot; within the &quot;footer&quot; option!</p>
<p>Alternatively, to set up headers and footers such that the running head is right justified in the header and the page number is centred in the footer:</p>

<pre>        form { header =&gt; { right =&gt; &quot;Running head&quot; },
               footer =&gt; { centre =&gt; sub { &quot;Page $_[0]&quot; } },
               pagelen  =&gt; 60
             },
             $template,
             @data;
</pre>
<p>The footer in the previous example could also have been specified the other way around, as a subroutine that returns a hash (rather than a hash containing a subroutine):</p>

<pre>        form { header =&gt; { right =&gt; &quot;Running head&quot; },
               footer =&gt; sub { return {centre =&gt; &quot;Page $_[0]&quot;} },
               pagelen  =&gt; 60
             },
             $template,
             @data;
</pre> <h3>The &quot;cols&quot; option</h3>
<p>Sometimes data to be used in a &quot;form&quot; call needs to be extracted from a nested data structure. For example, whilst it's easy to print a table if you already have the data in columns:</p>

<pre>        @name  = qw(Tom Dick Harry);
        @score = qw( 88   54    99);
        @time  = qw( 15   13    18);
        print form
        '-------------------------------',
        'Name             Score     Time',
        '-------------------------------',
        '[[[[[[[[[[[[[[   |||||     ||||',
         \@name,          \@score,  \@time;
</pre>
<p>if the data is aggregrated by rows:</p>

<pre>        @data = (
            { name=&gt;'Tom',   score=&gt;88, time=&gt;15 },
            { name=&gt;'Dick',  score=&gt;54, time=&gt;13 },
            { name=&gt;'Harry', score=&gt;99, time=&gt;18 },
        );
</pre>
<p>you need to do some fancy mapping before it can be fed to &quot;form&quot;:</p>

<pre>        print form
        '-------------------------------',
        'Name             Score     Time',
        '-------------------------------',
        '[[[[[[[[[[[[[[   |||||     ||||',
        [map $$_{name},  @data],
        [map $$_{score}, @data],
        [map $$_{time} , @data];
</pre>
<p>Or you could just use the 'cols' option:</p>

<pre>        use Text::Reform qw(form columns);
        print form
        '-------------------------------',
        'Name             Score     Time',
        '-------------------------------',
        '[[[[[[[[[[[[[[   |||||     ||||',
        { cols =&gt; [qw(name score time)],
          from =&gt; \@data
        };
</pre>
<p>This option takes an array of strings that specifies the keys of the hash entries to be extracted into columns. The 'from' entry (which must be present) also takes an array, which is expected to contain a list of references to hashes. For each key specified, this option inserts into &quot;form&quot;'s argument list a reference to an array containing the entries for that key, extracted from each of the hash references supplied by 'from'. So, for example, the option:</p>

<pre>        { cols =&gt; [qw(name score time)],
          from =&gt; \@data
        }
</pre>
<p>is replaced by three array references, the first containing the 'name' entries for each hash inside @data, the second containing the 'score' entries for each hash inside @data, and the third containing the 'time' entries for each hash inside @data.</p>
<p>If, instead, you have a list of arrays containing the data:</p>

<pre>        @data = (
                # Time  Name     Score
                [ 15,   'Tom',   88 ],
                [ 13,   'Dick',  54 ],
                [ 18,   'Harry', 99 ],
        );
</pre>
<p>the 'cols' option can extract the appropriate columns for that too. You just specify the required indices, rather than keys:</p>

<pre>        print form
        '-----------------------------',   
        'Name             Score   Time',   
        '-----------------------------',   
        '[[[[[[[[[[[[[[   |||||   ||||',
        { cols =&gt; [1,2,0],
          from =&gt; \@data
        }
</pre>
<p>Note that the indices can be in any order, and the resulting arrays are returned in the same order.</p>
<p>If you need to merge columns extracted from two hierarchical data structures, just concatenate the data structures first, like so:</p>

<pre>        print form
        '---------------------------------------',   
        'Name             Score   Time   Ranking
        '---------------------------------------',   
        '[[[[[[[[[[[[[[   |||||   ||||   |||||||',
        { cols =&gt; [1,2,0],
          from =&gt; [@data, @olddata],
        }
</pre>
<p>Of course, this only works if the columns are in the same positions in both data sets (and both datasets are stored in arrays) or if the columns have the same keys (and both datasets are in hashes). If not, you would need to format each dataset separately, like so:</p>

<pre>        print form
        '-----------------------------',   
        'Name             Score   Time'
        '-----------------------------',   
        '[[[[[[[[[[[[[[   |||||   ||||',
        { cols=&gt;[1,2,0],  from=&gt;\@data },
        '[[[[[[[[[[[[[[   |||||   ||||',
        { cols=&gt;[3,8,1],  from=&gt;\@olddata },
        '[[[[[[[[[[[[[[   |||||   ||||',
        { cols=&gt;[qw(name score time)],  from=&gt;\@otherdata };
</pre> <h3>The &quot;tag&quot; sub</h3>
<p>The &quot;tag&quot; subroutine may be exported from the module. It takes two arguments: a tag specifier and a text to be entagged. The tag specifier indicates the indenting of the tag, and of the text. The sub generates an end-tag (using the usual &quot;/<i>tag</i>&quot; variant), unless an explicit end-tag is provided as the third argument.</p>
<p>The tag specifier consists of the following components (in order):</p>
<dl> 
<dt>An optional vertical spacer (zero or more whitespace-separated newlines)</dt> 
<dd>One or more whitespace characters up to a final mandatory newline. This vertical space is inserted before the tag and after the end-tag</dd> 
<dt>An optional tag indent</dt> 
<dd>Zero or more whitespace characters. Both the tag and the end-tag are indented by this whitespace.</dd> 
<dt>An optional left (opening) tag delimiter</dt> 
<dd>Zero or more non-&quot;word&quot; characters (not alphanumeric or '_'). If the opening delimiter is omitted, the character '&lt;' is used.</dd> 
<dt>A tag</dt> 
<dd>One or more &quot;word&quot; characters (alphanumeric or '_').</dd> 
<dt>Optional tag arguments</dt> 
<dd>Any number of any characters</dd> 
<dt>An optional right (closing) tag delimiter</dt> 
<dd>Zero or more non-&quot;word&quot; characters which balance some sequential portion of the opening tag delimiter. For example, if the opening delimiter is &quot;&lt;-(&quot; then any of the following are acceptible closing delimiters: &quot;)-&gt;&quot;, &quot;-&gt;&quot;, or &quot;&gt;&quot;. If the closing delimiter is omitted, the &quot;inverse&quot; of the opening delimiter is used (for example, &quot;)-&gt;&quot;),</dd> 
<dt>An optional vertical spacer (zero or more newlines)</dt> 
<dd>One or more whitespace characters up to a mandatory newline. This vertical space is inserted before and after the complete text.</dd> 
<dt>An optional text indent</dt> 
<dd>Zero or more space of tab characters. Each line of text is indented by this whitespace (in addition to the tag indent).</dd>
</dl>
<p>For example:</p>

<pre>        $text = &quot;three lines\nof tagged\ntext&quot;;
        print tag &quot;A HREF=#nextsection&quot;, $text;
</pre>
<p>prints:</p>

<pre>        &lt;A HREF=#nextsection&gt;three lines
        of tagged
        text&lt;/A&gt;
</pre>
<p>whereas:</p>

<pre>        print tag &quot;[-:GRIN&gt;&gt;&gt;\n&quot;, $text;
</pre>
<p>prints:</p>

<pre>        [-:GRIN&gt;&gt;&gt;:-]
        three lines
        of tagged
        text
        [-:/GRIN&gt;&gt;&gt;:-]
</pre>
<p>and:</p>

<pre>        print tag &quot;\n\n   &lt;BOLD&gt;\n\n   &quot;, $text, &quot;&lt;END BOLD&gt;&quot;;
</pre>
<p>prints:</p>
<p> </p>

<pre>           &lt;BOLD&gt;
              three lines
              of tagged
              text
           &lt;END BOLD&gt;
</pre>
<p> </p>
<p>(with the indicated spacing fore and aft).</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>BUGS</h2>
<p>The module uses &quot;POSIX::strtod&quot;, which may be broken under certain versions of Windows. Applying the WINDOWS_PATCH patch to Reform.pm will replace the POSIX function with a copycat subroutine.</p>
<p>There are undoubtedly serious bugs lurking somewhere in code this funky :-) Bug reports and other feedback are most welcome.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 1997-2007, Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
