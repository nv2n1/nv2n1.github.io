---

title: "vlna(1)"
name: "vlna"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vlna/"
description: "vlna – adds tilde after each non-syllabic preposition"
---

<p>vlna – adds tilde after each non-syllabic preposition</p> <h2>USAGE</h2>
<p><b>vlna</b> [<i>options</i>] [<i>filenames</i>]</p> <h2>PREFACE</h2>
<p>There exists a special Czech and Slovak typographical rule: you cannot leave the non-syllabic preposition on the end of one line and continue writing text on next line. For example, you cannot write down the text &quot;v lese&quot; (in a forest) like &quot;v&lt;new-line&gt;lese&quot;. The program vlna adds the asciitilde between such preposition and the next word and removes the space(s) in this place. It means, the program converts &quot;v lese&quot; to &quot;v~lese&quot;. You can use this program as a preporcessor before TeXing. Moreower, you can set another sequence to store instead asciitilte (see the <b>-x</b> option).</p> <h2>DESCRIPTION</h2>
<p>The program <b>vlna</b> processes one or more files, searches the non-syllabic prepositions followed by space(s) in these files and converts this/these space(s) to asciitilde for each such occurrence.</p>
<p>In the processed file, the activity of the program can be blocked by <b>%~-</b> sequence and the activity can be restored again by the <b>%~+</b> sequence. These sequences can include spaces, it means that <b>% ~-</b> is a correct sequence too.</p>
<p>The rule to recognize a preposition follows: The arbitrary number of opening parentheses can be written before the preposition and before these (optional) parentheses must be the space, tabelator or new-line. The preposition itself is one-letter word, the letters have to be from this set: {KkSsVvZzOoUuAI}. See the <b>-v</b> option if you want to change this set of letters. From version 1.2, the TeX sequence can be written before preposition and before the brace. Example: &quot;&lt;new-line&gt;([V lese&quot; is converted to &quot;&lt;new-line&gt;([V~lese&quot;. Another example: &quot;\uv{V lese}&quot; is converted to &quot;\uv{V~lese}&quot;.</p>
<p>One or more blank-spaces have to be included after preposition before next word. The blank-space means space or tabelator. One &lt;new-line&gt; can be here too. All these characters are removed and replaced by asciitilde (or by another string, see <b>-x</b> option). If &lt;new-line&gt; is deleted, another &lt;new-line&gt; is created before preposition (and before optional parentheses) in order to the number of lines is kept unchanged. Example: &quot;... V&lt;new-line&gt;&lt;tabelator&gt;lese&quot; is converted to &quot;...&lt;new-line&gt;V~lese&quot;.</p>
<p>The program checks the consintence of TeX's math environments (if <b>-m</b> option isn't used). For example the &quot;$...$$...$&quot; sequence (it means the display mode switch inside the text-math mode) generates a warning. Empty line inside display mode generates a warning too and the program processes next text like in normal (non-math) mode. The existence of the &quot;$&quot; inside display mode are accepted because the constructions like $$..\hbox{..$..$}..$$ are allowed and common.</p>
<p>The consistence of verbatim mode is checked on the end of the file. If the file ends but the verbatim mode does not end the warning is printed. This behavior can be switched off by <b>-n</b> or <b>-w</b> options.</p>
<p>The program suppresses the tilde changing after letters like prepositions but they are not prepositions because the <b>\TeX</b> or <b>\LaTeX</b> sequence precedes. Example: &quot;vlastnosti \TeX u jsou&quot; is not converted to &quot;vlastnosti \TeX u~jsou&quot;, because this text is printed (after TeX processing) like &quot;vlastnosti TeXu jsou&quot;. The letter &quot;u&quot; is a suffix here, no preposition.</p> <h2>OPTIONS</h2>
<p>The options are optional and can be written in arbitrarty order separated by space.</p>
<dl> 
<dt><b>-f</b></dt> 
<dd>Filter. The [<i>filenames</i>] are treated as follows:</dd>
</dl> <dl> 
<dt><b>vlna -f <i>filename1 filename2</i></b></dt> 
<dd>Input is <i>filename1</i>, output is <i>filename2</i>.</dd> 
<dt><b>vlna -f <i>filename1</i></b></dt> 
<dd>Input is <i>filename1</i>, output is <i>stdout</i>.</dd> 
<dt><b>vlna -f</b></dt> 
<dd>Input is <i>stdin</i>, output is <i>stdout</i>.</dd> 
<dt><b>vlna</b> <i>filename1</i> [<i>filename2</i> [<i>filename3</i> ...]]</dt> 
<dd>If the <b>-f</b> option is omitted then each file is processed independently and it is re-written.</dd>
</dl> <dl> 
<dt><b>-s</b></dt> 
<dd>The silent mode. No messages, warnings, statistics are printed. Only errors which terminates the program untimely are printed. If this parameter is omitted then banner, warnings and statistics are printed to <i>stderr</i>.</dd> 
<dt><b>-r</b></dt> 
<dd>Do not create the backups. The option <b>-r</b> is irrelevant if the <b>-f</b> option is used. If the <b>-f</b> and <b>-r</b> options aren't used then each re-written file is stored with its original contents to a backup file (the name of backup file is the same as filename, only the tilde is used instead of the last character).</dd> 
<dt><b>-v <i>characters</i></b></dt> 
<dd>The set of characters treated as non-syllabic prepositions is declared by this option. Default: <b>-v KkSsVvZzOoUuAI</b>. The space between <b>-v</b> and <i>characters</i> is required.</dd> 
<dt><b>-x <i>code</i></b></dt> 
<dd>The <i>code</i> is a string written in hexadecimal notation (even hexa digits is required). This string will be saved after prepositions instead asciitilde which is default. The example: <b>-x C2A0</b> two bytes are stored after each non-syllabic preposition, first byte has C2 code and second byte has A0 code. This example means that NO-BREAK SPACE in UTF8 encoding will be used after prepositions. Another example: <b>-x 00A0</b> the NO-BREAK SPACE in UTF16 encoding. Another example: <b>-x 48454C4C4F</b> the string HELLO will be used. The space between <b>-x</b> and <i>code</i> is required.</dd> 
<dt><b>-m</b></dt> 
<dd>The math-modes (<b>$</b>...<b>$</b> and <b>$$</b>...<b>$$</b>) are ignored. It means that non-syllabic prepositions is searched in math-mode too. Default (without <b>-m</b> option): no changes in math modes are done because (for example) &quot;v&quot; is variable in math-mode, no preposition.</dd> 
<dt><b>-n</b></dt> 
<dd>The verbatim mode (<b>\verb</b><i>&lt;char&gt;</i>...<i>&lt;char&gt;</i>, <b>\begtt</b>...<b>\endtt</b>) is ignored, it means the program can do a changes in verbatim environment. Default (without <b>-n</b> option): no changes in verbatim mode are done.</dd> 
<dt><b>-l</b></dt> 
<dd>The LaTeX mode. The following environments are treated as display mode: <b>\begin{display}</b>...<b>\end{display}</b> and <b>\begin{equation}</b>...<b>\end{equation}</b> and the following environment is treated as verbatim mode: <b>\begin{verbatim}</b>...<b>\end{verbatim}</b>.</dd> 
<dt><b>-w</b></dt> 
<dd>The web mode (Knuth's web, no www:-). The following sequences are treated as verbatim: <b>@&lt;</b>, <b>@d</b>...<b>@*</b>, <b>@</b><i>space</i> or <b>@&gt;|</b>. It means program code is unchanged in *.w or *.web files, only web-comments are processed.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>vlna -m -n -s -r <i>file</i></b></dt> 
<dd>The program has a behavior similar to the old <b>vlnka</b> program.</dd> 
<dt><b>vlna *.tex</b></dt> 
<dd>All files with .tex suffix in current directory will be processed (and possibly changed). (The &quot;*&quot; is UNIX-shell feautre).</dd> 
<dt><b>vlna -f file &gt; /dev/null</b></dt> 
<dd>Only the consistence checking of math and verbatim modes is processed. No changes are done.</dd>
</dl> <h2>AUTHORS</h2>
<p>Petr Olsak &lt;olsak@math.feld.cvut.cz&gt;. Man page (Czech original) and Makefile is created by Rulolf Cejka</p>
