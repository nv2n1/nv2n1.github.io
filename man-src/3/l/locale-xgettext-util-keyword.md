---
title: "Locale::XGettext::Util::Keyword(3)"
name: "locale-xgettext-util-keyword"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-xgettext-util-keyword/"
description: "Locale::XGettext::Util::Keyword – A Keyword Used By xgettext"
---

<p>Locale::XGettext::Util::Keyword – A Keyword Used By xgettext</p> <h2>SYNOPSIS</h2>
<pre><code>    use Locale::XGettext::Util::Keyword;
    $keyword = Locale::XGettext::Keyword-&gt;new('npcgettext',
                                              '1c', 2, 3,
                                              '"Plural form"');
    $keyword = Locale::XGettext::Keyword-&gt;newFromString('npcgettext:1c,2,3,"Plural form"');</code></pre><p>Flags are not yet supported.</p><h2>DESCRIPTION</h2>
<p>The module encapsulates a keyword specification for xgettext like string extractors. It is only interesting for authors of extractors based on Locale::XGettext.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt><b>new FUNCTION[, ARGSPEC ...]</b></dt> 
<dd>Creates a new keyword for FUNCTION <b>FUNCTION</b>. Without <b>ARGSPEC</b> it is assumed that the singular form is the first argument. <p><b>ARGSPEC</b> can be one of the following:</p> </dd>
</dl> <dl> 
<dt><b>N</b></dt> 
<dd>An integer <b>N</b> greater than 0. The first one encountered specifies the position of the singular form, the second one the position of the plural form.</dd> 
<dt><b>Nc</b></dt> 
<dd>An integer <b>N</b> greater than 0 followed by the character &quot;c&quot;. <b>N</b> specifies the position of the message context argument.</dd> 
<dt><b>&quot;COMMENT&quot;</b></dt> 
<dd>Every PO entry for this keyword should get the automatic comment <b>COMMENT</b>. Note that the surroudning &quot;double quotes&quot; are required!</dd>
</dl> 
<dl> 
<dt><b>newFromString COMMAND_LINE_ARG</b></dt> 
<dd><b>COMMAND_LINE_ARG</b> has the same semantcis as the argument to &quot;--keyword&quot; of <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1).</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>function</b></dt> 
<dd>Get the function name of the keyword.</dd> 
<dt><b>singular</b></dt> 
<dd>Get the position of the argument for the singular form.</dd> 
<dt><b>plural</b></dt> 
<dd>Get the position of the argument for the plural form or 0 if there is no plural form.</dd> 
<dt><b>context</b></dt> 
<dd>Get the position of the argument for the plural form or 0 if there is no plural form.</dd> 
<dt><b>comment</b></dt> 
<dd>The automatic comment for this keyword or the undefined value.</dd> 
<dt><b>dump</b></dt> 
<dd>Dump the keyword definition into a string suitable for an argument to the xgettext option '--keyword'.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2016-2017 Guido Flohr &lt;guido.flohr@cantanea.com&gt;, all rights reserved.</p> <h2>SEE ALSO</h2>
<p>Locale::XGettext, <b><a href="/docs/linux/man/1-xgettext/">xgettext</a></b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
