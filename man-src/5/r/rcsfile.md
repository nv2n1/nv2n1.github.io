---
title: "rcsfile(5)"
name: "rcsfile"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rcsfile/"
description: "rcsfile – RCS file format"
---

<p>rcsfile – RCS file format</p> <h2>DESCRIPTION</h2>
<p>An RCS file's contents are described by the grammar below.</p>
<p>The text is free format: space, backspace, tab, newline, vertical tab, form feed, and carriage return (collectively, <i>white space</i>) have no significance except in strings. However, white space cannot appear within an id, num, or sym, and an RCS file must end with a newline.</p>
<p>Strings are enclosed by <b>@</b>. If a string contains a <b>@</b>, it must be doubled; otherwise, strings can contain arbitrary binary data.</p>
<p>The meta syntax uses the following conventions: `|' (bar) separates alternatives; `{' and `}' enclose optional phrases; `{' and `}*' enclose phrases that can be repeated zero or more times; `{' and '}+' enclose phrases that must appear at least once and can be repeated; Terminal symbols are in <b>boldface</b>; nonterminal symbols are in <i>italics</i>.</p>

<pre><i>rcstext</i>	::=	<i>admin</i> {<i>delta</i>}* <i>desc</i> {<i>deltatext</i>}*</pre>
<pre><i>admin</i>	::=	<b>head</b>	{<i>num</i>}<b>;</b>
		{ <b>branch</b>	{<i>num</i>}<b>;</b> }
		<b>access</b>	{<i>id</i>}*<b>;</b>
		<b>symbols</b>	{<i>sym</i> <b>:</b> <i>num</i>}*<b>;</b>
		<b>locks</b>	{<i>id</i> <b>:</b> <i>num</i>}*<b>;</b>  {<b>strict  ;</b>}
		{ <b>integrity</b>	{<i>intstring</i>}<b>;</b> }
		{ <b>comment</b>	{<i>string</i>}<b>;</b> }
		{ <b>expand</b>	{<i>string</i>}<b>;</b> }</pre>
<pre><i>delta</i>	::=	<i>num</i>
		<b>date</b>	<i>num</i><b>;</b>
		<b>author</b>	<i>id</i><b>;</b>
		<b>state</b>	{<i>id</i>}<b>;</b>
		<b>branches</b>	{<i>num</i>}*<b>;</b>
		<b>next</b>	{<i>num</i>}<b>;</b>
		{ <b>commitid</b> <i>sym</i><b>;</b> }</pre>
<pre><i>desc</i>	::=	<b>desc</b>	<i>string</i></pre>
<pre><i>deltatext</i>	::=	<i>num</i>
		<b>log</b>	<i>string</i>
		<b>text</b>	<i>string</i></pre>
<pre><i>num</i>	::=	{<i>digit</i> | <b>.</b>}+</pre>
<pre><i>digit</i>	::=	<b>0</b> | <b>1</b> | <b>2</b> | <b>3</b> | <b>4</b> | <b>5</b> | <b>6</b> | <b>7</b> | <b>8</b> | <b>9</b></pre>
<pre><i>id</i>	::=	{<i>idchar</i> | <b>.</b>}+</pre>
<pre><i>sym</i>	::=	{<i>idchar</i>}+</pre>
<pre><i>idchar</i>	::=	any visible graphic character except <i>special</i></pre>
<pre><i>special</i>	::=	<b>$</b> | <b>,</b> | <b>.</b> | <b>:</b> | <b>;</b> | <b>@</b></pre>
<pre><i>string</i>	::=	<b>@</b>{any character, with <b>@</b> doubled}*<b>@</b></pre>
<pre><i>word</i>	::=	<i>id</i> | <i>num</i> | <i>string</i> | <b>:</b></pre>
<pre><i>intchar</i>	::=	any character, except <b>@</b></pre>
<pre><i>thirdp</i>	::=	<b>^L</b> {<i>intchar</i>}*</pre>
<pre><i>intstring</i>	::=	<b>@</b> {<i>intchar</i>}* {<i>thirdp</i>}* <b>@</b></pre>
<p>In releases prior to 5.8 (2011-08-30), the grammar included the <i>newphrase</i> production and used it in the <i>admin</i>, <i>delta</i> and <i>deltatext</i> productions. This allowed third-party programs to interoperate with RCS by storing opaque (to RCS) data in the file. As of 5.8, in the name of progress (towards more systematic file integrity support), the only area reserved for third-party interop is in the (string) value of the <i>integrity</i> field, specifically after the first <b>^L</b> (formfeed). A further restriction (for all programs) is that the <i>integrity</i> value must not contain <b>@</b>.</p>
<p>Identifiers are case sensitive. Keywords are in lower case only. The sets of keywords and identifiers can overlap. In most environments RCS uses the ISO 8859/1 encoding: visible graphic characters are codes 041-176 and 240-377, and white space characters are codes 010-015 and 040.</p>
<p>Dates, which appear after the <b>date</b> keyword, are of the form <i>Y</i><b>.</b><i>mm</i><b>.</b><i>dd</i><b>.</b><i>hh</i><b>.</b><i>mm</i><b>.</b><i>ss</i>, where <i>Y</i> is the year, <i>mm</i> the month (01-12), <i>dd</i> the day (01-31), <i>hh</i> the hour (00-23), <i>mm</i> the minute (00-59), and <i>ss</i> the second (00-60). <i>Y</i> contains just the last two digits of the year for years from 1900 through 1999, and all the digits of years thereafter. Dates use the Gregorian calendar; times use UTC.</p>
<p>The <i>delta</i> nodes form a tree. All nodes whose numbers consist of a single pair (e.g., 2.3, 2.1, 1.3, etc.) are on the trunk, and are linked through the <b>next</b> field in order of decreasing numbers. The <b>head</b> field in the <i>admin</i> node points to the head of that sequence (i.e., contains the highest pair). The <b>branch</b> node in the admin node indicates the default branch (or revision) for most RCS operations. If empty, the default branch is the highest branch on the trunk.</p>
<p>All <i>delta</i> nodes whose numbers consist of 2<i>n</i> fields (<i>n</i>≥2) (e.g., 3.1.1.1, 2.1.2.2, etc.) are linked as follows. All nodes whose first 2<i>n</i>-1 number fields are identical are linked through the <b>next</b> field in order of increasing numbers. For each such sequence, the <i>delta</i> node whose number is identical to the first 2<i>n</i>-2 number fields of the deltas on that sequence is called the branchpoint. The <b>branches</b> field of a node contains a list of the numbers of the first nodes of all sequences for which it is a branchpoint. This list is ordered in increasing numbers.</p>
<p>The following diagram shows an example of an RCS file's organization.</p>
<pre>                           Head
                             |
                             |
                             v                        / \
                         ---------                   /   \
   / \          / \      |       |      / \         /     \
  /   \        /   \     |  2.1  |     /   \       /       \
 /     \      /     \    |       |    /     \     /         \
/1.2.1.3\    /1.3.1.1\   |       |   /1.2.2.2\   /1.2.2.1.1.1\
---------    ---------   ---------   ---------   -------------
    ^            ^           |           ^             ^
    |            |           |           |             |
    |            |           v           |             |
   / \           |       ---------      / \            |
  /   \          |       \  1.3  /     /   \           |
 /     \         ---------\     /     /     \-----------
/1.2.1.1\      1.3.1       \   /     /1.2.2.1\     1.2.2.1.1
---------                   \ /      ---------
    ^                        |           ^
    |                        |           |
    |                        v           |
    |                    ---------       |
    |                    \  1.2  /       |
    ----------------------\     /---------
  1.2.1                    \   /       1.2.2
                            \ /
                             |
                             |
                             v
                         ---------
                         \  1.1  /
                          \     /
                           \   /
                            \ /
</pre> <h2>IDENTIFICATION</h2>
<p>Author: Walter F. Tichy. <br/> Manual Page Revision: 5.10.1; Release Date: 2026-07-14. <br/> Copyright © 2010-2022 Thien-Thi Nguyen. <br/> Copyright © 1990, 1991, 1992, 1993, 1994, 1995 Paul Eggert. <br/> Copyright © 1982, 1988, 1989 Walter F. Tichy.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ci/">ci</a></b>(1), <b><a href="/docs/linux/man/1-co/">co</a></b>(1), <b><a href="/docs/linux/man/1-ident/">ident</a></b>(1), <b><a href="/docs/linux/man/1-rcs/">rcs</a></b>(1), <b><a href="/docs/linux/man/1-rcsclean/">rcsclean</a></b>(1), <b><a href="/docs/linux/man/1-rcsdiff/">rcsdiff</a></b>(1), <b><a href="/docs/linux/man/1-rcsmerge/">rcsmerge</a></b>(1), <b><a href="/docs/linux/man/1-rlog/">rlog</a></b>(1).</p>
<p>Walter F. Tichy, RCS--A System for Version Control, <i>Software--Practice &amp; Experience</i> <b>15</b>, 7 (July 1985), 637-654.</p>
<p>The full documentation for RCS is maintained as a Texinfo manual. If the <b><a href="/docs/linux/man/1-info/">info</a></b>(1) and RCS programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info rcs</b></dd>
</dl>
<p>should give you access to the complete manual. Additionally, the RCS homepage:</p>
<dl> 
 
<dd><b>http://www.gnu.org/software/rcs/</b></dd>
</dl>
<p>has news and links to the latest release, development site, etc.</p>
