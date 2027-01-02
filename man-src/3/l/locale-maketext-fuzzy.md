---
title: "Locale::Maketext::Fuzzy(3)"
name: "locale-maketext-fuzzy"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-fuzzy/"
description: "Locale::Maketext::Fuzzy – Maketext from already interpolated strings"
---

<p>Locale::Maketext::Fuzzy – Maketext from already interpolated strings</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::L10N;
    use base 'Locale::Maketext::Fuzzy'; # instead of Locale::Maketext
    package MyApp::L10N::de;
    use base 'MyApp::L10N';
    our %Lexicon = (
        # Exact match should always be preferred if possible
        "0 camels were released."
            =&gt; "Exact match",
        # Fuzzy match candidate
        "[quant,_1,camel was,camels were] released."
            =&gt; "[quant,_1,Kamel wurde,Kamele wurden] freigegeben.",
        # This could also match fuzzily, but is less preferred
        "[_2] released[_1]"
            =&gt; "[_1][_2] ist frei[_1]",
    );
    package main;
    my $lh = MyApp::L10N-&gt;get_handle('de');
    # All -&gt;maketext calls below will become -&gt;maketext_fuzzy instead
    $lh-&gt;override_maketext(1);
    # This prints "Exact match"
    print $lh-&gt;maketext('0 camels were released.');
    # "1 Kamel wurde freigegeben." -- quant() gets 1
    print $lh-&gt;maketext('1 camel was released.');
    # "2 Kamele wurden freigegeben." -- quant() gets 2
    print $lh-&gt;maketext('2 camels were released.');
    # "3 Kamele wurden freigegeben." -- parameters are ignored
    print $lh-&gt;maketext('3 released.');
    # "4 Kamele wurden freigegeben." -- normal usage
    print $lh-&gt;maketext('[*,_1,camel was,camels were] released.', 4);
    # "!Perl ist frei!" -- matches the broader one
    # Note that the sequence ([_2] before [_1]) is preserved
    print $lh-&gt;maketext('Perl released!');</code></pre><h2>DESCRIPTION</h2>
<p>This module is a subclass of &quot;Locale::Maketext&quot;, with additional support for localizing messages that already contains interpolated variables.</p>
<p>This is most useful when the messages are returned by external sources -- for example, to match &quot;dir: command not found&quot; against &quot;[_1]: command not found&quot;.</p>
<p>Of course, this module is also useful if you're simply too lazy to use the</p>

<pre>    $lh-&gt;maketext(&quot;[quant,_1,file,files] deleted.&quot;, $count);
</pre>
<p>syntax, but wish to write</p>

<pre>    $lh-&gt;maketext_fuzzy(&quot;$count files deleted&quot;);
</pre>
<p>instead, and have the correct plural form figured out automatically.</p>
<p>If &quot;maketext_fuzzy&quot; seems too long to type for you, this module also provides a &quot;override_maketext&quot; method to turn <i>all</i> &quot;maketext&quot; calls into &quot;maketext_fuzzy&quot; calls.</p> <h2>METHODS</h2> <h3>$lh-&gt;maketext_fuzzy(<i>key</i>[, <i>parameters...</i>]);</h3>
<p>That method takes exactly the same arguments as the &quot;maketext&quot; method of &quot;Locale::Maketext&quot;.</p>
<p>If <i>key</i> is found in lexicons, it is applied in the same way as &quot;maketext&quot;. Otherwise, it looks at all lexicon entries that could possibly yield <i>key</i>, by turning &quot;[...]&quot; sequences into &quot;(.*?)&quot; and match the resulting regular expression against <i>key</i>.</p>
<p>Once it finds all candidate entries, the longest one replaces the <i>key</i> for the real &quot;maketext&quot; call. Variables matched by its bracket sequences ($1, $2...) are placed before <i>parameters</i>; the order of variables in the matched entry are correctly preserved.</p>
<p>For example, if the matched entry in %Lexicon is &quot;Test [_1]&quot;, this call:</p>

<pre>    $fh-&gt;maketext_fuzzy(&quot;Test string&quot;, &quot;param&quot;);
</pre>
<p>is equivalent to this:</p>

<pre>    $fh-&gt;maketext(&quot;Test [_1]&quot;, &quot;string&quot;, &quot;param&quot;);
</pre>
<p>However, most of the time you won't need to supply <i>parameters</i> to a &quot;maketext_fuzzy&quot; call, since all parameters are already interpolated into the string.</p> <h3>$lh-&gt;override_maketext([<i>flag</i>]);</h3>
<p>If <i>flag</i> is true, this accessor method turns &quot;$lh-&gt;maketext&quot; into an alias for &quot;$lh-&gt;maketext_fuzzy&quot;, so all consecutive &quot;maketext&quot; calls in the $lh's packages are automatically fuzzy. A false <i>flag</i> restores the original behaviour. If the flag is not specified, returns the current status of override; the default is 0 (no overriding).</p>
<p>Note that this call only modifies the symbol table of the <i>language</i> <i>class</i> that $lh belongs to, so other languages are not affected. If you want to override all language handles in a certain application, try this:</p>

<pre>    MyApp::L10N-&gt;override_maketext(1);
</pre> <h2>CAVEATS</h2>
<ul> <li>The &quot;longer is better&quot; heuristic to determine the best match is reasonably good, but could certainly be improved.</li> <li>Currently, &quot;[quant,_1,file] deleted&quot; won't match &quot;3 files deleted&quot;; you'll have to write &quot;[quant,_1,file,files] deleted&quot; instead, or simply use &quot;[_1] file deleted&quot; as the lexicon key and put the correct plural form handling into the corresponding value.</li> <li>When used in combination with &quot;Locale::Maketext::Lexicon&quot;'s &quot;Tie&quot; backend, all keys would be iterated over each time a fuzzy match is performed, and may cause serious speed penalty. Patches welcome.</li>
</ul> <h2>SEE ALSO</h2>
<p>Locale::Maketext, Locale::Maketext::Lexicon</p> <h2>HISTORY</h2>
<p>This particular module was written to facilitate an <i>auto-extraction</i> layer for Slashcode's <i>Template Toolkit</i> provider, based on &quot;HTML::Parser&quot; and &quot;Template::Parser&quot;. It would work like this:</p>

<pre>    Input | &lt;B&gt;from the [% story.dept %] dept.&lt;/B&gt;
    Output| &lt;B&gt;[%|loc( story.dept )%]from the [_1] dept.[%END%]&lt;/B&gt;
</pre>
<p>Now, this layer suffers from the same linguistic problems as an ordinary &quot;Msgcat&quot; or &quot;Gettext&quot; framework does -- what if we want to make ordinals from &quot;[% story.dept %]&quot; (i.e. &quot;from the 3rd dept.&quot;), or expand the &quot;dept.&quot; to &quot;department&quot; / &quot;departments&quot;?</p>
<p>The same problem occurred in RT's web interface, where it had to localize messages returned by external modules, which may already contain interpolated variables, e.g. &quot;Successfully deleted 7 ticket(s) in 'c:\temp'.&quot;.</p>
<p>Since I didn't have the time to refactor &quot;DBI&quot; and &quot;DBI::SearchBuilder&quot;, I devised a &quot;loc_match&quot; method to pre-process their messages into one of the <i>candidate strings</i>, then applied the matched string to &quot;maketext&quot;.</p>
<p>Afterwards, I realized that instead of preparing a set of candidate strings, I could actually match against the original <i>lexicon file</i> (i.e. PO files via &quot;Locale::Maketext::Lexicon&quot;). This is how &quot;Locale::Maketext::Fuzzy&quot; was born.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>CC0 1.0 Universal</h2>
<p>To the extent possible under law, 唐鳳 has waived all copyright and related or neighboring rights to Locale-Maketext-Fuzzy.</p>
<p>This work is published from Taiwan.</p>
<p>&lt;http://creativecommons.org/publicdomain/zero/1.0&gt;</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 318:</dt> 
<dd>Non-ASCII character seen before =encoding in '唐鳳'. Assuming UTF-8</dd>
</dl>
