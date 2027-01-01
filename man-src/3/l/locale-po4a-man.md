---
title: "Locale::Po4a::Man(3)"
name: "locale-po4a-man"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-man/"
description: "Locale::Po4a::Man – convert manual pages from/to PO files"
---

<p>Locale::Po4a::Man – convert manual pages from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Man is a module to help the translation of documentation in the nroff format (the language of manual pages) into other [human] languages.</p> <h2>TRANSLATING WITH PO4A::MAN</h2>
<p>This module tries pretty hard to make translator's life easier. For that, the text presented to translators isn't a verbatim copy of the text found in the man page. Indeed, the cruder parts of the nroff format are hidden, so that translators can't mess up with them.</p> <h3>Text wrapping</h3>
<p>Unindented paragraphs are automatically rewrapped for the translator. This can lead to some minor difference in the generated output, since the rewrapping rules used by groff aren't very clear. For example, two spaces after a parenthesis are sometimes preserved.</p>
<p>Anyway, the difference will only be about the position of the extra spaces in wrapped paragraph, and I think it's worth.</p> <h3>Font specification</h3>
<p>The first change is about font change specifications. In nroff, there are several ways to specify if a given word should be written in small, bold or italics. In the text to translate, there is only one way, borrowed from the POD (Perl online documentation) format:</p>
<dl> 
<dt>I&lt;text&gt; -- italic text</dt> 
<dd>equivalent to \fItext\fP or &quot;.I text&quot;</dd> 
<dt>B&lt;text&gt; -- bold text</dt> 
<dd>equivalent to \fBtext\fP or &quot;.B text&quot;</dd> 
<dt>R&lt;text&gt; -- roman text</dt> 
<dd>equivalent to \fRtext\fP</dd> 
<dt>CW&lt;text&gt; -- constant width text</dt> 
<dd>equivalent to \f(CWtext\fP or &quot;.CW text&quot;</dd>
</dl>
<p>Remark: The CW face is not available for all groff devices. It is not recommended to use it. It is provided for your convenience.</p> <h3>Automatic characters transliteration</h3>
<p>Po4a automatically transliterate some characters to ease the translation or the review of the translation. Here is the list of the transliterations:</p>
<dl> 
<dt>hyphens</dt> 
<dd>Hyphens (-) and minus signs (\-) in man pages are all transliterated as simple dashes (-) in the PO file. Then all dash are transliterated into roff minus signs (\-) when the translation is inserted into the output document. <p>Translators can force an hyphen by using the roff glyph '\[hy]' in their translations.</p> </dd> 
<dt>non-breaking spaces</dt> 
<dd>Translators can use non-breaking spaces in their translations. These non-breaking spaces (0xA0 in latin1) will be transliterated into a roff non-breaking space ('\ ').</dd> 
<dt>quotes transliterations</dt> 
<dd>`` and '' are respectively tranliterated into \*(lq and \*(rq. <p>To avoid these transliterations, translators can insert a zero width roff character (i.e., using `\&amp;` or '\&amp;' respectively).</p> </dd>
</dl> <h3>Putting '&lt;' and '&gt;' in translations</h3>
<p>Since these chars are used to delimit parts under font modification, you can't use them verbatim. Use E&lt;lt&gt; and E&lt;gt&gt; instead (as in POD, one more time).</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<p>These are this module's particular options:</p>
<dl> 
<dt><b>debug</b></dt> 
<dd>Activate debugging for some internal mechanisms of this module. Use the source to see which parts can be debugged.</dd> 
<dt><b>verbose</b></dt> 
<dd>Increase verbosity.</dd> 
<dt><b>groff_code</b></dt> 
<dd>This option controls the behavior of the module when it encounter a .de, .ie or .if section. It can take the following values:</dd>
</dl> <dl> 
<dt><i>fail</i></dt> 
<dd>This is the default value. The module will fail when a .de, .ie or .if section is encountered.</dd> 
<dt><i>verbatim</i></dt> 
<dd>Indicates that the .de, .ie or .if sections must be copied as is from the original to the translated document.</dd> 
<dt><i>translate</i></dt> 
<dd>Indicates that the .de, .ie or .if sections will be proposed for the translation. You should only use this option if a translatable string is contained in one of these section. Otherwise, <i>verbatim</i> should be preferred.</dd>
</dl> 
<dl> 
<dt><b>generated</b></dt> 
<dd>This option specifies that the file was generated, and that po4a should not try to detect if the man pages was generated from another format. This option is mandatory to use po4a on generated man pages. Note that translating generated pages instead of sources ones is often more fragile, and thus a bad idea.</dd> 
<dt><b>mdoc</b></dt> 
<dd>This option is only useful for mdoc pages. <p>It selects a stricter support of the mdoc format by telling po4a not to translate the 'NAME' section. mdoc pages whose 'NAME' section is translated won't generate any header or footer.</p> <p>According to the groff_mdoc page, the NAME, SYNOPSIS and DESCRIPTION sections are mandatory. There are no known issues with translated SYNOPSIS or DESCRIPTION section, but you can also specify these sections this way: <br/> -o mdoc=NAME,SYNOPSIS,DESCRIPTION</p> <p>This mdoc issue can also be solved with an addendum like this one: <br/> PO4A-HEADER:mode=before;position=^.Dd <br/> .TH DOCUMENT_TITLE 1 &quot;Month day, year&quot; OS &quot;Section Name&quot;</p> </dd>
</dl>
<p>The following options specify the behavior of a user-defined macro (with a .de request), or of a classical macro that is not supported by po4a. They take as argument a comma-separated list of macros. For example:</p>

<pre> -o noarg=FO,OB,AR -o translate_joined=BA,ZQ,UX
</pre>
<p>Note: if a macro is not supported by po4a and if you consider that it is a standard roff macro, you should submit it to the po4a development team.</p>
<dl> 
<dt><b>untranslated</b></dt> 
<dd><b>untranslated</b> indicates that this macro (at its arguments) don't have to be translated.</dd> 
<dt><b>noarg</b></dt> 
<dd><b>noarg</b> is like <b>untranslated</b>, except that po4a will verify that no argument is added to this macro.</dd> 
<dt><b>translate_joined</b></dt> 
<dd><b>translate_joined</b> indicates that po4a must propose to translate the arguments of the macro.</dd> 
<dt><b>translate_each</b></dt> 
<dd>With <b>translate_each</b>, the arguments will also be proposed for the translation, except that each one will be translated separately.</dd> 
<dt><b>no_wrap</b></dt> 
<dd>This option takes as argument a list of comma-separated couples <i>begin</i>:<i>end</i>, where <i>begin</i> and <i>end</i> are commands that delimit the begin and end of a section that should not be rewrapped. <p>Note: no test is done to ensure that an <i>end</i> command matches its <i>begin</i> command; any ending command stop the no_wrap mode. If you have a <i>begin</i> (respectively <i>end</i>) macro that has no <i>end</i> (respectively <i>begin</i>), you can specify an existing <i>end</i> (like fi) or <i>begin</i> (like nf) as a counterpart. These macros (and their arguments) won't be translated.</p> </dd> 
<dt><b>inline</b></dt> 
<dd>This option specifies a list of comma-separated macros that must not split the current paragraph. The string to translate will then contain <i>foo &lt;.bar baz qux&gt; quux</i>, where <i>bar</i> is the command that should be inlined, and <i>baz qux</i> its arguments.</dd> 
<dt><b>unknown_macros</b></dt> 
<dd>This option indicates how po4a should behave when an unknown macro is found. By default, po4a fails with a warning. It can take the following values: <b>failed</b> (the default value), <b>untranslated</b>, <b>noarg</b>, <b>translate_joined</b>, or <b>translate_each</b> (see above for an explanation of these values).</dd>
</dl> <h2>AUTHORING MAN PAGES COMPLIANT WITH PO4A::MAN</h2>
<p>This module is still very limited, and will always be, because it's not a real nroff interpreter. It would be possible to do a real nroff interpreter, to allow authors to use all the existing macros, or even to define new ones in their pages, but we didn't want to. It would be too difficult, and we thought it wasn't necessary. We do think that if manpages' authors want to see their productions translated, they may have to adapt to ease the work of translators.</p>
<p>So, the man parser implemented in po4a have some known limitations we are not really inclined to correct, and which will constitute some pitfalls you'll have to avoid if you want to see translators taking care of your documentation.</p> <h3>Don't program in nroff</h3>
<p>nroff is a complete programming language, with macro definition, conditionals and so on. Since this parser isn't a fully featured nroff interpreter, it will fail on pages using these facilities (There are about 200 such pages on my box).</p> <h3>Use the plain macro set</h3>
<p>There are still some macros which are not supported by po4a::man. This is only because I failed to find any documentation about them. Here is the list of unsupported macros used on my box. Note that this list isn't exhaustive since the program fails on the first encountered unsupported macro. If you have any information about some of these macros, I'll happily add support for them. Because of these macros, about 250 pages on my box are inaccessible to po4a::man.</p>

<pre> ..               .&quot;              .AT             .b              .bank
 .BE              ..br            .Bu             .BUGS           .BY
 .ce              .dbmmanage      .do                             .En
 .EP              .EX             .Fi             .hw             .i
 .Id              .l              .LO             .mf
 .N               .na             .NF             .nh             .nl
 .Nm              .ns             .NXR            .OPTIONS        .PB
 .pp              .PR             .PRE            .PU             .REq
 .RH              .rn             .S&lt;             .sh             .SI
 .splitfont       .Sx             .T              .TF             .The
 .TT              .UC             .ul             .Vb             .zZ
</pre> <h3>Hiding text from po4a</h3>
<p>Sometimes, the author knows that some parts are not translatable, and should not be extracted by po4a. For example, an option may accept an <i>other</i> argument, and <i>other</i> may also appear as the last item of a list. In the first case, <i>other</i> should be not be translatable. And in the second case, <i>other</i> should be translated.</p>
<p>In such case, the author can avoid po4a to extract some strings, using some special groff constructs:</p>

<pre> .if !'po4a'hide' .B other
</pre>
<p>(this will require the <b>-o groff_code=verbatim</b> option)</p>
<p>A new macro can also be defined to automate this: <br/> .de IR_untranslated <br/> . IR \\$@ <br/> ..</p>

<pre> .IR_untranslated \-q &quot;, &quot; \-\-quiet
</pre>
<p>(this will require the options <b>-o groff_code=verbatim</b> and <b>-o untranslated=IR_untranslated</b>; with this construct, the <b>.if</b> <b>!'po4a'hide'</b> conditional is not strictly needed since po4a will not parse the internal of the macro definition)</p>
<p>or using an alias: <br/> .als IR_untranslated IR</p>

<pre> .IR_untranslated \-q &quot;, &quot; \-\-quiet
</pre>
<p>This will require the <b>-o untranslated=als,IR_untranslated</b> option.</p> <h3>Conclusion</h3>
<p>To summarise this section, keep simple, and don't try to be clever while authoring your man pages. A lot of things are possible in nroff, and not supported by this parser. For example, don't try to mess with \c to interrupt the text processing (like 40 pages on my box do). Or, be sure to put the macro arguments on the same line that the macro itself. I know that it's valid in nroff, but would complicate too much the parser to be handled.</p>
<p>Of course, another possibility is to use another format, more translator friendly (like POD using po4a::pod, or one of the XML family like SGML), but thanks to po4a::man it isn't needed anymore. That being said, if the source format of your documentation is POD, or XML, it may be clever to translate the source format and not this generated one. In most cases, po4a::man will detect generated pages and issue a warning. It will even refuse to process POD generated pages, because those pages are perfectly handled by po4a::pod, and because their nroff counterpart defines a lot of new macros I didn't want to write support for. On my box, 1432 of the 4323 pages are generated from POD and will be ignored by po4a::man.</p>
<p>In most cases, po4a::man will detect the problem and refuse to process the page, issuing an adapted message. In some rare cases, the program will complete without warning, but the output will be wrong. Such cases are called &quot;bugs&quot; ;) If you encounter such case, be sure to report this, along with a fix when possible…</p> <h2>STATUS OF THIS MODULE</h2>
<p>This module can be used for most of the existing man pages.</p>
<p>Some tests are regularly run on Linux boxes:</p>
<ul> <li>one third of the pages are refused because they were generated from another format supported by po4a (e.g. POD or SGML).</li> <li>10% of the remaining pages are rejected with an error (e.g. a groff macro is not supported).</li> <li>Then, less than 1% of the pages are accepted silently by po4a, but with significant issues (i.e. missing words, or new words inserted)</li> <li>The other pages are usually handled without differences more important than spacing differences or line rewrapped (font issues in less than 10% of the processed pages).</li>
</ul> <h2>SEE ALSO</h2>
<p><b>Locale::Po4a::Pod</b>(3pm), <b>Locale::Po4a::TransTractor</b>(3pm), <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7)</p> <h2>AUTHORS</h2>
<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Nicolas François &lt;nicolas.francois@centraliens.net&gt;
 Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2008 SPI, Inc.</p>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
