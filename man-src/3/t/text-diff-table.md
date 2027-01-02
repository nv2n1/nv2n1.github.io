---
title: "Text::Diff::Table(3)"
name: "text-diff-table"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-diff-table/"
description: "Text::Diff::Table – This is a plugin output formatter for Text::Diff that generates \"table\" style diffs:"
---

<pre>  Text::Diff::Table - Text::Diff plugin to generate &quot;table&quot; format output
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Diff;
  
  diff \@a, $b, { STYLE =&gt; "Table" };</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin output formatter for Text::Diff that generates &quot;table&quot; style diffs:</p>

<pre>  +--+----------------------------------+--+------------------------------+
  |  |../Test-Differences-0.2/MANIFEST  |  |../Test-Differences/MANIFEST  |
  |  |Thu Dec 13 15:38:49 2001          |  |Sat Dec 15 02:09:44 2001      |
  +--+----------------------------------+--+------------------------------+
  |  |                                  * 1|Changes                       *
  | 1|Differences.pm                    | 2|Differences.pm                |
  | 2|MANIFEST                          | 3|MANIFEST                      |
  |  |                                  * 4|MANIFEST.SKIP                 *
  | 3|Makefile.PL                       | 5|Makefile.PL                   |
  |  |                                  * 6|t/00escape.t                  *
  | 4|t/00flatten.t                     | 7|t/00flatten.t                 |
  | 5|t/01text_vs_data.t                | 8|t/01text_vs_data.t            |
  | 6|t/10test.t                        | 9|t/10test.t                    |
  +--+----------------------------------+--+------------------------------+
</pre>
<p>This format also goes to some pains to highlight &quot;invisible&quot; characters on differing elements by selectively escaping whitespace. Each element is split in to three segments (leading whitespace, body, trailing whitespace). If whitespace differs in a segment, that segment is whitespace escaped.</p>
<p>Here is an example of the selective whitespace.</p>

<pre>  +--+--------------------------+--------------------------+
  |  |demo_ws_A.txt             |demo_ws_B.txt             |
  |  |Fri Dec 21 08:36:32 2001  |Fri Dec 21 08:36:50 2001  |
  +--+--------------------------+--------------------------+
  | 1|identical                 |identical                 |
  * 2|        spaced in         |        also spaced in    *
  * 3|embedded space            |embedded        tab       *
  | 4|identical                 |identical                 |
  * 5|        spaced in         |\ttabbed in               *
  * 6|trailing spaces\s\s\n     |trailing tabs\t\t\n       *
  | 7|identical                 |identical                 |
  * 8|lf line\n                 |crlf line\r\n             *
  * 9|embedded ws               |embedded\tws              *
  +--+--------------------------+--------------------------+
</pre>
<p>Here's why the lines do or do not have whitespace escaped:</p>
<dl> 
<dt>lines 1, 4, 7 don't differ, no need.</dt> 
 
<dt>lines 2, 3 differ in non-whitespace, no need.</dt> 
 
<dt>lines 5, 6, 8, 9 all have subtle ws changes.</dt> 

</dl>
<p>Whether or not line 3 should have that tab character escaped is a judgement call; so far I'm choosing not to.</p> <h2>UNICODE</h2>
<p>To output the raw unicode characters consult the documentation of Text::Diff::Config. You can set the &quot;DIFF_OUTPUT_UNICODE&quot; environment variable to 1 to output it from the command line. For more information, consult this bug: &lt;https://rt.cpan.org/Ticket/Display.html?id=54214&gt; .</p> <h2>LIMITATIONS</h2>
<p>Table formatting requires buffering the entire diff in memory in order to calculate column widths. This format should only be used for smaller diffs.</p>
<p>Assumes tab stops every 8 characters, as $DIETY intended.</p>
<p>Assumes all character codes &gt;= 127 need to be escaped as hex codes, ie that the user's terminal is ASCII, and not even &quot;high bit ASCII&quot;, capable. This can be made an option when the need arises.</p>
<p>Assumes that control codes (character codes 0..31) that don't have slash-letter escapes (&quot;\n&quot;, &quot;\r&quot;, etc) in Perl are best presented as hex escapes (&quot;\x01&quot;) instead of octal (&quot;\001&quot;) or control-code (&quot;\cA&quot;) escapes.</p> <h2>AUTHOR</h2>
<p>Barrie Slaymaker &lt;barries@slaysys.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2001 Barrie Slaymaker, All Rights Reserved.</p>
<p>You may use this software under the terms of the GNU public license, any version, or the Artistic license.</p>
