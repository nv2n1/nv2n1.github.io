---
title: "Locale::Po4a::Sgml(3)"
name: "locale-po4a-sgml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-sgml/"
description: "Locale::Po4a::Sgml – convert SGML documents from/to PO files"
---

<p>Locale::Po4a::Sgml – convert SGML documents from/to PO files</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>Locale::Po4a::Sgml is a module to help the translation of documentation in the SGML format into other [human] languages.</p>
<p>This module uses <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1) to parse the SGML files. Make sure it is installed. Also make sure that the DTD of the SGML files are installed in the system.</p> <h2>OPTIONS ACCEPTED BY THIS MODULE</h2>
<dl> 
<dt><b>debug</b></dt> 
<dd>Space-separated list of keywords indicating which category of extra debug messages should be shown. Possible values are: &quot;entities&quot;, &quot;generic&quot;, &quot;onsgml&quot;, &quot;refs&quot; and &quot;tag&quot;.</dd> 
<dt><b>verbose</b></dt> 
<dd>Give more information about what's going on.</dd> 
<dt><b>translate</b></dt> 
<dd>Space-separated list of extra tags (beside the DTD provided ones) whose content should form an extra msgid, i.e that should be translated.</dd> 
<dt><b>section</b></dt> 
<dd>Space-separated list of extra tags (beside the DTD provided ones) containing other tags, some of them being of category <b>translate</b>.</dd> 
<dt><b>indent</b></dt> 
<dd>Space-separated list of tags which increase the indentation level. This will affect the indentation in the resulting document.</dd> 
<dt><b>verbatim</b></dt> 
<dd>The layout within those tags should not be changed. The paragraph won't get wrapped, and no extra indentation space or new line will be added for cosmetic purpose.</dd> 
<dt><b>empty</b></dt> 
<dd>Tags not needing to be closed.</dd> 
<dt><b>ignore</b></dt> 
<dd>Tags ignored and considered as plain char data by po4a. That is to say that they can be part of an msgid. For example, &lt;b&gt; is a good candidate for this category since putting it in the <b>translate</b> section would create a msgids with only its content, (and it's usually not a whole sentence), which is bad.</dd> 
<dt><b>attributes</b></dt> 
<dd>A space-separated list of attributes that need to be translated. You can specify the attributes by their name (for example, &quot;lang&quot;), but you can also prefix it with a tag hierarchy, to specify that this attribute will only be translated when it is into the specified tag. For example: &quot;&lt;bbb&gt;&lt;aaa&gt;lang&quot; specifies that the lang attribute will only be translated if it is in an &quot;&lt;aaa&gt;&quot; tag, which is in a &quot;&lt;bbb&gt;&quot; tag. The tag names are actually regular expressions so you can also write things like &quot;&lt;aaa|bbb&gt;lang&quot; to only translate &quot;lang&quot; attributes that are in an &quot;&lt;aaa&gt;&quot; or a &quot;&lt;bbb&gt;&quot; tag.</dd> 
<dt><b>qualify</b></dt> 
<dd>A space-separated list of attributes for which the translation must be qualified by the attribute name, i.e. the text extracted for the translation will include both the attributes name and it's value. e.g. for a tag like &quot;&lt;aaa lang_en=&quot;foo&quot;&gt;&quot; translators will be presented with the string &quot;lang_en=&quot;foo&quot;&quot;. Note that this also automatically adds the given attribute into the <b>attributes</b> list too.</dd> 
<dt><b>force</b></dt> 
<dd>Proceed even if the DTD is unknown or if <b>onsgmls</b> finds errors in the input file.</dd> 
<dt><b>include-all</b></dt> 
<dd>By default, msgids containing only one entity (like &quot;&amp;version;&quot;) are skipped for the translators' comfort. Activating this option prevents this optimisation. It can be useful if the document contains a construction like &quot;&lt;title&gt;&amp;Aacute;&lt;/title&gt;&quot;, even if I doubt such things to ever happen...</dd> 
<dt><b>ignore-inclusion</b></dt> 
<dd>Space-separated list of entities that won't be inlined. Use this option with caution: it may cause <b>onsgmls</b> (used internally) to add tags and render the output document invalid.</dd>
</dl> <h2>STATUS OF THIS MODULE</h2>
<p>The result is perfect. I.e., the generated documents are exactly the same as the originals. But there are still some problems:</p>
<ul> <li>The error output of <b>onsgmls</b> is redirected to /dev/null by default, which is clearly bad. I don't know how to avoid that. <p>The problem is that I have to &quot;protect&quot; the conditional inclusions (i.e. the &quot;&lt;! [ %foo [&quot; and &quot;]]&gt;&quot; stuff) from <b>onsgmls</b>. Otherwise <b>onsgmls</b> eats them, and I don't know how to restore them in the final document. To prevent that, I rewrite them to &quot;{PO4A-beg-foo}&quot; and &quot;{PO4A-end}&quot;.</p> <p>The problem with this is that the &quot;{PO4A-end}&quot; and such I add are invalid in the document (not in a &lt;p&gt; tag or so).</p> <p>If you want to view the <b>onsgmls</b> output, just add the following to your command line (or po4a configuration line):</p>  <pre>  -o debug=onsgmls
    </pre> </li> <li>It does work only with the DebianDoc and DocBook DTD. Adding support for a new DTD should be very easy. The mechanism is the same for every DTD, you just have to give a list of the existing tags and some of their characteristics. <p>I agree, this needs some more documentation, but it is still considered as beta, and I hate to document stuff which may/will change.</p> </li> <li>Warning, support for DTDs is quite experimental. I did not read any reference manual to find the definition of every tag. I did add tag definition to the module 'till it works for some documents I found on the net. If your document use more tags than mine, it won't work. But as I said above, fixing that should be quite easy. <p>I did test DocBook against the SAG (System Administrator Guide) only, but this document is quite big, and should use most of the DocBook specificities.</p> <p>For DebianDoc, I tested some of the manuals from the DDP, but not all yet.</p> </li> <li>In case of file inclusion, string reference of messages in PO files (i.e. lines like &quot;#: en/titletoc.sgml:9460&quot;) will be wrong. <p>This is because I preprocess the file to protect the conditional inclusion (i.e. the &quot;&lt;! [ %foo [&quot; and &quot;]]&gt;&quot; stuff) and some entities (like &quot;&amp;version;&quot;) from <b>onsgmls</b> because I want them verbatim to the generated document. For that, I make a temp copy of the input file and do all the changes I want to this before passing it to <b>onsgmls</b> for parsing.</p> <p>So that it works, I replace the entities asking for a file inclusion by the content of the given file (so that I can protect what needs to be in a subfile also). But nothing is done so far to correct the references (i.e., filename and line number) afterward. I'm not sure what the best thing to do is.</p> </li>
</ul> <h2>AUTHORS</h2>
<p>This module is an adapted version of sgmlspl (SGML postprocessor for the ONSGMLS parser) which was:</p>

<pre> Copyright © 1995 David Megginson &lt;dmeggins@aix1.uottawa.ca&gt;
</pre>
<p>The adaptation for po4a was done by:</p>

<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Martin Quinson (mquinson#debian.org)
</pre> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright © 1995 David Megginson &lt;dmeggins@aix1.uottawa.ca&gt;.
 Copyright © 2002-2005 SPI, Inc.
</pre>
<p>This program is free software; you may redistribute it and/or modify it under the terms of GPL v2.0 or later (see the COPYING file).</p>
