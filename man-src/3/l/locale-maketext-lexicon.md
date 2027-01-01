---
title: "Locale::Maketext::Lexicon(3)"
name: "locale-maketext-lexicon"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-lexicon/"
description: "Locale::Maketext::Lexicon – Use other catalog formats in Maketext"
---

<p>Locale::Maketext::Lexicon – Use other catalog formats in Maketext</p> <h2>VERSION</h2>
<p>version 1.00</p> <h2>SYNOPSIS</h2>
<p>As part of a localization class, automatically glob for available lexicons:</p><pre><code>    package Hello::I18N;
    use base 'Locale::Maketext';
    use Locale::Maketext::Lexicon {
        '*' =&gt; [Gettext =&gt; '/usr/local/share/locale/*/LC_MESSAGES/hello.mo'],
        ### Uncomment to fallback when a key is missing from lexicons
        # _auto   =&gt; 1,
        ### Uncomment to decode lexicon entries into Unicode strings
        # _decode =&gt; 1,
        ### Uncomment to load and parse everything right away
        # _preload =&gt; 1,
        ### Uncomment to use %1 / %quant(%1) instead of [_1] / [quant, _1]
        # _style  =&gt; 'gettext',
    };</code></pre><p>Explicitly specify languages, during compile- or run-time:</p><pre><code>    package Hello::I18N;
    use base 'Locale::Maketext';
    use Locale::Maketext::Lexicon {
        de =&gt; [Gettext =&gt; 'hello_de.po'],
        fr =&gt; [
            Gettext =&gt; 'hello_fr.po',
            Gettext =&gt; 'local/hello/fr.po',
        ],
    };
    # ... incrementally add new lexicons
    Locale::Maketext::Lexicon-&gt;import({
        de =&gt; [Gettext =&gt; 'local/hello/de.po'],
    })</code></pre><p>Alternatively, as part of a localization subclass:</p><pre><code>    package Hello::I18N::de;
    use base 'Hello::I18N';
    use Locale::Maketext::Lexicon (Gettext =&gt; \*DATA);
    __DATA__
    # Some sample data
    msgid ""
    msgstr ""
    "Project-Id-Version: Hello 1.3.22.1\n"
    "MIME-Version: 1.0\n"
    "Content-Type: text/plain; charset=iso8859-1\n"
    "Content-Transfer-Encoding: 8bit\n"
    #: Hello.pm:10
    msgid "Hello, World!"
    msgstr "Hallo, Welt!"
    #: Hello.pm:11
    msgid "You have %quant(%1,piece) of mail."
    msgstr "Sie haben %quant(%1,Poststueck,Poststuecken)."</code></pre><h2>DESCRIPTION</h2>
<p>This module provides lexicon-handling modules to read from other localization formats, such as <i>Gettext</i>, <i>Msgcat</i>, and so on.</p>
<p>If you are unfamiliar with the concept of lexicon modules, please consult Locale::Maketext and the &quot;webl10n&quot; HTML files in the &quot;docs/&quot; directory of this module.</p>
<p>A command-line utility xgettext.pl is also installed with this module, for extracting translatable strings from source files.</p> <h3>The &quot;import&quot; function</h3>
<p>The &quot;import()&quot; function accepts two forms of arguments:</p>
<dl> 
<dt>(<i>format</i> =&gt; <i>source</i> ... )</dt> 
<dd>This form takes any number of argument pairs (usually one); <i>source</i> may be a file name, a filehandle, or an array reference. <p>For each such pair, it pass the contents specified by the second argument to <b>Locale::Maketext::Lexicon::</b><b><i>format</i></b><b></b>-&gt;parse as a plain list, and export its return value as the %Lexicon hash in the calling package.</p> <p>In the case that there are multiple such pairs, the lexicon defined by latter ones overrides earlier ones.</p> </dd> 
<dt>{ <i>language</i> =&gt; [ <i>format</i>, <i>source</i> ... ] ... }</dt> 
<dd>This form accepts a hash reference. It will export a %Lexicon into the subclasses specified by each <i>language</i>, using the process described above. It is designed to alleviate the need to set up a separate subclass for each localized language, and just use the catalog files. <p>This module will convert the <i>language</i> arguments into lowercase, and replace all &quot;-&quot; with &quot;_&quot;, so &quot;zh_TW&quot; and &quot;zh-tw&quot; will both map to the &quot;zh_tw&quot; subclass.</p> <p>If <i>language</i> begins with &quot;_&quot;, it is taken as an option that controls how lexicons are parsed. See &quot;Options&quot; for a list of available options.</p> <p>The &quot;*&quot; is a special <i>language</i>; it must be used in conjunction with a filename that also contains &quot;*&quot;; all matched files with a valid language code in the place of &quot;*&quot; will be automatically prepared as a lexicon subclass. If there is multiple &quot;*&quot; in the filename, the last one is used as the language name.</p> </dd>
</dl> <h3>Options</h3>
<dl> 
<dt>&quot;_auto&quot;</dt> 
<dd>If set to a true value, missing lookups on lexicons are handled silently, as if an &quot;Auto&quot; lexicon has been appended on all language lexicons.</dd> 
<dt>&quot;_decode&quot;</dt> 
<dd>If set to a true value, source entries will be converted into utf8-strings (available in Perl 5.6.1 or later). This feature needs the <b>Encode</b> or <b>Encode::compat</b> module. <p>Currently, only the &quot;Gettext&quot; backend supports this option.</p> </dd> 
<dt>&quot;_encoding&quot;</dt> 
<dd>This option only has effect when &quot;_decode&quot; is set to true. It specifies an encoding to store lexicon entries, instead of utf8-strings. <p>If &quot;_encoding&quot; is set to &quot;locale&quot;, the encoding from the current locale setting is used.</p> </dd> 
<dt>&quot;_preload&quot;</dt> 
<dd>By default parsing is delayed until first use of the lexicon, set this option to true value to parse it asap. Increment adding lexicons forces parsing.</dd>
</dl> <h3>Subclassing format handlers</h3>
<p>If you wish to override how sources specified in different data types are handled, please use a subclass that overrides &quot;lexicon_get_<i>TYPE</i>&quot;.</p>
<p>XXX: not documented well enough yet. Patches welcome.</p> <h2>VERSION</h2>
<p>This document describes version 0.91 of Locale::Maketext::Lexicon.</p> <h2>NOTES</h2>
<p>When you attempt to localize an entry missing in the lexicon, Maketext will throw an exception by default. To inhibit this behaviour, override the &quot;_AUTO&quot; key in your language subclasses, for example:</p>

<pre>    $Hello::I18N::en::Lexicon{_AUTO} = 1; # autocreate missing keys
</pre>
<p>If you want to implement a new &quot;Lexicon::*&quot; backend module, please note that &quot;parse()&quot; takes an array containing the <b>source strings</b> from the specified filehandle or filename, which are <i>not</i> &quot;chomp&quot;ed. Although if the source is an array reference, its elements will probably not contain any newline characters anyway.</p>
<p>The &quot;parse()&quot; function should return a hash reference, which will be assigned to the <i>typeglob</i> (*Lexicon) of the language module. All it amounts to is that if the returned reference points to a tied hash, the %Lexicon will be aliased to the same tied hash if it was not initialized previously.</p> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Jesse Vincent for suggesting this module to be written.</p>
<p>Thanks also to Sean M. Burke for coming up with <b>Locale::Maketext</b> in the first place, and encouraging me to experiment with alternative Lexicon syntaxes.</p>
<p>Thanks also to Yi Ma Mao for providing the MO file parsing subroutine, as well as inspiring me to implement file globbing and transcoding support.</p>
<p>See the <i>AUTHORS</i> file in the distribution for a list of people who have sent helpful patches, ideas or comments.</p> <h2>SEE ALSO</h2>
<p>xgettext.pl for extracting translatable strings from common template systems and perl source files.</p>
<p>Locale::Maketext, Locale::Maketext::Lexicon::Auto, Locale::Maketext::Lexicon::Gettext, Locale::Maketext::Lexicon::Msgcat, Locale::Maketext::Lexicon::Tie</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2013 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>AUTHORS</h2>
<ul> <li>Clinton Gormley &lt;drtech@cpan.org&gt;</li> <li>Audrey Tang &lt;cpan@audreyt.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by Audrey Tang.</p>
<p>This is free software, licensed under:</p>

<pre>  The MIT (X11) License
</pre>
