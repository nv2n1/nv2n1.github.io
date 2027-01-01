---
title: "LaTeX::ToUnicode(3)"
name: "latex-tounicode"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latex-tounicode/"
description: "LaTeX::ToUnicode – Convert LaTeX commands to Unicode"
---

<p>LaTeX::ToUnicode – Convert LaTeX commands to Unicode</p> <h2>VERSION</h2>
<p>version 1.93</p> <h2>SYNOPSIS</h2>
<pre><code>  use LaTeX::ToUnicode qw( convert debuglevel $endcw );
  # simple examples:
  convert( '{\"a}'              ) eq 'ä';      # true
  convert( '{\"a}', entities=&gt;1 ) eq '&amp;#00EF;'; # true
  convert( '"a', german=&gt;1      ) eq 'ä';      # true, `german' package syntax
  convert( '"a',                ) eq '"a';      # false, not enabled by default
  
  # more generally:
  my $latexstr;
  my $unistr = convert($latexstr);  # get literal (binary) Unicode characters
  my $entstr = convert($latexstr, entities=&gt;1);          # get &amp;#xUUUU;
  
  my $htmstr = convert($latexstr, entities=&gt;1, html=&gt;1); # also html markup
  
  my $unistr = convert($latexstr, hook=&gt;\&amp;my_hook); # user-defined hook
  
  # if nonzero, dumps various info; perhaps other levels in the future.
  LaTeX::ToUnicode::debuglevel($verbose);
  # regexp for terminating TeX control words, e.g., in hooks.
  my $endcw = $LaTeX::ToUnicode::endcw;
  $string =~ s/\\newline$endcw/ /g; # translate \newline to space</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a method to convert LaTeX markups for accents etc. into their Unicode equivalents. It translates some commands for special characters or accents into their Unicode (or HTML) equivalents and removes formatting commands. It is not at all bulletproof or complete.</p>
<p>This module is intended to convert fragments of LaTeX source, such as bibliography entries and abstracts, into plain text (or, optionally, simplistic HTML). It is not a document conversion system. Math, tables, figures, sectioning, etc., are not handled in any way, and mostly left in their TeX form in the output. The translations assume standard LaTeX meanings for characters and control sequences; macros in the input are not considered.</p>
<p>The aim for all the output is utter simplicity and minimalism, not faithful translation. For example, although Unicode has a code point for a thin space, the LaTeX &quot;\thinspace&quot; (etc.) command is translated to the empty string; such spacing refinements desirable in the TeX output are, in our experience, generally not desired in the HTML output from this tool.</p>
<p>As another example, TeX &quot;%&quot; comments are not removed, even on lines by themselves, because they may be inside verbatim blocks, and we don't attempt to keep any such context. In practice, TeX comments are rare in the text fragments intended to be handled, so removing them in advance has not been a great burden.</p>
<p>As another example, LaTeX ties, &quot;~&quot; characters, are replaced with normal spaces (exception: unless they follow a &quot;/&quot; character or at the beginning of a line, when they're assumed to be part of a url or a pathname), rather than a no-break space character, because in our experience most ties intended for the TeX output would just cause trouble in plain text or HTML.</p>
<p>Regarding normal whitespace: all leading and trailing horizontal whitespace (that is, SPC and TAB) is removed. All internal horizontal whitespace sequences are collapsed to a single space.</p>
<p>After the conversions, all brace characters (&quot;{}&quot;) are simply removed from the returned string. This turns out to be a significant convenience in practice, since many LaTeX commands which take arguments don't need to do anything for our purposes except output the argument.</p>
<p>On the other hand, backslashes are not removed. This is so the caller can check for &quot;\\&quot; and thus discover untranslated commands. Of course there are many other constructs that might not be translated, or translated wrongly. There is no escaping the need to carefully look at the output.</p>
<p>Suggestions and bug reports are welcome for practical needs; we know full well that there are hundreds of commands not handled that could be. Virtually all the behavior mentioned here would be easily made customizable, if there is a need to do so.</p> <h2>FUNCTIONS</h2> <h3>convert( $latex_string, %options )</h3>
<p>Convert the text in $latex_string into a plain(er) Unicode string. Escape sequences for accented and special characters (e.g., &quot;\i&quot;, &quot;\&quot;a&quot;, ...) are converted. A few basic formatting commands (e.g., &quot;{\it ...}&quot;) are removed. See the LaTeX::ToUnicode::Tables submodule for the full conversion tables.</p>
<p>These keys are recognized in %options:</p>
<dl> 
<dt>&quot;entities&quot;</dt> 
<dd>Output &quot;&amp;#xUUUU;&quot; entities (valid in XML); in this case, also convert the &lt;, &gt;, &quot;&amp;&quot; metacharacters to entities. Recognized non-ASCII Unicode characters in the original input are also converted to entities, not only the translations from TeX commands. <p>The default is to output literal (binary) Unicode characters, and not change any metacharacters.</p> </dd> 
<dt>&quot;german&quot;</dt> 
<dd>If this option is set, the commands introduced by the package `german' (e.g. &quot;&quot;a&quot; eq &quot;ä&quot;, note the missing backslash) are also handled.</dd> 
<dt>&quot;html&quot;</dt> 
<dd>If this option is set, the output is simplistic html rather than plain text. This affects only a few things: 1) the output of urls from &quot;\url&quot; and &quot;\href&quot;; 2) the output of markup commands like &quot;\textbf&quot; (but nested markup commands don't work); 3) two other random commands, &quot;\enquote&quot; and &quot;\path&quot;, because they are needed.</dd> 
<dt>&quot;hook&quot;</dt> 
<dd>The value must be a function that takes two arguments and returns a string. The first argument is the incoming string (may be multiple lines), and the second argument is a hash reference of options, exactly what was passed to this &quot;convert&quot; function. Thus the hook can detect whether html is needed. <p>The hook is called (almost) right away, before any of the other conversions have taken place. That way the hook can make use of the predefined conversions instead of repeating them. The only changes made to the input string before the hook is called are trivial: leading and trailing whitespace (space and tab) on each line are removed, and, for HTML output, incoming ampersand, less-than, and greater-than characters are replaced with their entities.</p> <p>Any substitutions that result in Unicode code points must use &quot;\\x{nnnn}&quot; on the right hand side: that's two backslashes and a four-digit hex number.</p> <p>As an example, here is a skeleton of the hook function for TUGboat:</p>  <pre>  sub LaTeX_ToUnicode_convert_hook {
    my ($string,$options) = @_;
    my $endcw = $LaTeX::ToUnicode::endcw;
    die &quot;no endcw regexp in LaTeX::ToUnicode??&quot; if ! $endcw;
    ...
    $string =~ s/\\newline$endcw/ /g;
    # TUB's \acro{} takes an argument, but we do nothing with it.
    # The braces will be removed by convert().
    $string =~ s/\\acro$endcw//g;
    ...
    $string =~ s/\\CTAN$endcw/CTAN/g;
    $string =~ s/\\Dash$endcw/\\x{2014}/g; # em dash; replacement is string
    ...
    # ignore \begin{abstract} and \end{abstract} commands.
    $string =~ s,\\(begin|end)$endcw\{abstract\}\s*,,g;
    # Output for our url abbreviations, and other commands, depends on
    # whether we're generating plain text or HTML.
    if ($options-&gt;{html}) {
        # HTML.
        # \tbsurl{URLBASE} -&gt; &lt;a href=&quot;https://URLBASE&quot;&gt;URLBASE&lt;/a&gt;
        $string =~ s,\\tbsurl$endcw\{([^}]*)\}
                    ,&lt;a href=&quot;https://$1&quot;&gt;$1&lt;/a&gt;,gx;
        ...
        # varepsilon, and no line break at hyphen.
        $string =~ s,\\eTeX$endcw,\\x{03B5}&lt;nobr&gt;-&lt;/nobr&gt;TeX,g;
    } else {
        # for plain text, we can just prepend the protocol://.
        $string =~ s,\\tbsurl$endcw,https://,g;
        ...
        $string =~ s,\\eTeX$endcw,\\x{03B5}-TeX,g;
    }
    ...
    return $string;
  }
    </pre> <p>As shown here for &quot;\eTeX&quot; (an abbreviation macro defined in the TUGboat style files), if markup is desired in the output, the substitutions must be different for HTML and plain text. Otherwise, the desired HTML markup is transliterated as if it were plain text. Or else the translations must be extended so that TeX markup can be used on the rhs to be replaced with the desired HTML (&quot;&amp;lt;nobr&amp;gt;&quot; in this case).</p> <p>For the full definition (and plenty of additional information), see the file &quot;ltx2crossrefxml-tugboat.cfg&quot; in the TUGboat source repository at &lt;https://github.com/TeXUsersGroup/tugboat/tree/trunk/capsules/crossref&gt;.</p> <p>The hook function is specified in the convert() call like this:</p>  <pre>  LaTeX::ToUnicode::convert(..., { hook =&gt; \&amp;LaTeX_ToUnicode_convert_hook })
    </pre> </dd>
</dl> <h3>debuglevel( $level )</h3>
<p>Output debugging information if $level is nonzero.</p> <h3>$endcw</h3>
<p>A predefined regexp for terminating TeX control words (not control symbols!). Can be used in, for example, hook functions:</p>

<pre>  my $endcw = $LaTeX::ToUnicode::endcw;
  $string =~ s/\\newline$endcw/ /g; # translate \newline to space
</pre>
<p>It's defined as follows:</p>

<pre>  our $endcw = qr/(?&lt;=[a-zA-Z])(?=[^a-zA-Z]|$)\s*/;
</pre>
<p>That is, look behind for an alphabetic character, then look ahead for a non-alphabetic character (or end of line), then consume whitespace. Fingers crossed.</p> <h2>AUTHOR</h2>
<p>Gerhard Gossen &lt;gerhard.gossen@googlemail.com&gt;, Boris Veytsman &lt;boris@varphi.com&gt;, Karl Berry &lt;karl@freefriends.org&gt;</p>
<p>&lt;https://github.com/borisveytsman/bibtexperllibs&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010-2026 Gerhard Gossen, Boris Veytsman, Karl Berry</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl5 programming language system itself.</p>
