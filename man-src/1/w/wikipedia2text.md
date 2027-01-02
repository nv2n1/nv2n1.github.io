---
title: "wikipedia2text(1)"
name: "wikipedia2text"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wikipedia2text/"
description: "wikipedia2text – displays Wikipedia entries on the command line"
---

<p>wikipedia2text – displays <b>Wikipedia</b> entries on the command line</p> <h2>SYNOPSIS</h2>
<p>wikipedia2text [-BCnNoOpPsSuU] [-b prog] [ {-c | -i | -I } patt] [-l lang] [-W base-url] [-X "browser options"] Query</p><p>wikipedia2text -o [-b prog] [-l lang] Query</p><p>wikipedia2text [-h]</p><p>wikipedia2text -v</p><p>wikipedia2text -r</p><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>wikipedia2text</b> command.</p>
<p><b>wikipedia2text</b> fetches and renders <b>Wikipedia</b> articles using a text-mode web-browser (currently recognises <b>elinks</b>, <b>links2</b>, <b>links</b>, <b>lynx</b> and <b>w3m</b>) and display the text of the article on STDOUT respectively in a pager.</p> <h2>OPTIONS</h2>
<p>The program recognizes the following command line options:</p>
<dl> 
<dt><b>-b</b> <i>prog</i></dt> 
<dd>Use program <i>prog</i> as browser.</dd> 
<dt><b>-B</b></dt> 
<dd>Do not use browser configured via configuration file or environment.</dd> 
<dt><b>-c</b> <i>patt</i>, <b>-I</b> <i>patt</i></dt> 
<dd>Colorize case-sensitive pattern <i>patt</i> in output.</dd> 
<dt><b>-C</b>, <b>-N</b></dt> 
<dd>Colorize output.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help and a summary of options.</dd> 
<dt><b>-i</b> <i>patt</i></dt> 
<dd>Colorize case-insensitive pattern <i>patt</i> in output.</dd> 
<dt><b>-l</b> <i>lang</i></dt> 
<dd>use <b>Wikipedia</b> in language <i>lang</i>. See the <b>Wikipedia</b> Languages entry elsewhere in this document.</dd> 
<dt><b>-n</b></dt> 
<dd>Do not colorize output.</dd> 
<dt><b>-o</b></dt> 
<dd>Open the <b>Wikipedia</b> page in the browser.</dd> 
<dt><b>-O</b></dt> 
<dd>Do not open the <b>Wikipedia</b> page in the browser.</dd> 
<dt><b>-p</b></dt> 
<dd>Use a pager (set by default).</dd> 
<dt><b>-P</b></dt> 
<dd>Don't use a pager.</dd> 
<dt><b>-r</b></dt> 
<dd>Display a random <b>Wikipedia</b> article.</dd> 
<dt><b>-s</b></dt> 
<dd>Display only the summary of the <b>Wikipedia</b> article.</dd> 
<dt><b>-S</b></dt> 
<dd>Display the full content of the <b>Wikipedia</b> article and not only the summary.</dd> 
<dt><b>-u</b></dt> 
<dd>Just print the URL of the <b>Wikipedia</b> page and exit.</dd> 
<dt><b>-U</b></dt> 
<dd>Display the full content of the <b>Wikipedia</b> article and not only print the URL of the page.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version number.</dd> 
<dt><b>-W</b> <i>base-url</i></dt> 
<dd>use <i>base-url</i> as base URL for wikipedia (e.g. use a different wiki), querying this URL will happen by appending the search term.</dd> 
<dt><b>-X</b> <i>browser-options</i></dt> 
<dd>pass through <i>browser-options</i> to browser, e.g. &quot;-width 180&quot;. (Warning: must be in quotes if multiple options should be passed; browser specific, not checked.)</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables are recognized:</p>
<dl> 
<dt><b>ABROWSER</b></dt> 
<dd>Browser to use as default instead of to found or configured web browser.</dd> 
<dt><b>IGNCASE</b></dt> 
<dd>Default value for case-sensitivity of colorizing the output. Can be set to &quot;true&quot; or &quot;false&quot;.</dd> 
<dt><b>LOCAL</b></dt> 
<dd>Default value for language in which <b>Wikipedia</b> should be used. See the <b>Wikipedia</b> Languages entry elsewhere in this document.</dd> 
<dt><b>OUTPUTURL</b></dt> 
<dd>Determines, if <b>wikipedia2text</b> should display only the URL of the <b>Wikipedia</b> article by default. Can be set to &quot;true&quot; or &quot;false&quot;.</dd> 
<dt><b>PAGER</b></dt> 
<dd>Default value for pager to use. Can also be set to &quot;true&quot;, in which case, <b>wikipedia2text</b> tries to figure out the appropriate pager, or &quot;false&quot;, which means not to use a pager at all.</dd> 
<dt><b>SHORT</b></dt> 
<dd>Determines, if <b>wikipedia2text</b> should display only the summary of the <b>Wikipedia</b> article by default. Can be set to &quot;true&quot; or &quot;false&quot;.</dd> 
<dt><b>USEBROWSER</b></dt> 
<dd>Determines, if <b>wikipedia2text</b> should open the <b>Wikipedia</b> page via <b>openurl</b> in the globally set default browser, i.e. <b>Firefox</b> or <b>Konqueror</b>, by default. Can be set to &quot;true&quot; or &quot;false&quot;.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.wikipedia2textrc</b></dt> 
<dd>Will be sourced from <b>wikipedia2text</b> on startup. Should contain variable assignments. The same variables as for the environment are recognised.</dd>
</dl> <h2>WIKIPEDIA LANGUAGES</h2>
<p><b>wikipedia2text</b> currently supports the following <b>Wikipedia</b> languages:</p>
<dl> 
<dt>af</dt> 
<dd>Cape Dutch (Afrikaans)</dd> 
<dt>als</dt> 
<dd>Alemannic</dd> 
<dt>ca</dt> 
<dd>Catalan</dd> 
<dt>cs</dt> 
<dd>Czech</dd> 
<dt>da</dt> 
<dd>Danish</dd> 
<dt>de</dt> 
<dd>German</dd> 
<dt>en</dt> 
<dd>English</dd> 
<dt>eo</dt> 
<dd>Esperanto</dd> 
<dt>es</dt> 
<dd>Spanish</dd> 
<dt>fi</dt> 
<dd>Finnish</dd> 
<dt>fr</dt> 
<dd>French</dd> 
<dt>hu</dt> 
<dd>Hungarian</dd> 
<dt>ia</dt> 
<dd>Interlingua</dd> 
<dt>is</dt> 
<dd>Islandic</dd> 
<dt>it</dt> 
<dd>Italian</dd> 
<dt>la</dt> 
<dd>Latin</dd> 
<dt>lb</dt> 
<dd>Luxembourgian</dd> 
<dt>nds</dt> 
<dd>Low German</dd> 
<dt>nl</dt> 
<dd>Dutch</dd> 
<dt>nn, no</dt> 
<dd>Norwegian (Nynorsk and Bokmål)</dd> 
<dt>pl</dt> 
<dd>Polish</dd> 
<dt>pt</dt> 
<dd>Portuguese</dd> 
<dt>rm</dt> 
<dd>Rhaeto-Romanic</dd> 
<dt>ro</dt> 
<dd>Romanian</dd> 
<dt>simple</dt> 
<dd>Simple English</dd> 
<dt>sk</dt> 
<dd>Slovak</dd> 
<dt>sl</dt> 
<dd>Slovenian</dd> 
<dt>sv</dt> 
<dd>Swedish</dd> 
<dt>tr</dt> 
<dd>Turkish</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-elinks/">elinks</a>(1), <a href="/docs/linux/man/1-links/">links</a>(1), <a href="/docs/linux/man/1-links2/">links2</a>(1), <a href="/docs/linux/man/1-lynx/">lynx</a>(1), <a href="/docs/linux/man/1-w3m/">w3m</a>(1)</p> <h2>AUTHOR</h2>
<p><b>wikipedia2text</b> was written by Christian Brabandt &lt;cb@256bit.org&gt;. Patches also from Axel Beckert &lt;abe@deuxchevaux.org&gt;.</p>
<p>This manual page was written by Axel Beckert &lt;abe@deuxchevaux.org&gt; for the <b>Debian</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License (GPL), Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in <b>/usr/share/common-licenses/GPL</b>.</p> <h2>HISTORY</h2>
<p>wikipedia2text was first released by Christian Brabandt on <i>in</i> <i>his blog (link to URL http://blog.256bit.org/archives/126-Wikipedia-in-der-Shell.html) </i> with as script named <b>wiki</b>. Some users may find it useful to create an alias with that name for speeding up the typing of a <b>wikipedia2text</b> command if no other command of that name is present.</p> <h2>OTHER INFO</h2>
<p>The current version of <b>wikipedia2text</b> should be available at <i>on Christian</i> <i>Brabandt's website (link to URL http://www.256bit.org/~chrisbra/wiki) </i>.</p>
