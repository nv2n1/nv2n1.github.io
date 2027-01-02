---
title: "App::ccdiff(3)"
name: "app-ccdiff"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-ccdiff/"
description: "ccdiff – Colored Character diff"
---

<p>ccdiff – Colored Character diff</p> <h2>SYNOPSIS</h2>
<pre><code> ccdiff [options] file1|- file2|-
 ccdiff [options] dir1    dir2
 ccdiff --help
 ccdiff --man
 ccdiff --info</code></pre><h2>DESCRIPTION</h2>
<p>Show the diff between two files on a character by character base. In contrast to the standard diff tools, this tool uses the diff algorithm horizontally for each line in the vertical diff, highlighting the changes. This is very handy in hard to spot changes like &quot;O&quot; to 0, &quot;I&quot; to &quot;l&quot; or 1 and whitespace.</p>
<p>If there are two argument, and both are a folder/directory, a recursive diff is executed. This is not available whan used as a (sub)class.</p> <h2>OPTIONS</h2> <h3>Command line options</h3>
<dl> 
<dt>--help -?</dt> 
<dd>Show a summary of the available command-line options and exit.</dd> 
<dt>--version -V</dt> 
<dd>Show the version and exit.</dd> 
<dt>--man</dt> 
<dd>Show this manual using pod2man and nroff.</dd> 
<dt>--info</dt> 
<dd>Show this manual using pod2text.</dd> 
<dt>--utf-8 -U</dt> 
<dd>All I/O (streams to compare and standard out) are in UTF-8.</dd> 
<dt>--diff-class=C --dc=C --pp</dt> 
<dd>Select the class used to execute the diff. By default &quot;ccdiff&quot; will select the first available out of &quot;Algorithm::Diff::XS&quot; or &quot;Algorithm::Diff&quot;. <p>Sometime the &quot;XS&quot; version fails on encoding and the pure-perl version will work just fine. You can force &quot;ccdiff&quot; to use either</p> <p>Select the pure-perl version with any of &quot;PP&quot;, &quot;AD&quot;, &quot;Algorthm::Diff&quot;, &quot;Algorithm-Diff&quot;, or &quot;Algorithm::Diff::PP&quot; (case insensitive). For convenience, &quot;--dc=pp&quot; can be abbreviated to &quot;--pp&quot;.</p>  <pre> --pp
 --dc=pp
 --dc=algorithm-diff
 --diff-class=Algorithm::Diff::PP
    </pre> <p>Select the XS version with any of &quot;XS&quot;, &quot;ADX&quot;, &quot;Algorthm::Diff::XS&quot;, or &quot;Algorithm-Diff-XS&quot; (case insensitive).</p>  <pre> --dc=xs
 --dc=algorithm-diff-xs
 --diff-class=Algorithm::Diff::XS
    </pre> </dd> 
<dt>--unified[=3] -u [3]</dt> 
<dd>Generate a unified diff. The number of context lines is optional. When omitted it defaults to 3. Currently there is no provision of dealing with overlapping diff chunks. If the common part between two diff chunks is shorter than twice the number of context lines, some lines may show twice. <p>The default is to use traditional diff:</p>  <pre> 5,5c5,5
 &lt; Sat Dec 18 07:00:33 1993,I.O.D.U.,,756194433,1442539
 ---
 &gt; Sat Dec 18 07:08:33 1998,I.O.D.U.,,756194433,1442539
    </pre> <p>a unified diff (-u1) would be</p>  <pre> 5,5c5,5
  Tue Sep  6 05:43:59 2005,B.O.Q.S.,,1125978239,1943341
 -Sat Dec 18 07:00:33 1993,I.O.D.U.,,756194433,1442539
 +Sat Dec 18 07:08:33 1998,I.O.D.U.,,756194433,1442539
  Mon Feb 23 10:37:02 2004,R.X.K.S.,van,1077529022,1654127
    </pre> </dd> 
<dt>--verbose[=1] -v[1]</dt> 
<dd>Show an additional line for each old or new section in a change chunk (not for added or deleted lines) that shows the hexadecimal value of each character. If &quot;--utf-8&quot; is in effect, it will show the Unicode character name(s). <p>This is a debugging option, so invisible characters can still be &quot;seen&quot;.</p> <p>&quot;--verbose&quot; accepts an optional verbosity-level. On level 2 and up, all horizontal changes get left-and-right markers inserted to enable seeing the location of the ZERO WIDTH or invisible characters. With level 3 and up and Unicode enabled, the changed characters will also show the codepoint in hex.</p> <p>An example of this:</p> <p>With -Uu0v0:</p>  <pre> 1,1c1,1
 - A  BCDE Fg
 + A BcdEFg
    </pre> <p>With -Uu0v1:</p>  <pre> 1,1c1,1
 - A  BCDE Fg
 - -- verbose : SPACE, LATIN CAPITAL LETTER C, LATIN CAPITAL LETTER D, SPACE
 + A BcdEFg
 + -- verbose : LATIN SMALL LETTER C, LATIN SMALL LETTER D, ZERO WIDTH SPACE
    </pre> <p>With -Uu0v2:</p>  <pre> 1,1c1,1
 - A ↱ ↰B↱CD↰E↱ ↰Fg
 - -- verbose : SPACE, LATIN CAPITAL LETTER C, LATIN CAPITAL LETTER D, SPACE
 + A B↱cd↰E↱↰Fg
 + -- verbose : LATIN SMALL LETTER C, LATIN SMALL LETTER D, ZERO WIDTH SPACE
    </pre> <p>With -Uu0v3:</p>  <pre> 1,1c1,1
 - A ↱ ↰B↱CD↰E↱ ↰Fg
 - -- verbose : SPACE (U+000020), LATIN CAPITAL LETTER C (U+000043), LATIN CAPITAL LETTER D (U+000044), SPACE (U+000020)
 + A B↱cd↰E↱↰Fg
 + -- verbose : LATIN SMALL LETTER C (U+000063), LATIN SMALL LETTER D (U+000064), ZERO WIDTH SPACE (U+00200B)
    </pre> <p>With -Uu0v2 --ascii:</p>  <pre> 1,1c1,1
 - A &gt; &lt;B&gt;CD&lt;E&gt; &lt;Fg
 - -- verbose : SPACE, LATIN CAPITAL LETTER C, LATIN CAPITAL LETTER D, SPACE
 + A B&gt;cd&lt;E&gt;&lt;Fg
 + -- verbose : LATIN SMALL LETTER C, LATIN SMALL LETTER D, ZERO WIDTH SPACE
    </pre> <p>the word &quot;verbose&quot; and the character markers will be displayed using the &quot;verbose&quot; color. The characters used for the markers can be defined in your configuration file as &quot;chr_cml&quot; (the character used as marker on the left) and &quot;chr_cmr&quot; (the character used as marker on the right).</p> </dd> 
<dt>--markers -m</dt> 
<dd>Use markers under each changed character in change-chunks. <p>&quot;--markers&quot; is especially useful if the terminal does not support colors, or if you want to copy/paste the output to (ASCII) mail. See also &quot;--ascii&quot;. The markers will have the same color as added or deleted text.</p> <p>This will look like (with unified diff):</p>  <pre> 5,5c5,5
 -Sat Dec 18 07:08:33 1998,I.O.D.U.,,756194433,1442539
 -               ▼       ▼
 +Sat Dec 18 07:00:33 1993,I.O.D.U.,,756194433,1442539
 +               ▲       ▲
    </pre> <p>The characters used for the markers can be defined in your configuration file as &quot;chr_old&quot; (the character used as marker under removed characters) and &quot;chr_new&quot; (the character used as marker under added characters).</p> <p>If &quot;--ellipsis&quot; is also in effect and either the &quot;chr_eli&quot; is longer than one character or &quot;--verbose&quot; level is over 2, this option is automatically disabled.</p> </dd> 
<dt>--ascii -a</dt> 
<dd>Use (colored) ASCII indicators instead of Unicode. The default indicators are Unicode characters that stand out better. The markers will have the same color as added or deleted text. <p>For the vertical markers (&quot;-m&quot;) that would look like:</p>  <pre> 5,5c5,5
 -Sat Dec 18 07:08:33 1998,I.O.D.U.,,756194433,1442539
 -               ^       ^
 +Sat Dec 18 07:00:33 1993,I.O.D.U.,,756194433,1442539
 +               ^       ^
    </pre> <p>For the positional indicators, I did consider using U+034e (COMBINING UPWARDS ARROW BELOW), but as most terminals are probably unable to show it due to line height changes, I did not pursue the idea.</p> </dd> 
<dt>--pink -p</dt> 
<dd>Change the default &quot;red&quot; for deleted text to the color closest to pink that is supported by Term::ANSIColor: &quot;magenta&quot;.</dd> 
<dt>--reverse -r</dt> 
<dd>Reverse/invert the foreground and background for the colored indicators. <p>If the foreground color has &quot;bold&quot;, it will be stripped from the new background color.</p> </dd> 
<dt>--swap -s</dt> 
<dd>Swap the colors for new and old.</dd> 
<dt>--list-colors</dt> 
<dd>List available colors and exit.</dd> 
<dt>--no-colors</dt> 
<dd>Disable all colors. Useful for redirecting the diff output to a file that is to be included in documentation. <p>This is the default if the environment variable $NO_COLOR has a true value or if the environment variable $CLICOLOR is set to a false value. If set, $CLICOLOR_FORCE will overrule the default of $NO_COLOR.</p> </dd> 
<dt>--old=color</dt> 
<dd>Define the foreground color for deleted text.</dd> 
<dt>--new=color</dt> 
<dd>Define the foreground color for added text.</dd> 
<dt>--bg=color</dt> 
<dd>Define the background color for changed text.</dd> 
<dt>--index --idx -I</dt> 
<dd>Prefix position indicators with an index.  <pre> [001] 5,5c5,5
 -Sat Dec 18 07:08:33 1998,I.O.D.U.,,756194433,1442539
 +Sat Dec 18 07:00:33 1993,I.O.D.U.,,756194433,1442539
    </pre> <p>If a positive number is passed (&quot;--index=4&quot; or &quot;-I 4&quot;), display just the chunk with that index, using the &quot;verbose&quot; color:</p> <p>This is useful in combination with &quot;--verbose&quot;.</p> </dd> 
<dt>--threshold=2 -t 2</dt> 
<dd>Defines the number of lines a change block may differ before the fall-back of horizontal diff to vertical diff. <p>If a chunk describes a change, and the number of lines in the original block has fewer or more lines than the new block and that difference exceeds this threshold, &quot;ccdiff&quot; will fall-back to vertical diff.</p> </dd> 
<dt>--heuristics=n -h n</dt> 
<dd>Defines the percentage of character-changes a change block may differ before the fall-back of horizontal diff to vertical diff. <p>This percentage is calculated as &quot;(characters removed + characters added) / (2 * characters unchanged))&quot;.</p> </dd> 
<dt>--ellipsis=n -e n</dt> 
<dd>Defines the number of characters to keep on each side of a horizontal-equal segment. The default is 0, meaning do not compress. <p>If set to a positive number, and the length of a segment of equal characters inside a horizontal diff is longer than twice this value, the middle part is replaced with &quot;┈ U02508 \N{BOX DRAWINGS LIGHT QUADRUPLE DASH HORIZONTAL}&quot; (instead of … U02026, as HORIZONTAL ELLIPSIS does not stand out enough).</p> <p>With &quot;-u0me3&quot; that would be like</p>  <pre> 5,5c5,5
 -Sat┈07:08:33┈ 1998,I.┈539
 -        ▼        ▼
 +Sat┈07:00:33┈ 1993,I.┈539
 +        ▲        ▲
    </pre> <p>With &quot;-u0e3 -v2&quot; like</p>  <pre> 5,5c5,5
 -Sat↤9↦07:0↱0↰:33 199↱3↰,I.↤23↦539
 - -- verbose : DIGIT ZERO, DIGIT THREE
 +Sat↤9↦07:0↱8↰:33 199↱8↰,I.↤23↦539
 + -- verbose : DIGIT EIGHT, DIGIT EIGHT
    </pre> <p>The text used for the replaced text can be defined in your configuration file as &quot;chr_eli&quot; and/or &quot;chr_eli_v&quot;.</p> </dd> 
<dt>--ignore-case -i</dt> 
<dd>Ignore case on comparison.</dd> 
<dt>--ignore-all-space -w</dt> 
<dd>Ignore all white-space changes. This will set all options &quot;-b&quot;, &quot;-Z&quot;, &quot;-E&quot;, and &quot;-B&quot;.</dd> 
<dt>--ignore-trailing-space -Z</dt> 
<dd>Ignore changes in trailing white-space (tabs and spaces).</dd> 
<dt>--ignore-ws|ignore-space-change -b</dt> 
<dd>Ignore changes in horizontal white-space (tabs and spaces). This does not include white-space changes that split non-white-space or remove white-space between two non-white-space elements.</dd> 
<dt>--ignore-tab-expansion -E</dt> 
<dd>NYI</dd> 
<dt>--ignore-blank-lines -B</dt> 
<dd><b>Just Partly Implemented</b> (WIP)</dd>
</dl> <h3>Configuration files</h3>
<p>In order to be able to overrule the defaults set in &quot;ccdiff&quot;, one can set options specific for this login. The following option files are looked for in this order:</p>

<pre> - $HOME/ccdiff.rc
 - $HOME/.ccdiffrc
 - $HOME/.config/ccdiff
</pre>
<p>and evaluated in that order. Any options specified in a file later in that chain will overwrite previously set options.</p>
<p>Option files are only read and evaluated if they are not empty and not writable by others than the owner.</p>
<p>The syntax of the file is one option per line, where leading and trailing white-space is ignored. If that line then starts with one of the options listed below, followed by optional white-space followed by either an &quot;=&quot; or a &quot;:&quot;, followed by optional white-space and the values, the value is assigned to the option. The values &quot;no&quot; and &quot;false&quot; (case insensitive) are aliases for 0. The values &quot;yes&quot; and &quot;true&quot; are aliases to -1 (-1 being a true value).</p>
<p>Between parens is the corresponding command-line option.</p>
<dl> 
<dt>unified (-u)</dt> 
<dd>If you prefer unified-diff over old-style diff by default, set this to the desired number of context lines:  <pre> unified : 3
    </pre> <p>The default is undefined</p> </dd> 
<dt>markers (-m)</dt> 
<dd> <pre> markers : false
    </pre> <p>Defines if markers should be used under changed characters. The default is to use colors only. The &quot;-m&quot; command line option will toggle the option when set from a configuration file.</p> </dd> 
<dt>ascii (-a)</dt> 
<dd> <pre> ascii   : false
    </pre> <p>Defines to use ASCII markers instead of Unicode markers. The default is to use Unicode markers.</p> </dd> 
<dt>reverse (-r)</dt> 
<dd> <pre> reverse : false
    </pre> <p>Defines if changes are displayed as foreground-color over background-color or background-color over foreground-color. The default is &quot;false&quot;, so it will color the changes with the appropriate color (&quot;new&quot; or &quot;old&quot;) over the default background color.</p> </dd> 
<dt>swap (-s)</dt> 
<dd> <pre> swap    : false
    </pre> <p>Swap the colors for new and old.</p> </dd> 
<dt>new (--new)</dt> 
<dd> <pre> new     : green
    </pre> <p>Defines the color to be used for added text. The default is &quot;green&quot;.</p> <p>The color &quot;none&quot; is also accepted and disables this color.</p> <p>Any color accepted by Term::ANSIColor is allowed. Any other color will result in a warning. This option can include &quot;bold&quot; either as prefix or as suffix.</p> <p>This option may also be specified as</p>  <pre> new-color
 new_color
 new-colour
 new_colour
    </pre> </dd> 
<dt>old (--old)</dt> 
<dd> <pre> old     : red
    </pre> <p>Defines the color to be used for deleted text. The default is &quot;red&quot;.</p> <p>The color &quot;none&quot; is also accepted and disables this color.</p> <p>Any color accepted by Term::ANSIColor is allowed. Any other color will result in a warning. This option can include &quot;bold&quot; either as prefix or as suffix.</p> <p>This option may also be specified as</p>  <pre> old-color
 old_color
 old-colour
 old_colour
    </pre> </dd> 
<dt>bg (--bg)</dt> 
<dd> <pre> bg      : white
    </pre> <p>Defines the color to be used as background for changed text. The default is &quot;white&quot;.</p> <p>The color &quot;none&quot; is also accepted and disables this color.</p> <p>Any color accepted by Term::ANSIColor is allowed. Any other color will result in a warning. The &quot;bold&quot; attribute is not allowed.</p> <p>This option may also be specified as</p>  <pre> bg-color
 bg_color
 bg-colour
 bg_colour
 background
 background-color
 background_color
 background-colour
 background_colour
    </pre> </dd> 
<dt>header (-H --header --HC=color --header-color=color)</dt> 
<dd> <pre> header  : 1
 header  : blue_on_white
    </pre> <p>Defines if a header is displayed above the diff (default is 1), supported colors are allowed.</p> <p>If the value is a valid supported color, it will show the header in that color scheme. To disable the header set it to 0 in the RC file or use &quot;--no-header&quot; as a command line argument.</p> </dd> 
<dt>old-label</dt> 
 
<dt>new-label</dt> 
<dd>Defines the tag(s) in the header for the source file(s)/stream(s).  <pre> App::ccdiff::ccdiff ($left, $right);
 =&gt;
 &lt; *STDIN  Fri Nov  7 10:14:51 2025
 &gt; *STDIN  Fri Nov  7 10:14:51 2025
 App::ccdiff::ccdiff ($left, $right,
    { &quot;old-label&quot; =&gt; &quot;OLD&quot;, &quot;new-label&quot; =&gt; &quot;NEW&quot; });
 =&gt;
 &lt; OLD     Fri Nov  7 10:14:51 2025
 &gt; NEW     Fri Nov  7 10:14:51 2025
    </pre> </dd> 
<dt>verbose</dt> 
<dd> <pre> verbose : cyan
    </pre> <p>Defines the color to be used as color for the verbose tag. The default is &quot;cyan&quot;. This color will only be used under &quot;--verbose&quot;.</p> <p>The color &quot;none&quot; is also accepted and disables this color.</p> <p>Any color accepted by Term::ANSIColor is allowed. Any other color will result in a warning.</p> <p>This option may also be specified as</p>  <pre> verbose-color
 verbose_color
 verbose-colour
 verbose_colour
    </pre> </dd> 
<dt>utf8 (-U)</dt> 
<dd> <pre> utf8    : yes
    </pre> <p>Defines whether all I/O is to be interpreted as UTF-8. The default is &quot;no&quot;.</p> <p>This option may also be specified as</p>  <pre> unicode
 utf
 utf-8
    </pre> </dd> 
<dt>index (-I)</dt> 
<dd> <pre> index   : no
    </pre> <p>Defines if the position indication for a change chunk is prefixed with an index number. The default is &quot;no&quot;. The index is 1-based.</p> <p>Without this option, the position indication would be like</p>  <pre> 5,5c5,5
 19,19d18
 42a42,42
    </pre> <p>with this option, it would be</p>  <pre> [001] 5,5c5,5
 [002] 19,19d18
 [005] 42a42,42
    </pre> <p>When this option contains a positive integer, &quot;ccdiff&quot; will only show the diff chunk with that index.</p> </dd> 
<dt>emacs</dt> 
<dd> <pre> emacs   : no
    </pre> <p>If this option is yes/true, calling &quot;ccdiff&quot; with just one single argument, and that argument being an existing file, the arguments will act as</p>  <pre> $ ccdiff file~ file
    </pre> <p>if file~ exists.</p> </dd> 
<dt>threshold (-t)</dt> 
<dd> <pre> threshold : 2
    </pre> <p>Defines the number of lines a change block may differ before the fall-back of horizontal diff to vertical diff.</p> </dd> 
<dt>heuristics (-h)</dt> 
<dd> <pre> heuristics : 40
    </pre> <p>Defines the percentage of character-changes a change block may differ before the fall-back of horizontal diff to vertical diff. The default is undefined, meaning no fallback based on heuristics.</p> </dd> 
<dt>ellipsis (-e)</dt> 
<dd> <pre> ellipsis : 0
    </pre> <p>Defines the number of characters to keep on each side of a horizontal-equal segment. The default is 0, meaning to not compress. See also &quot;chr_eli&quot;.</p> </dd> 
<dt>chr_old</dt> 
<dd> <pre> chr_old : U+25BC
    </pre> <p>Defines the character used to indicate the position of removed text on the line below the text when option &quot;-m&quot; is in effect.</p> </dd> 
<dt>chr_new</dt> 
<dd> <pre> chr_new : U+25B2
    </pre> <p>Defines the character used to indicate the position of added text on the line below the text when option &quot;-m&quot; is in effect.</p> </dd> 
<dt>chr_cml</dt> 
<dd> <pre> chr_cml : U+21B1
    </pre> <p>Defines the character used to indicate the starting position of changed text in a line when verbose level is 3 and up.</p> </dd> 
<dt>chr_cmr</dt> 
<dd> <pre> chr_cmr : U+21B0
    </pre> <p>Defines the character used to indicate the ending position of changed text in a line when verbose level is 3 and up.</p> </dd> 
<dt>chr_eli</dt> 
<dd> <pre> chr_eli : U+2508
    </pre> <p>Defines the character used to indicate omitted text in large unchanged text when &quot;--ellipsis&quot;/&quot;-e&quot; is in effect.</p> <p>This character is not equally well visible on all terminals or in all fonts, so you might want to change it to something that stands out better in your environment. Possible suggestions:</p>  <pre> … U+2026 HORIZONTAL ELLIPSIS
 ‴ U+2034 TRIPLE PRIME
 ‷ U+2037 REVERSED TRIPLE PRIME
 ↔ U+2194 LEFT RIGHT ARROW
 ↭ U+21ad LEFT RIGHT WAVE ARROW
 ↮ U+21ae LEFT RIGHT ARROW WITH STROKE
 ↹ U+21b9 LEFTWARDS ARROW TO BAR OVER RIGHTWARDS ARROW TO BAR
 ⇄ U+21c4 RIGHTWARDS ARROW OVER LEFTWARDS ARROW
 ⇆ U+21c6 LEFTWARDS ARROW OVER RIGHTWARDS ARROW
 ⇎ U+21ce LEFT RIGHT DOUBLE ARROW WITH STROKE
 ⇔ U+21d4 LEFT RIGHT DOUBLE ARROW
 ⇹ U+21f9 LEFT RIGHT ARROW WITH VERTICAL STROKE
 ⇼ U+21fc LEFT RIGHT ARROW WITH DOUBLE VERTICAL STROKE
 ⇿ U+21ff LEFT RIGHT OPEN-HEADED ARROW
 ≋ U+224b TRIPLE TILDE
 ┄ U+2504 BOX DRAWINGS LIGHT TRIPLE DASH HORIZONTAL
 ┅ U+2505 BOX DRAWINGS HEAVY TRIPLE DASH HORIZONTAL
 ┈ U+2508 BOX DRAWINGS LIGHT QUADRUPLE DASH HORIZONTAL
 ┉ U+2509 BOX DRAWINGS HEAVY QUADRUPLE DASH HORIZONTAL
 ⧻ U+29fb TRIPLE PLUS
 ⬌ U+2b0c LEFT RIGHT BLACK ARROW
    </pre> </dd> 
<dt>chr_eli_v</dt> 
<dd> <pre> chr_eli_v : U+21A4U+21A6
    </pre> <p>When using &quot;--ellipsis&quot; with &quot;--verbose&quot; level 2 or up, the single character indicator will be replaced with this character. If it is 2 characters wide, the length of the compressed part is put between the characters.</p> <p>A suggested alternative might be U+21E4U+21E5</p> </dd> 
<dt>iwbZusePP</dt> 
<dd>As Algorithm::Diff::XS is fast but is not 100% drop-in compliant with Algorithm::Diff and options &quot;-i&quot;, &quot;-w&quot;, &quot;-b&quot;, and &quot;-Z&quot; are likely to not work in the &quot;XS&quot; version, this option allows automatic switching to the slower version if any of these options is selected.</dd>
</dl> <h2>Git integration</h2>
<p>You can use ccdiff to show diffs in git. It may work like this:</p>

<pre> $ git config --global diff.tool ccdiff
 $ git config --global difftool.prompt false
 $ git config --global difftool.ccdiff.cmd 'ccdiff --utf-8 -u -r $LOCAL $REMOTE'
 $ git difftool SHA~..SHA
 $ wget https://github.com/Tux/App-ccdiff/raw/master/Files/git-ccdiff \
    -O ~/bin/git-ccdiff
 $ perl -pi -e 's{/pro/bin/perl}{/usr/bin/env perl}' ~/bin/git-ccdiff
 $ chmod 755 ~/bin/git-ccdiff
 $ git ccdiff SHA
</pre>
<p>Of course you can use &quot;curl&quot; instead of &quot;wget&quot; and you can choose your own (fixed) path to &quot;perl&quot; instead of using &quot;/usr/bin/env&quot;.</p>
<p>From then on you can do</p>

<pre> $ git ccdiff
 $ git ccdiff 5c5a39f2
</pre> <h2>CAVEATS</h2>
<p>Due to the implementation, where both sides of the comparison are completely kept in memory, this tool might not be able to deal with (very) large datasets.</p> <h3>Speed</h3>
<p>There are situations where Algorithm::Diff takes considerably more time compared to e.g. GNU diff. Installing Algorithm::Diff::XS will make &quot;ccdiff&quot; a lot faster. &quot;ccdiff&quot; will choose Algorithm::Diff::XS if available.</p>
<p>Note however that options like &quot;-i&quot;, &quot;-w&quot;, &quot;-b&quot;, and &quot;-Z&quot; are likely to be a no-op in Algorithm::Diff::XS, as that has not been implemented and it is rather unlikely it will be. Choose &quot;--dc=pp&quot; then. If you want this switch always, set &quot;iwbZusePP = 1&quot; in one of your &quot;Configuration files&quot;.</p> <h2>SEE ALSO</h2>
<p>Algorithm::Diff::XS, Algorithm::Diff, Text::Diff</p> <h2>AUTHOR</h2>
<p>H.Merijn Brand</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2018-2026 H.Merijn Brand.  All rights reserved.
</pre>
<p>This library is free software; you can redistribute and/or modify it under the same terms as The Artistic License 2.0.</p>
