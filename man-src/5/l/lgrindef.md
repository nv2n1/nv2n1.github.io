---
title: "lgrindef(5)"
name: "lgrindef"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lgrindef/"
description: "lgrindef – LGrind's language definition data base"
---

<p>lgrindef – LGrind's language definition data base</p> <h2>NOTE</h2>
<p>This man page is not yet much outdated, but might be soon except somebody asks me to work on it. Consider the LaTeX docs the real docs.</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/TeX/texmf/tex/latex/lgrind/lgrindef</code></pre><h2>DESCRIPTION</h2>
<p><b>lgrindef</b> contains all language definitions for <b>lgrind</b>(1). The data base is very similar to <b>vgrind</b>(5) and <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5), and it is upward-compatible with that of <b>vgrind</b>(5). Capabilities in <b>lgrindef</b> are of two types: Boolean capabilities which indicate that the language has some particular feature and string capabilities which give a regular expression or keyword list. Entries may continue onto multiple lines by giving a \ as the last character of a line. Lines starting with # are comments.</p> <h3>Capabilities</h3>
<p>The following table names and describes each capability.</p>

<dl> 
<dt><b>Name	Type</b></dt> 
<dd><b>Description</b></dd> 
<dt><b>ab	str</b></dt> 
<dd>Regular expression for the start of an alternate form comment</dd> 
<dt><b>ae	str</b></dt> 
<dd>Regular expression for the end of an alternate form comment</dd> 
<dt><b>bb	str</b></dt> 
<dd>Regular expression for the start of a block</dd> 
<dt><b>be	str</b></dt> 
<dd>Regular expression for the end of a lexical block</dd> 
<dt><b>cb	str</b></dt> 
<dd>Regular expression for the start of a comment</dd> 
<dt><b>ce	str</b></dt> 
<dd>Regular expression for the end of a comment</dd> 
<dt><b>cf	bool</b></dt> 
<dd>(Boolean) Use specialized C function detection</dd> 
<dt><b>id	str</b></dt> 
<dd>String giving characters other than letters and digits that may legally occur in identifiers (default `_')</dd> 
<dt><b>kw	str</b></dt> 
<dd>A list of keywords separated by spaces</dd> 
<dt><b>lb	str</b></dt> 
<dd>Regular expression for the start of a character constant</dd> 
<dt><b>le	str</b></dt> 
<dd>Regular expression for the end of a character constant</dd> 
<dt><b>mb	str</b></dt> 
<dd>Regular expression for the start of TeX math within a comment</dd> 
<dt><b>me	str</b></dt> 
<dd>Regular expression for the end of TeX math within a comment</dd> 
<dt><b>np	str</b></dt> 
<dd>Regular expression for a line <b>not</b> containing the start of a procedure</dd> 
<dt><b>oc	bool</b></dt> 
<dd>Present means upper and lower case are equivalent</dd> 
<dt><b>pb	str</b></dt> 
<dd>Regular expression for start of a procedure</dd> 
<dt><b>pl	bool</b></dt> 
<dd>Procedure definitions are constrained to the lexical level matched by the `px' capability</dd> 
<dt><b>px	str</b></dt> 
<dd>A match for this regular expression indicates that procedure definitions may occur at the next lexical level. Useful for lisp-like languages in which procedure definitions occur as subexpressions of defuns.</dd> 
<dt><b>rb	str</b></dt> 
<dd>Regular expression for the start of a block outside the actual code</dd> 
<dt><b>sb	str</b></dt> 
<dd>Regular expression for the start of a string</dd> 
<dt><b>se	str</b></dt> 
<dd>Regular expression for the end of a string</dd> 
<dt><b>rb	str</b></dt> 
<dd>Regular expression for the end of a block outside a function (e. g. records in Pascal and Modula-2)</dd> 
<dt><b>tb	str</b></dt> 
<dd>Regular expression for the start of TeX text within a comment</dd> 
<dt><b>tc	str</b></dt> 
<dd>Use the named entry as a continuation of this one</dd> 
<dt><b>te	str</b></dt> 
<dd>Regular expression for the end of TeX text within a comment</dd> 
<dt><b>tl	bool</b></dt> 
<dd>Present means procedures are only defined at the top lexical level</dd> 
<dt><b>vb	str</b></dt> 
<dd>Regular expression for the start of typewriter text within a comment</dd> 
<dt><b>ve	str</b></dt> 
<dd>Regular expression for the end of typewriter text within a comment</dd> 
<dt><b>zb	str</b></dt> 
<dd>Regular expression for the start of program text within a comment</dd> 
<dt><b>ze	str</b></dt> 
<dd>Regular expression for the end of program text within a comment</dd>
</dl> <h3>Regular Expressions</h3>
<p><b>lgrindef</b> uses regular expressions similar to those of <b><a href="/docs/linux/man/1-ex/">ex</a></b>(1) and <b><a href="/docs/linux/man/1-lex/">lex</a></b>(1). The characters `^', `$', `|', `:', and `\' are reserved characters and must be `quoted' with a preceding \ if they are to be included as normal characters. The metasymbols and their meanings are:</p>
<dl> 
<dt>$</dt> 
<dd>The end of a line</dd> 
<dt>^</dt> 
<dd>The beginning of a line</dd> 
<dt>\d</dt> 
<dd>A delimiter (space, tab, newline, start of line)</dd> 
<dt>\a</dt> 
<dd>Matches any string of symbols (like `.*' in lex)</dd> 
<dt>\p</dt> 
<dd>Matches any identifier. In a procedure definition (the `pb' capability) the string that matches this symbol is used as the procedure name.</dd> 
<dt>()</dt> 
<dd>Grouping</dd> 
<dt>|</dt> 
<dd>Alternation</dd> 
<dt>?</dt> 
<dd>Last item is optional</dd> 
<dt>\e</dt> 
<dd>Preceding any string means that the string will not match an input string if the input string is preceded by an escape character (\). This is typically used for languages (like C) that can include the string delimiter in a string by escaping it.</dd>
</dl>
<p>Unlike other regular expressions in the system, these match words and not characters. Hence something like `(tramp|steamer)flies?' would match `tramp', `steamer', `trampflies', or `steamerflies'. Contrary to some forms of regular expressions, <b>lgrindef</b> alternation binds very tightly. Grouping parentheses are likely to be necessary in expressions involving alternation.</p> <h3>Keyword List</h3>
<p>The keyword list is just a list of keywords in the language separated by spaces. If the `oc' boolean is specified, indicating that upper and lower case are equivalent, then all the keywords should be specified in lower case.</p> <h2>EXAMPLE</h2>
<p>The following entry, which describes the C language, is typical of a language entry.</p>
<dl> 
 
<dd> <pre>C|the C programming language:\
	:pb=^\d?*?\d?\p\d?a?:bb={:be=}:cb=/*:ce=*/:\
	:sb=&quot;:se=\e&quot;:lb=':le=\e':tl:\
	:zb=@:ze=@:tb=%%:te=%%:mb=%\$:me=\$%:vb=%\|:ve=\|%:\
	:kw=asm auto break case char continue default do double\
	else enum extern float for fortran goto if int long\
	register return short sizeof static struct switch typedef\
	union unsigned while #define #else #endif #if #ifdef\
	#ifndef #include #undef # define else endif if ifdef\
	ifndef include undef:</pre> </dd>
</dl>
<p>Note that the first field is just the language name (and any variants of it). Thus the C language could be specified to <b>lgrind</b>(1) as `c' or `C', since case is not significant here.</p> <h2>FILES</h2>
<p><b>/usr/TeX/texmf/tex/latex/lgrind/lgrindef</b>	file containing terminal descriptions</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-latex/">latex</a></b>(1), <b>lgrind</b>(1), <b>vgrindefs</b>(5), For full documentation, refer to the package itself; it comes as a .dtx containing both the documentation and the LaTeX-files.</p>
