---
title: "potool(1)"
name: "potool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-potool/"
description: "potool – program for manipulating gettext po files"
---

<p>potool – program for manipulating gettext po files</p> <h2>SYNOPSIS</h2>
<p>potool FILENAME1 [ FILENAME2 ] [-f f|nf|t|nt|nth|o|no] [-n ctxt|id|str|cmt|ucmt|pcmt|scmt|dcmt|tr|linf]... [-s] [-p] [-c]</p><p>potool -h</p><h2>DESCRIPTION</h2>
<p><b>potool</b> works in two (so far) modes. The first mode requires providing one file name, and works as a filter. In the second mode, the program <i>replaces</i> the translations in FILENAME1 with the translations from FILENAME2. (So FILENAME1 is the base po file, while FILENAME2 is our working copy.)</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f filter</b></dt> 
<dd>Determines which po file entries should be <i>retained.</i> In the second mode, the filters are applied only to FILENAME2 (the working copy). Existing filters are: <br/> t - translated entries <br/> nt - untranslated entries <br/> nth - untranslated entries and the header <br/> f - fuzzy entries <br/> nf - entries that are not fuzzy <br/> o - obsolete entries <br/> no - non-obsolete entries <br/> It is possible to stack filters, by specifying multiple -f options.</dd> 
<dt><b>-n filter</b></dt> 
<dd>Determines which po file entries parts should <i>not</i> be retained. Any number of -n options is allowed. Valid parameters are: <br/> ctxt - don't write 'ctxt' parts <br/> id - don't write 'id' parts <br/> str - don't write 'str' parts <br/> tr - don't write translations <br/> ucmt - don't write user's comments <br/> pcmt - don't write the comments regarding position in source files <br/> scmt - don't write special comments ('#, fuzzy, c-format, ...') <br/> dcmt - don't write reserved comments (usually starting with a dot) <br/> cmt - don't write any comments <br/> linf - change source line numbers to '1'. <p>The last parameter is useful when you need to compare two po or pot files using <b><a href="/docs/linux/man/1-diff/">diff</a></b>(1) as it usually returns lots of unimportant line number changes otherwise.</p> </dd> 
<dt><b>-s</b></dt> 
<dd>Don't display the entries themselves, only their count.</dd> 
<dt><b>-p</b></dt> 
<dd>causes potool to keep the formatting of the file intact. Without this option, all strings will be re-wrapped in the output at newlines or word boundaries to fit in 80 columns.</dd> 
<dt><b>-c</b></dt> 
<dd>Overwrite all msgstrs with their msgids.</dd> 
<dt><b>-h</b></dt> 
<dd>Display short usage help.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>potool x.po -s -ft</dt> 
<dd>displays the number of translated entries. See also <b>postats</b>(1).</dd> 
<dt>potool x.po -nstr</dt> 
<dd>Deletes all translations - so you can start from scratch! :-)</dd> 
<dt>potool x.po -ft &amp;&amp; potool x.po -fnt</dt> 
<dd>displays firstly the translated and then the non-translated entries from file x.po (reverse order is not recommended because of the first &quot;header&quot; entry). The output contains all information from x.po, with the difference that untranslated entries are located together in a single place.</dd> 
<dt>potool x.po -fnt &gt; tmp.po &amp;&amp; editor tmp.po &amp;&amp; potool x.po tmp.po</dt> 
<dd>lets you easily add new translations, without looking at the already translated entries</dd>
</dl>
<p>The last two examples are implemented as the <b>potooledit</b>(1) program.</p> <h2>CAVEATS</h2>
<p>By default, the program re-wraps lines in all strings in the output. See the <b>-p</b> option.</p> <h2>SEE ALSO</h2>
<p><b>potooledit</b>(1), <b>postats</b>(1), <b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1), <b><a href="/docs/linux/man/1-msgfmt/">msgfmt</a></b>(1).</p> <h2>AUTHOR</h2>
<p>Potool was written by Zbigniew Chyla and is now being maintained by Marcin Owsiany &lt;porridge@debian.org&gt;.</p>
