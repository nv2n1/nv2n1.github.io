---
title: "repertoiremap(5)"
name: "repertoiremap"
section: "5"
letter: "r"
url: "/docs/linux/man/5-repertoiremap/"
description: "repertoiremap – map symbolic character names to Unicode code points"
---

<p>repertoiremap – map symbolic character names to Unicode code points</p> <h2>DESCRIPTION</h2>
<p>A repertoire map defines mappings between symbolic character names (mnemonics) and Unicode code points when compiling a locale with <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1). Using a repertoire map is optional, it is needed only when symbolic names are used instead of now preferred Unicode code points.</p> <h3>Syntax</h3>
<p>The repertoiremap file starts with a header that may consist of the following keywords:</p>
<dl> 
<dt><i>comment_char</i></dt> 
<dd>is followed by a character that will be used as the comment character for the rest of the file. It defaults to the number sign (#).</dd> 
<dt><i>escape_char</i></dt> 
<dd>is followed by a character that should be used as the escape character for the rest of the file to mark characters that should be interpreted in a special way. It defaults to the backslash (\).</dd>
</dl>
<p>The mapping section starts with the keyword <i>CHARIDS</i> in the first column.</p>
<p>The mapping lines have the following form:</p>
<dl> 
<dt><i>&lt;symbolic-name&gt; &lt;code-point&gt; comment</i></dt> 
<dd>This defines exactly one mapping, <i>comment</i> being optional.</dd>
</dl>
<p>The mapping section ends with the string <i>END CHARIDS</i>.</p> <h2>FILES</h2>
<dl> 
<dt><i>/usr/share/i18n/repertoiremaps</i></dt> 
<dd>Usual default repertoire map path.</dd>
</dl> <h2>STANDARDS</h2>
<p>POSIX.2.</p> <h2>NOTES</h2>
<p>Repertoire maps are deprecated in favor of Unicode code points.</p> <h2>EXAMPLES</h2>
<p>A mnemonic for the Euro sign can be defined as follows:</p>

<pre>&lt;Eu&gt; &lt;U20AC&gt; EURO SIGN</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-locale/">locale</a></b>(1), <b><a href="/docs/linux/man/1-localedef/">localedef</a></b>(1), <b><a href="/docs/linux/man/5-charmap/">charmap</a></b>(5), <b><a href="/docs/linux/man/5-locale/">locale</a></b>(5)</p>
