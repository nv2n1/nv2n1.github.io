---
title: "Data::Printer::Theme(3)"
name: "data-printer-theme"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-printer-theme/"
description: "Data::Printer::Theme – create your own color themes for DDP!"
---

<p>Data::Printer::Theme – create your own color themes for DDP!</p> <h2>SYNOPSIS</h2>
<pre><code>    package Data::Printer::Theme::MyCustomTheme;
    sub colors {
        return {
            array       =&gt; '#aabbcc', # array index numbers
            number      =&gt; '#aabbcc', # numbers
            string      =&gt; '#aabbcc', # strings
            class       =&gt; '#aabbcc', # class names
            method      =&gt; '#aabbcc', # method names
            undef       =&gt; '#aabbcc', # the 'undef' value
            hash        =&gt; '#aabbcc', # hash keys
            regex       =&gt; '#aabbcc', # regular expressions
            code        =&gt; '#aabbcc', # code references
            glob        =&gt; '#aabbcc', # globs (usually file handles)
            vstring     =&gt; '#aabbcc', # version strings (v5.30.1, etc)
            lvalue      =&gt; '#aabbcc', # lvalue label
            format      =&gt; '#aabbcc', # format type
            true        =&gt; '#aabbcc', # boolean type (true)
            false       =&gt; '#aabbcc', # boolean type (false)
            repeated    =&gt; '#aabbcc', # references to seen values
            caller_info =&gt; '#aabbcc', # details on what's being printed
            weak        =&gt; '#aabbcc', # weak references flag
            tainted     =&gt; '#aabbcc', # tainted flag
            unicode     =&gt; '#aabbcc', # utf8 flag
            escaped     =&gt; '#aabbcc', # escaped characters (\t, \n, etc)
            brackets    =&gt; '#aabbcc', # (), {}, []
            separator   =&gt; '#aabbcc', # the "," between hash pairs, array elements, etc
            quotes      =&gt; '#aabbcc', # q(")
            unknown     =&gt; '#aabbcc', # any (potential) data type unknown to Data::Printer
        };
    }
    1;</code></pre><p>Then in your ".dataprinter" file:</p><pre><code>    theme = MyCustomTheme</code></pre><p>That's it! Alternatively, you can load it at runtime:</p><pre><code>    use DDP theme =&gt; 'MyCustomTheme';</code></pre><h2>DESCRIPTION</h2>
<p>Data::Printer colorizes your output by default. Originally, the only way to customize colors was to override the default ones. Data::Printer 1.0 introduced themes, and now you can pick a theme or create your own.</p>
<p>Data::Printer comes with several themes for you to choose from:</p>
<ul> <li>Material <i>(the default)</i></li> <li>Monokai</li> <li>Solarized</li> <li>Classic <i>(original pre-1.0 colors)</i></li>
</ul>
<p>Run &quot;examples/try_me.pl&quot; to see them in action on your own terminal!</p> <h2>CREATING YOUR THEMES</h2>
<p>A theme is a module in the &quot;Data::Printer::Theme&quot; namespace. It doesn't have to inherit or load any module. All you have to do is implement a single function, &quot;colors&quot;, that returns a hash reference where keys are the expected color labels, and values are the colors you want to use.</p>
<p>Feel free to copy &amp; paste the code from the SYNOPSIS and customize at will :)</p> <h3>Customizing Colors</h3>
<p>Setting any color to &quot;undef&quot; means <i>&quot;Don't colorize this&quot;</i>. Otherwise, the color is a string which can be one of the following:</p>
<p><i>Named colors, Term::ANSIColor style (discouraged)</i></p>
<p>Only 8 named colors are supported:</p>
<p>black, red, green, yellow, blue, magenta, cyan, white</p>
<p>and their &quot;bright_XXX&quot;, &quot;on_XXX&quot; and &quot;on_bright_XXX&quot; variants.</p>
<p>Those are provided only as backards compatibility with older versions of Data::Printer and, because of their limitation, we encourage you to try and use one of the other representations.</p>
<p><i>SGR Escape code (Terminal style)</i></p>
<p>You may provide any SGR escape sequence, and they will be honored as long as you use double quotes (e.g. &quot;\e[38;5;196m&quot;). You may use this to achieve extra control like blinking, etc. Note, however, that some terminals may not support them.</p>
<p><i>An RGB value in one of those formats (Recommended)</i></p>

<pre>    'rgb(0,255,30)'
    '#00FF3B'
</pre>
<p><b>NOTE:</b> There may not be a real 1:1 conversion between RGB and terminal colors. In those cases we use approximation to achieve the closest option.</p> <h2>SEE ALSO</h2>
<p>Data::Printer</p>
