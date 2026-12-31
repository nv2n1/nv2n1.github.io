---

title: "par(1)"
name: "par"
section: "1"
letter: "p"
url: "/docs/linux/man/1-par/"
description: "par – filter for reformatting paragraphs"
---

<p>par – filter for reformatting paragraphs</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>par</b></dt> 
<dd><b>[ help</b><i> ]</i> <b>[ version</b><i> ]</i> <b>[ B</b><i>opset ]</i> <b>[ P</b><i>opset ]</i> <b>[ Q</b><i>opset ]</i> <b>[ W</b><i>opset ]</i> <b>[ Z</b><i>opset ]</i> <b>[ h</b><i>[hang] ]</i> <b>[ p</b><i>[prefix] ]</i> <b>[ r</b><i>[repeat] ]</i> <b>[ s</b><i>[suffix] ]</i> <b>[ T</b><i>[Tab] ]</i> <b>[ w</b><i>[width] ]</i> <b>[ b</b><i>[body] ]</i> <b>[ c</b><i>[cap] ]</i> <b>[ d</b><i>[div] ]</i> <b>[ E</b><i>[Err] ]</i> <b>[ e</b><i>[expel] ]</i> <b>[ f</b><i>[fit] ]</i> <b>[ g</b><i>[guess] ]</i> <b>[ j</b><i>[just] ]</i> <b>[ l</b><i>[last] ]</i> <b>[ q</b><i>[quote] ]</i> <b>[ R</b><i>[Report] ]</i> <b>[ t</b><i>[touch] ]</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>par</b> is a filter which copies its input to its output, changing all white characters (except newlines) to spaces, and reformatting each paragraph. Paragraphs are separated by protected, blank, and bodiless lines (see the <small>TERMINOLOGY</small> section for definitions), and optionally delimited by indentation (see the <b>d</b> option in the <small>OPTIONS</small> section).</p>
<p>Each output paragraph is generated from the corresponding input paragraph as follows:</p> <p>1) An optional prefix and/or suffix is removed from each input line.</p>
<p>2) The remainder is divided into words (separated by spaces).</p>
<p>3) The words are joined into lines to make an eye-pleasing paragraph.</p>
<p>4) The prefixes and suffixes are reattached.</p> <p>If there are suffixes, spaces are inserted before them so that they all end in the same column.</p> <h2>QUICK START</h2>
<p><b>par</b> is necessarily complex. For those who wish to use it immediately and understand it later, assign the <b>PARINIT</b> environment variable the following value:</p>
<dl> 
 
<dd>rTbgqR B=.,?'_A_a_@ Q=_s&gt;|</dd>
</dl>
<p>The spaces, question mark, apostrophe, greater-than sign, and vertical bar will probably have to be escaped or quoted to prevent your shell from interpreting them.</p>
<p>The documentation, though precise, is unfortunately not well-written for the end-user. Your best bet is probably to read quickly the <small>DESCRIPTION,</small> <small>TERMINOLOGY,</small> <small>OPTIONS,</small> and <small>ENVIRONMENT</small> sections, then read carefully the <small>EXAMPLES</small> section, referring back to the <small>OPTIONS</small> and <small>TERMINOLOGY</small> sections as needed.</p>
<p>For the &quot;power user&quot;, a full understanding of <b>par</b> will require multiple readings of the <small>TERMINOLOGY,</small> <small>OPTIONS,</small> <small>DETAILS,</small> and <small>EXAMPLES</small> sections.</p> <h2>TERMINOLOGY</h2>
<p>Miscellaneous terms:</p> <dl> 
<dt>charset syntax</dt> 
<dd>A way of representing a set of characters as a string. The set includes exactly those characters which appear in the string, except that the underscore (_) is an escape character. Whenever it appears, it must begin one of the following escape sequences:</dd>
</dl> <p>__ = an underscore</p>
<p>_s = a space</p>
<p>_S = all space characters</p>
<p>_b = a backslash (\)</p>
<p>_q = a single quote (')</p>
<p>_Q = a double quote (&quot;)</p>
<p>_A = all upper case letters</p>
<p>_a = all lower case letters</p>
<p>_@ = all neither-case letters</p>
<p>_0 = all decimal digits</p>
<p>_x<i>hh</i> = the character represented by the two hexadecimal digits <i>hh</i> (which may be upper or lower case)</p> <dl> 
 
<dd>The NUL character must not appear in the string, but it may be included in the set with the _x00 sequence.</dd> 
 
<dd>The exact meanings of _S, _A, _a, _@, and _0 are locale-dependent. (Actually, all locales are supposed to agree on _0, but not on the others.) In the default &quot;C&quot; locale: _S includes only space, formfeed, newline, carriage return, tab, and vertical tab; _A includes only A through Z; _a includes only a through z; _@ includes nothing; and _0 includes only 0 through 9.</dd> 
<dt>error</dt> 
<dd>A condition which causes <b>par</b> to abort. See the <small>DIAGNOSTICS</small> section.</dd> 
<dt>IP</dt> 
<dd>Input paragraph.</dd> 
<dt>OP</dt> 
<dd>Output paragraph.</dd> 
<dt>parameter</dt> 
<dd>A symbol which may take on unsigned integral values. There are several parameters whose values affect the behavior of <b>par</b>. Parameters can be assigned values using command line options.</dd>
</dl> <p>Types of characters:</p> <dl> 
<dt>alphanumeric character</dt> 
<dd>An alphabetic character or decimal digit, _A_a_@_0 in charset syntax (see above).</dd> 
<dt>body character</dt> 
<dd>A member of the set of characters defined by the <b>PARBODY</b> environment variable (see the <small>ENVIRONMENT</small> section) and/or the <b>B</b> option (see the <small>OPTIONS</small> section).</dd> 
<dt>protective character</dt> 
<dd>A member of the set of characters defined by the <b>PARPROTECT</b> environment variable and/or the <b>P</b> option.</dd> 
<dt>quote character</dt> 
<dd>A member of the set of characters defined by the <b>PARQUOTE</b> environment variable and/or the <b>Q</b> option.</dd> 
<dt>terminal character</dt> 
<dd>A member of the set of characters defined by the <b>Z</b> option. Initially, before any <b>Z</b> options have been processed, the set contains period, question mark, exclamation point, and colon.</dd> 
<dt>white character</dt> 
<dd>A member of the set of characters defined by the <b>W</b> option. Initially, before any <b>W</b> options have been processed, the set contains space, formfeed, newline, carriage return, tab, and vertical tab.</dd>
</dl> <p>Functions:</p> <dl> 
<dt>comprelen</dt> 
<dd>Given a non-empty sequence <i>S</i> of lines, let <i>c</i> be their longest common prefix. If the parameter <i>body</i> is 0, place a divider just after the leading non-body characters in <i>c</i> (at the beginning if there are none). If <i>body</i> is 1, place the divider just after the last non-space non-body character in <i>c</i> (at the beginning if there is none), then advance the divider over any immediately following spaces. The comprelen of <i>S</i> is the number of characters preceding the divider.</dd> 
<dt>comsuflen</dt> 
<dd>Given a non-empty sequence <i>S</i> of lines, let <i>p</i> be the comprelen of <i>S</i>. Let <i>T</i> be the set of lines which result from stripping the first <i>p</i> characters from each line in <i>S</i>. Let <i>c</i> be the longest common suffix of the lines in <i>T</i>. If <i>body</i> is 0, place a divider just before the trailing non-body characters in <i>c</i> (at the end if there are none), then advance the divider over all but the last of any immediately following spaces. If <i>body</i> is 1, place the divider just before the first non-space non-body character, then back up the divider over one immediately preceding space if there is one. The comsuflen of <i>S</i> is the number of characters following the divider.</dd> 
<dt>fallback prelen (suflen)</dt> 
<dd>The fallback prelen (suflen) of an IP is: the comprelen (comsuflen) of the IP, if the IP contains at least two lines; otherwise, the comprelen (comsuflen) of the block containing the IP, if the block contains at least two lines; otherwise, the length of the longer of the prefixes (suffixes) of the bodiless lines just above and below the block, if the segment containing the block has any bodiless lines; otherwise, 0. (See below for the definitions of block, segment, and bodiless line.)</dd> 
<dt>augmented fallback prelen</dt> 
<dd>Let <i>fp</i> be the fallback prelen of an IP. If the IP contains more than one line, or if <i>quote</i> is 0, then the augmented fallback prelen of the IP is simply <i>fp</i>. Otherwise, it is <i>fp</i> plus the number of quote characters immediately following the first <i>fp</i> characters of the line.</dd> 
<dt>quoteprefix</dt> 
<dd>The quoteprefix of a line is the longest string of quote characters appearing at the beginning of the line, after this string has been stripped of any trailing spaces.</dd>
</dl> <p>Types of lines:</p> <dl> 
<dt>blank line</dt> 
<dd>An empty line, or a line whose first character is not protective and which contains only spaces.</dd> 
<dt>protected line</dt> 
<dd>An input line whose first character is protective.</dd> 
<dt>bodiless line</dt> 
<dd>A line which is order <i>k</i> bodiless for some <i>k</i>.</dd> 
<dt>order <i>k</i> bodiless line</dt> 
<dd>There is no such thing as an order 0 bodiless line. Suppose <i>S</i> is a a contiguous subsequence of a segment (see below) containing at least two lines, containing no order <i>k</i>-1 bodiless lines, bounded above and below by order <i>k</i>-1 bodiless lines and/or the beginning/end of the segment. Let <i>p</i> and <i>s</i> be the comprelen and comsuflen of <i>S</i>. Any member of <i>S</i> which, if stripped of its first <i>p</i> and last <i>s</i> characters, would be blank (or, if the line was not inserted by the <i>quote</i> feature and the parameter <i>repeat</i> is non-zero, would consist of the same character repeated at least <i>repeat</i> times), is order <i>k</i> bodiless. The first <i>p</i> characters of the bodiless line comprise its prefix; the last <i>s</i> characters comprise its suffix. The character which repeats in the middle is called its repeat character. If the middle is empty, the space is taken to be its repeat character.</dd> 
<dt>vacant line</dt> 
<dd>A bodiless line whose repeat character is the space.</dd> 
<dt>superfluous line</dt> 
<dd>Only blank and vacant lines may be superfluous. If contiguous vacant lines lie at the beginning or end of a segment, they are all superfluous. But if they lie between two non-vacant lines within a segment, then all are superfluous except one—the one which contains the fewest non-spaces. In case of a tie, the first of the tied lines is chosen. Similarly, if contiguous blank lines lie outside of any segments at the beginning or end of the input, they are all superfluous. But if they lie between two segments and/or protected lines, then all are superfluous except the first.</dd>
</dl> <p>Groups of lines:</p> <dl> 
<dt>segment</dt> 
<dd>A contiguous sequence of input lines containing no protected or blank lines, bounded above and below by protected lines, blank lines, and/or the beginning/end of the input.</dd> 
<dt>block</dt> 
<dd>A contiguous subsequence of a segment containing no bodiless lines, bounded above and below by bodiless lines and/or the beginning/end of the segment.</dd>
</dl> <p>Types of words:</p> <dl> 
<dt>capitalized word</dt> 
<dd>If the parameter <i>cap</i> is 0, a capitalized word is one which contains at least one alphanumeric character, whose first alphanumeric character is not a lower case letter. If <i>cap</i> is 1, every word is considered a capitalized word. (See the <b>c</b> option in the <small>OPTIONS</small> section.)</dd> 
<dt>curious word</dt> 
<dd>A word which contains a terminal character <i>c</i> such that there are no alphanumeric characters in the word after <i>c</i>, but there is at least one alphanumeric character in the word before <i>c</i>.</dd>
</dl> <h2>OPTIONS</h2>
<p>Any command line argument may begin with one minus sign (-) which is ignored. Generally, more than one option may appear in a single command line argument, but there are exceptions: The <b>help</b>, <b>version</b>, <b>B</b>, <b>P</b>, and <b>Q</b> options must have whole arguments all to themselves.</p>
<dl> 
<dt><b>help</b></dt> 
<dd>Causes all remaining arguments to be ignored. No input is read. A usage message is printed on the output briefly describing the options used by <b>par</b>.</dd> 
<dt><b>version</b></dt> 
<dd>Causes all remaining arguments to be ignored. No input is read. &quot;par &quot; followed by its version number is printed on the output.</dd> 
<dt><b>B</b><i>opset</i></dt> 
<dd><i>op</i> is a single character, either an equal sign (=), a plus sign (+), or a minus sign (-), and <i>set</i> is a string using charset syntax. If <i>op</i> is an equal sign, the set of body characters is set to the character set defined by <i>set</i>. If <i>op</i> is a plus/minus sign, the characters in the set defined by <i>set</i> are added/removed to/from the existing set of body characters defined by the <b>PARBODY</b> environment variable and any previous B options. It is okay to add characters that are already in the set or to remove characters that are not in the set.</dd> 
<dt><b>P</b><i>opset</i></dt> 
<dd>Just like the <b>B</b> option, except that it applies to the set of protective characters.</dd> 
<dt><b>Q</b><i>opset</i></dt> 
<dd>Just like the <b>B</b> option, except that it applies to the set of quote characters.</dd> 
<dt><b>W</b><i>opset</i></dt> 
<dd>Just like the <b>B</b> option, except that it applies to the set of white characters.</dd> 
<dt><b>Z</b><i>opset</i></dt> 
<dd>Just like the <b>B</b> option, except that it applies to the set of terminal characters.</dd>
</dl>
<p>All remaining options are used to set values of parameters. Values set by command line options hold for all paragraphs. Unset parameters are given default values. Any parameters whose default values depend on the IP (namely <i>prefix</i> and <i>suffix</i>), if left unset, are recomputed separately for each paragraph.</p>
<p>The approximate role of each variable is described here. See the <small>DETAILS</small> section for the rest of the story.</p>
<p>The first six parameters, <i>hang</i>, <i>prefix</i>, <i>repeat</i>, <i>suffix</i>, <i>Tab</i>, and <i>width</i>, may be set to any unsigned decimal integer less than 10000.</p>
<dl> 
<dt><b>h[</b><i>hang]</i></dt> 
<dd>Mainly affects the default values of <i>prefix</i> and <i>suffix</i>. Defaults to 0. If the <b>h</b> option is given without a number, the value 1 is inferred. (See also the <b>p</b> and <b>s</b> options.)</dd> 
<dt><b>p[</b><i>prefix]</i></dt> 
<dd>The first <i>prefix</i> characters of each line of the OP are copied from the first <i>prefix</i> characters of the corresponding line of the IP. If there are more than <i>hang</i>+1 lines in the IP, the default value is the comprelen of all the lines in the IP except the first <i>hang</i> of them. Otherwise, the default value is the augmented fallback prelen of the IP. If the <b>p</b> option is given without a number, <i>prefix</i> is unset, even if it had been set earlier. (See also the <b>h</b> and <b>q</b> options.)</dd> 
<dt><b>r[</b><i>repeat]</i></dt> 
<dd>If <i>repeat</i> is non-zero, bodiless lines have the number of instances of their repeat characters increased or decreased until the length of the line is <i>width</i>. The exact value of <i>repeat</i> affects the definition of bodiless line. Defaults to 0. If the <b>r</b> option is given without a number, the value 3 is inferred. (See also the <b>w</b> option.)</dd> 
<dt><b>s[</b><i>suffix]</i></dt> 
<dd>The last <i>suffix</i> characters of each line of the OP are copied from the last <i>suffix</i> characters of the corresponding line of the IP. If there are more than <i>hang</i>+1 lines in the IP, the default value is the comsuflen of all the lines of the IP except the first <i>hang</i> of them. Otherwise, the default value is the fallback suflen of the IP. If the <b>s</b> option is given without a number, <i>suffix</i> is unset, even if it had been set earlier. (See also the <b>h</b> option.)</dd> 
<dt><b>T[</b><i>Tab]</i></dt> 
<dd>Tab characters in the input are expanded to spaces, assuming tab stops every <i>Tab</i> columns. Must not be 0. Defaults to 1. If the <b>T</b> option is given without a number, the value 8 is inferred.</dd> 
<dt><b>w[</b><i>width]</i></dt> 
<dd>No line in the OP may contain more than <i>width</i> characters, not including the trailing newlines. Defaults to 72. If the <b>w</b> option is given without a number, the value 79 is inferred.</dd>
</dl>
<p>The remaining thirteen parameters, <i>body</i>, <i>cap</i>, <i>div</i>, <i>Err</i>, <i>expel</i>, <i>fit</i>, <i>guess</i>, <i>invis</i>, <i>just</i>, <i>last</i>, <i>quote</i>, <i>Report</i>, and <i>touch</i>, may be set to either 0 or 1. If the number is absent in the option, the value 1 is inferred.</p>
<dl> 
<dt><b>b[</b><i>body]</i></dt> 
<dd>If <i>body</i> is 1, prefixes may not contain any trailing body characters, and suffixes may not contain any leading body characters. (Actually, the situation is complicated by space characters. See comprelen and comsuflen in the Terminology section.) If <i>body</i> is 0, prefixes and suffixes may not contain any body characters at all. Defaults to 0.</dd> 
<dt><b>c[</b><i>cap]</i></dt> 
<dd>If <i>cap</i> is 1, all words are considered capitalized. This currently affects only the application of the <b>g</b> option. Defaults to 0.</dd> 
<dt><b>d[</b><i>div]</i></dt> 
<dd>If <i>div</i> is 0, each block becomes an IP. If <i>div</i> is 1, each block is subdivided into IPs as follows: Let <i>p</i> be the comprelen of the block. Let a line's status be 1 if its (<i>p</i>+1)st character is a space, 0 otherwise. Every line in the block whose status is the same as the status of the first line will begin a new paragraph. Defaults to 0.</dd> 
<dt><b>E[</b><i>Err]</i></dt> 
<dd>If <i>Err</i> is 1, messages to the user (caused by the <b>help</b> and <b>version</b> options, or by errors) are sent to the error stream instead of the output stream. Defaults to 0.</dd> 
<dt><b>e[</b><i>expel]</i></dt> 
<dd>If <i>expel</i> is 1, superfluous lines are withheld from the output. Defaults to 0.</dd> 
<dt><b>f[</b><i>fit]</i></dt> 
<dd>If <i>fit</i> is 1 and <i>just</i> is 0, <b>par</b> tries to make the lines in the OP as nearly the same length as possible, even if it means making the OP narrower. Defaults to 0. (See also the <b>j</b> option.)</dd> 
<dt><b>g[</b><i>guess]</i></dt> 
<dd>If <i>guess</i> is 1, then when <b>par</b> is choosing line breaks, whenever it encounters a curious word followed by a capitalized word, it takes one of two special actions. If the two words are separated by a single space in the input, they will be merged into one word with an embedded non-breaking space. If the two words are separated by more than one space, or by a line break, <b>par</b> will insure that they are separated by two spaces, or by a line break, in the output. Defaults to 0.</dd> 
<dt><b>i[</b><i>invis]</i></dt> 
<dd>If <i>invis</i> is 1, then vacant lines inserted because <i>quote</i> is 1 are invisible; that is, they are not output. If <i>quote</i> is 0, <i>invis</i> has no effect. Defaults to 0. (See also the <b>q</b> option.)</dd> 
<dt><b>j[</b><i>just]</i></dt> 
<dd>If <i>just</i> is 1, <b>par</b> justifies the OP, inserting spaces between words so that all lines in the OP have length <i>width</i> (except the last, if <i>last</i> is 0). Defaults to 0. (See also the <b>w</b>, <b>l</b>, and <b>f</b> options.)</dd> 
<dt><b>l[</b><i>last]</i></dt> 
<dd>If <i>last</i> is 1, <b>par</b> tries to make the last line of the OP about the same length as the others. Defaults to 0.</dd> 
<dt><b>q[</b><i>quote]</i></dt> 
<dd>If <i>quote</i> is 1, then before each segment is scanned for bodiless lines, <b>par</b> supplies vacant lines between different quotation nesting levels as follows: For each pair of adjacent lines in the segment, (scanned from the top down) which have different quoteprefixes, one of two actions is taken. If <i>invis</i> is 0, and either line consists entirely of quote characters and spaces (or is empty), that line is truncated to the longest common prefix of the two lines (both are truncated if both qualify). Otherwise, a line consisting of the longest common prefix of the two lines is inserted between them. <i>quote</i> also affects the default value of <i>prefix</i>. Defaults to 0. (See also the <b>p</b> and <b>i</b> options.)</dd> 
<dt><b>R[</b><i>Report]</i></dt> 
<dd>If <i>Report</i> is 1, it is considered an error for an input word to contain more than <i>L</i> = (<i>width</i> - <i>prefix</i> - <i>suffix</i>) characters. Otherwise, such words are chopped after each <i>L</i>th character into shorter words. Defaults to 0.</dd> 
<dt><b>t[</b><i>touch]</i></dt> 
<dd>Has no effect if <i>suffix</i> is 0 or <i>just</i> is 1. Otherwise, if <i>touch</i> is 0, all lines in the OP have length <i>width</i>. If <i>touch</i> is 1, the length of the lines is decreased until the suffixes touch the body of the OP. Defaults to the logical <small>OR</small> of <i>fit</i> and <i>last</i>. (See also the <b>s</b>, <b>j</b>, <b>w</b>, <b>f</b>, and <b>l</b> options.)</dd>
</dl>
<p>If an argument begins with a number, that number is assumed to belong to a <b>p</b> option if it is 8 or less, and to a <b>w</b> option otherwise.</p>
<p>If the value of any parameter is set more than once, the last value is used. When unset parameters are assigned default values, <i>hang</i> and <i>quote</i> are assigned before <i>prefix</i>, and <i>fit</i> and <i>last</i> are assigned before <i>touch</i> (because of the dependencies).</p>
<p>It is an error if <i>width</i> &lt;= <i>prefix</i> + <i>suffix</i>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>PARBODY</b></dt> 
<dd>Determines the initial set of body characters (which are used for determining comprelens and comsuflens), using charset syntax. If <b>PARBODY</b> is not set, the set of body characters is initially empty.</dd> 
<dt><b>PARINIT</b></dt> 
<dd>If set, <b>par</b> will read command line options from <b>PARINIT</b> before it reads them from the command line. Within the value of <b>PARINIT,</b> arguments are separated by the initial set of white characters.</dd> 
<dt><b>PARPROTECT</b></dt> 
<dd>Determines the set of protective characters, using charset syntax. If <b>PARPROTECT</b> is not set, the set of protective characters is initially empty.</dd> 
<dt><b>PARQUOTE</b></dt> 
<dd>Determines the set of quote characters, using charset syntax. If <b>PARQUOTE</b> is not set, the set of quote characters initially contains only the greater-than sign (&gt;) and the space.</dd>
</dl>
<p>If a <small>NUL</small> character appears in the value of an environment variable, it and the rest of the string will not be seen by <b>par</b>.</p>
<p>Note that the <b>PARINIT</b> variable, together with the <b>B</b>, <b>P</b>, and <b>Q</b> options, renders the other environment variables unnecessary. They are included for backward compatibility.</p> <h2>DETAILS</h2>
<p>Lines are terminated by newline characters, but the newlines are not considered to be included in the lines. If the last character of the input is a non-newline, a newline will be inferred immediately after it (but if the input is empty, no newline will be inferred; the number of input lines will be 0). Thus, the input can always be viewed as a sequence of lines.</p>
<p>Protected lines are copied unchanged from the input to the output. All other input lines, as they are read, have any <small>NUL</small> characters removed, and every white character (except newlines) turned into a space. Actually, each tab character is turned into <i>Tab</i> - (<i>n</i> % <i>Tab</i>) spaces, where <i>n</i> is the number of characters preceding the tab character on the line (evaluated after earlier tab characters have been expanded).</p>
<p>Blank lines in the input are transformed into empty lines in the output.</p>
<p>If <i>repeat</i> is 0, all bodiless lines are vacant, and they are all simply stripped of trailing spaces before being output. If <i>repeat</i> is not 0, only vacant lines whose suffixes have length 0 are treated that way; other bodiless lines have the number of instances of their repeat characters increased or decreased until the length of the line is <i>width</i>.</p>
<p>If <i>expel</i> is 1, superfluous lines are not output. If <i>quote</i> and <i>invis</i> are both 1, there may be invisible lines; they are not output.</p>
<p>The input is divided into segments, which are divided into blocks, which are divided into IPs. The exact process depends on the values of <i>quote</i> and <i>div</i> (see <b>q</b> and <b>d</b> in the <small>OPTIONS</small> section). The remainder of this section describes the process which is applied independently to each IP to construct the corresponding OP.</p>
<p>After the values of the parameters are determined (see the <small>OPTIONS</small> section), the first <i>prefix</i> characters and the last <i>suffix</i> characters of each input line are removed and remembered. It is an error for any line to contain fewer than <i>prefix</i> + <i>suffix</i> characters.</p>
<p>The remaining text is treated as a sequence of characters, not lines. The text is broken into words, which are separated by spaces. That is, a word is a maximal sub-sequence of non-spaces. If <i>guess</i> is 1, some words might be merged (see <b>g</b> in the <small>OPTIONS</small> section). The first word includes any spaces that precede it on the same line.</p>
<p>Let <i>L</i> = <i>width</i> - <i>prefix</i> - <i>suffix</i>.</p>
<p>If <i>Report</i> is 0, some words may get chopped up at this point (see <b>R</b> in the <small>OPTIONS</small> section).</p>
<p>The words are reassembled, preserving their order, into lines. If <i>just</i> is 0, adjacent words within a line are separated by a single space, (or sometimes two if <i>guess</i> is 1), and line breaks are chosen so that the paragraph satisfies the following properties:</p> <p>1) No line contains more than <i>L</i> characters.</p>
<p>2) If <i>fit</i> is 1, the difference between the lengths of the shortest and longest lines is as small as possible.</p>
<p>3) The shortest line is as long as possible, subject to properties 1 and 2.</p>
<p>4) Let <i>target</i> be <i>L</i> if <i>fit</i> is 0, or the length of the longest line if <i>fit</i> is 1. The sum of the squares of the differences between <i>target</i> and the lengths of the lines is as small as possible, subject to properties 1, 2, and 3.</p> <p>If <i>last</i> is 0, the last line does not count as a line for the purposes of properties 2, 3, and 4 above.</p>
<p>If all the words fit on a single line, the properties as worded above don't make much sense. In that case, no line breaks are inserted.</p> <p>If <i>just</i> is 1, adjacent words within a line are separated by one space (or sometimes two if <i>guess</i> is 1) plus zero or more extra spaces. The value of <i>fit</i> is disregarded, and line breaks are chosen so that the paragraph satisfies the following properties:</p> <p>1) Every line contains exactly <i>L</i> characters.</p>
<p>2) The largest inter-word gap is as small as possible, subject to property 1. (An inter-word gap consists only of the extra spaces, not the regular spaces.)</p>
<p>3) The sum of the squares of the lengths of the inter-word gaps is as small as possible, subject to properties 1 and 2.</p> <p>If <i>last</i> is 0, the last line does not count as a line for the purposes of property 1, and it does not require or contain any extra spaces.</p>
<p>Extra spaces are distributed as uniformly as possible among the inter-word gaps in each line.</p>
<p>In a justified paragraph, every line must contain at least two words, but that's not always possible to accomplish. If the paragraph cannot be justified, it is considered an error.</p> <p>If the number of lines in the resulting paragraph is less than <i>hang</i>, empty lines are added at the end to bring the number of lines up to <i>hang</i>.</p>
<p>If <i>just</i> is 0 and <i>touch</i> is 1, <i>L</i> is changed to be the length of the longest line.</p>
<p>If <i>suffix</i> is not 0, each line is padded at the end with spaces to bring its length up to <i>L</i>.</p>
<p>To each line is prepended <i>prefix</i> characters. Let <i>n</i> be the number of lines in the IP, let <i>afp</i> be the augmented fallback prelen of the IP, and let <i>fs</i> be the fallback suflen of the IP. The characters which are prepended to the <i>i</i>th line are chosen as follows:</p> <p>1) If <i>i</i> &lt;= <i>n</i>, the characters are copied from the ones that were removed from the beginning of the <i>n</i>th input line.</p>
<p>2) If <i>i</i> &gt; <i>n</i> &gt; <i>hang</i>, the characters are copied from the ones that were removed from the beginning of the last input line.</p>
<p>3) If <i>i</i> &gt; <i>n</i> and <i>n</i> &lt;= <i>hang</i>, the first min(<i>afp</i>,<i>prefix</i>) of the characters are copied from the ones that were removed from the beginning of the last input line, and the rest are all spaces.</p> <p>Then to each line is appended <i>suffix</i> characters. The characters which are appended to the <i>i</i>th line are chosen as follows:</p> <p>1) If <i>i</i> &lt;= <i>n</i>, the characters are copied from the ones that were removed from the end of the <i>n</i>th input line.</p>
<p>2) If <i>i</i> &gt; <i>n</i> &gt; <i>hang</i>, the characters are copied from the ones that were removed from the end of the last input line.</p>
<p>3) If <i>i</i> &gt; <i>n</i> and <i>n</i> &lt;= <i>hang</i>, the first min(<i>fs</i>,<i>suffix</i>) of the characters are copied from the ones that were removed from the beginning of the last input line, and the rest are all spaces.</p> <p>Finally, the lines are printed to the output as the OP.</p> <h2>DIAGNOSTICS</h2>
<p>If there are no errors, <b>par</b> returns <b>EXIT_SUCCESS</b> (see <b>&lt;stdlib.h&gt;</b>).</p>
<p>If there is an error, an error message will be printed to the output, and <b>par</b> will return <b>EXIT_FAILURE</b>. If the error is local to a single paragraph, the preceding paragraphs will have been output before the error was detected. Line numbers in error messages are local to the IP in which the error occurred. All error messages begin with &quot;par error:&quot; on a line by itself. Error messages concerning command line or environment variable syntax are accompanied by the same usage message that the help option produces.</p>
<p>Unless the option <b>E</b> is set, trying to print an error message would be futile if an error resulted from an output function, so <b>par</b> doesn't bother doing any error checking on output functions if <b>E</b> is 0.</p> <h2>EXAMPLES</h2>
<p>The superiority of <b>par</b>'s dynamic programming algorithm over a greedy algorithm (such as the one used by <b>fmt</b>) can be seen in the following example:</p>
<p>Original paragraph (note that each line begins with 8 spaces):</p> 
<pre>        We the people of the United States,
        in order to form a more perfect union,
        establish justice,
        insure domestic tranquility,
        provide for the common defense,
        promote the general welfare,
        and secure the blessing of liberty
        to ourselves and our posterity,
        do ordain and establish the Constitution
        of the United States of America.
</pre> <p>After a greedy algorithm with width = 39:</p> 
<pre>        We the people of the United
        States, in order to form a more
        perfect union, establish
        justice, insure domestic
        tranquility, provide for the
        common defense, promote the
        general welfare, and secure the
        blessing of liberty to
        ourselves and our posterity, do
        ordain and establish the
        Constitution of the United
        States of America.
</pre> <p>After &quot;<b>par 39</b>&quot;:</p> 
<pre>        We the people of the United
        States, in order to form a
        more perfect union, establish
        justice, insure domestic
        tranquility, provide for the
        common defense, promote the
        general welfare, and secure
        the blessing of liberty to
        ourselves and our posterity,
        do ordain and establish the
        Constitution of the United
        States of America.
</pre> <p>The line breaks chosen by <b>par</b> are clearly more eye-pleasing.</p>
<p><b>par</b> is most useful in conjunction with the text-filtering features of an editor, such as the ! commands of <b>vi</b>. You may wish to add the following lines to your <b>.exrc</b> file:</p> 
<pre>        &quot; use Bourne shell for speed:
        set shell=/bin/sh
        &quot;
        &quot; reformat paragraph with no arguments:
        map ** {!}par^M}
        &quot;
        &quot; reformat paragraph with arguments:
        map *^V  {!}par
</pre> <p>Note that the leading spaces must be removed, and that what is shown as ^M and ^V really need to be ctrl-M and ctrl-V. Also note that the last map command contains two spaces following the ctrl-V, plus one at the end of the line.</p>
<p>To reformat a simple paragraph delimited by blank lines in <b>vi</b>, you can put the cursor anywhere in it and type &quot;<b>**</b>&quot; (star star). If you need to supply arguments to par, you can type &quot;<b>* </b>&quot; (star space) instead, then type the arguments.</p>
<p>The rest of this section is a series of before-and-after pictures showing some typical uses of <b>par</b>. In all cases, no environment variables are set.</p>
<p>Before:</p> 
<pre>        /*   We the people of the United States, */
        /* in order to form a more perfect union, */
        /* establish justice, */
        /* insure domestic tranquility, */
        /* provide for the common defense, */
        /* promote the general welfare, */
        /* and secure the blessing of liberty */
        /* to ourselves and our posterity, */
        /* do ordain and establish the Constitution */
        /* of the United States of America. */
</pre> <p>After &quot;<b>par 59</b>&quot;:</p> 
<pre>        /*   We the people of the United States, in      */
        /* order to form a more perfect union, establish */
        /* justice, insure domestic tranquility, provide */
        /* for the common defense, promote the general   */
        /* welfare, and secure the blessing of liberty   */
        /* to ourselves and our posterity, do ordain     */
        /* and establish the Constitution of the United  */
        /* States of America.                            */
</pre> <p>Or after &quot;<b>par 59f</b>&quot;:</p> 
<pre>        /*   We the people of the United States,  */
        /* in order to form a more perfect union, */
        /* establish justice, insure domestic     */
        /* tranquility, provide for the common    */
        /* defense, promote the general welfare,  */
        /* and secure the blessing of liberty to  */
        /* ourselves and our posterity, do ordain */
        /* and establish the Constitution of the  */
        /* United States of America.              */
</pre> <p>Or after &quot;<b>par 59l</b>&quot;:</p> 
<pre>        /*   We the people of the United States, in      */
        /* order to form a more perfect union, establish */
        /* justice, insure domestic tranquility,         */
        /* provide for the common defense, promote       */
        /* the general welfare, and secure the           */
        /* blessing of liberty to ourselves and our      */
        /* posterity, do ordain and establish the        */
        /* Constitution of the United States of America. */
</pre> <p>Or after &quot;<b>par 59lf</b>&quot;:</p> 
<pre>        /*   We the people of the United States,  */
        /* in order to form a more perfect union, */
        /* establish justice, insure domestic     */
        /* tranquility, provide for the common    */
        /* defense, promote the general welfare,  */
        /* and secure the blessing of liberty     */
        /* to ourselves and our posterity, do     */
        /* ordain and establish the Constitution  */
        /* of the United States of America.       */
</pre> <p>Or after &quot;<b>par 59lft0</b>&quot;:</p> 
<pre>        /*   We the people of the United States,         */
        /* in order to form a more perfect union,        */
        /* establish justice, insure domestic            */
        /* tranquility, provide for the common           */
        /* defense, promote the general welfare,         */
        /* and secure the blessing of liberty            */
        /* to ourselves and our posterity, do            */
        /* ordain and establish the Constitution         */
        /* of the United States of America.              */
</pre> <p>Or after &quot;<b>par 59j</b>&quot;:</p> 
<pre>        /*   We  the people  of  the  United States,  in */
        /* order to form a more perfect union, establish */
        /* justice, insure domestic tranquility, provide */
        /* for the  common defense, promote  the general */
        /* welfare, and  secure the blessing  of liberty */
        /* to ourselves and our posterity, do ordain and */
        /* establish  the  Constitution  of  the  United */
        /* States of America.                            */
</pre> <p>Or after &quot;<b>par 59jl</b>&quot;:</p> 
<pre>        /*   We  the   people  of  the   United  States, */
        /* in   order    to   form   a    more   perfect */
        /* union,  establish  justice,  insure  domestic */
        /* tranquility, provide for  the common defense, */
        /* promote  the  general   welfare,  and  secure */
        /* the  blessing  of  liberty to  ourselves  and */
        /* our  posterity, do  ordain and  establish the */
        /* Constitution of the United States of America. */
</pre> <p>Before:</p> 
<pre>        Preamble      We the people of the United States,
        to the US     in order to form
        Constitution  a more perfect union,
                      establish justice,
                      insure domestic tranquility,
                      provide for the common defense,
                      promote the general welfare,
                      and secure the blessing of liberty
                      to ourselves and our posterity,
                      do ordain and establish
                      the Constitution
                      of the United States of America.
</pre> <p>After &quot;<b>par 52h3</b>&quot;:</p> 
<pre>        Preamble      We the people of the United
        to the US     States, in order to form a
        Constitution  more perfect union, establish
                      justice, insure domestic
                      tranquility, provide for the
                      common defense, promote the
                      general welfare, and secure
                      the blessing of liberty to
                      ourselves and our posterity,
                      do ordain and establish the
                      Constitution of the United
                      States of America.
</pre> <p>Before:</p> 
<pre>         1  We the people of the United States,
         2  in order to form a more perfect union,
         3  establish justice,
         4  insure domestic tranquility,
         5  provide for the common defense,
         6  promote the general welfare,
         7  and secure the blessing of liberty
         8  to ourselves and our posterity,
         9  do ordain and establish the Constitution
        10  of the United States of America.
</pre> <p>After &quot;<b>par 59p12l</b>&quot;:</p> 
<pre>         1  We the people of the United States, in order to
         2  form a more perfect union, establish justice,
         3  insure domestic tranquility, provide for the
         4  common defense, promote the general welfare,
         5  and secure the blessing of liberty to ourselves
         6  and our posterity, do ordain and establish the
         7  Constitution of the United States of America.
</pre> <p>Before:</p> 
<pre>        &gt; &gt; We the people
        &gt; &gt; of the United States,
        &gt; &gt; in order to form a more perfect union,
        &gt; &gt; establish justice,
        &gt; &gt; ensure domestic tranquility,
        &gt; &gt; provide for the common defense,
        &gt;
        &gt; Promote the general welfare,
        &gt; and secure the blessing of liberty
        &gt; to ourselves and our posterity,
        &gt; do ordain and establish
        &gt; the Constitution of the United States of America.
</pre> <p>After &quot;<b>par 52</b>&quot;:</p> 
<pre>        &gt; &gt; We the people of the United States, in
        &gt; &gt; order to form a more perfect union,
        &gt; &gt; establish justice, ensure domestic
        &gt; &gt; tranquility, provide for the common
        &gt; &gt; defense,
        &gt;
        &gt; Promote the general welfare, and secure
        &gt; the blessing of liberty to ourselves and
        &gt; our posterity, do ordain and establish
        &gt; the Constitution of the United States of
        &gt; America.
</pre> <p>Before:</p> 
<pre>        &gt;   We the people
        &gt; of the United States,
        &gt; in order to form a more perfect union,
        &gt; establish justice,
        &gt; ensure domestic tranquility,
        &gt; provide for the common defense,
        &gt;   Promote the general welfare,
        &gt; and secure the blessing of liberty
        &gt; to ourselves and our posterity,
        &gt; do ordain and establish
        &gt; the Constitution of the United States of America.
</pre> <p>After &quot;<b>par 52d</b>&quot;:</p> 
<pre>        &gt;   We the people of the United States,
        &gt; in order to form a more perfect union,
        &gt; establish justice, ensure domestic
        &gt; tranquility, provide for the common
        &gt; defense,
        &gt;   Promote the general welfare, and secure
        &gt; the blessing of liberty to ourselves and
        &gt; our posterity, do ordain and establish
        &gt; the Constitution of the United States of
        &gt; America.
</pre> <p>Before:</p> 
<pre>        # 1. We the people of the United States.
        # 2. In order to form a more perfect union.
        # 3. Establish justice, ensure domestic
        #    tranquility.
        # 4. Provide for the common defense
        # 5. Promote the general welfare.
        # 6. And secure the blessing of liberty
        #    to ourselves and our posterity.
        # 7. Do ordain and establish the Constitution.
        # 8. Of the United States of America.
</pre> <p>After &quot;<b>par 37p13dh</b>&quot;:</p> 
<pre>        # 1. We the people of the
        #    United States.
        # 2. In order to form a more
        #    perfect union.
        # 3. Establish justice,
        #    ensure domestic
        #    tranquility.
        # 4. Provide for the common
        #    defense
        # 5. Promote the general
        #    welfare.
        # 6. And secure the blessing
        #    of liberty to ourselves
        #    and our posterity.
        # 7. Do ordain and establish
        #    the Constitution.
        # 8. Of the United States of
        #    America.
</pre> <p>Before:</p> 
<pre>        /*****************************************/
        /*   We the people of the United States, */
        /* in order to form a more perfect union, */
        /* establish justice, insure domestic    */
        /* tranquility,                          */
        /*                                       */
        /*                                       */
        /*   [ provide for the common defense, ] */
        /*   [ promote the general welfare,    ] */
        /*   [ and secure the blessing of liberty ] */
        /*   [ to ourselves and our posterity, ] */
        /*   [                                 ] */
        /*                                       */
        /* do ordain and establish the Constitution */
        /* of the United States of America.       */
        /******************************************/
</pre> <p>After &quot;<b>par 42r</b>&quot;:</p> 
<pre>        /********************************/
        /*   We the people of the       */
        /* United States, in order to   */
        /* form a more perfect union,   */
        /* establish justice, insure    */
        /* domestic tranquility,        */
        /*                              */
        /*                              */
        /*   [ provide for the common ] */
        /*   [ defense, promote the   ] */
        /*   [ general welfare, and   ] */
        /*   [ secure the blessing of ] */
        /*   [ liberty to ourselves   ] */
        /*   [ and our posterity,     ] */
        /*   [                        ] */
        /*                              */
        /* do ordain and establish the  */
        /* Constitution of the United   */
        /* States of America.           */
        /********************************/
</pre> <p>Or after &quot;<b>par 42re</b>&quot;:</p> 
<pre>        /********************************/
        /*   We the people of the       */
        /* United States, in order to   */
        /* form a more perfect union,   */
        /* establish justice, insure    */
        /* domestic tranquility,        */
        /*                              */
        /*   [ provide for the common ] */
        /*   [ defense, promote the   ] */
        /*   [ general welfare, and   ] */
        /*   [ secure the blessing of ] */
        /*   [ liberty to ourselves   ] */
        /*   [ and our posterity,     ] */
        /*                              */
        /* do ordain and establish the  */
        /* Constitution of the United   */
        /* States of America.           */
        /********************************/
</pre> <p>Before:</p> 
<pre>        Joe Public writes:
        &gt; Jane Doe writes:
        &gt; &gt;
        &gt; &gt;
        &gt; &gt; I can't find the source for uncompress.
        &gt; Oh no, not again!!!
        &gt;
        &gt;
        &gt; Isn't there a FAQ for this?
        &gt;
        &gt;
        That wasn't very helpful, Joe. Jane,
        just make a link from uncompress to compress.
</pre> <p>After &quot;<b>par 40q</b>&quot;:</p> 
<pre>        Joe Public writes:
        &gt; Jane Doe writes:
        &gt;
        &gt;
        &gt; &gt; I can't find the source for
        &gt; &gt; uncompress.
        &gt;
        &gt; Oh no, not again!!!
        &gt;
        &gt;
        &gt; Isn't there a FAQ for this?
        &gt;
        That wasn't very helpful, Joe.
        Jane, just make a link from
        uncompress to compress.
</pre> <p>Or after &quot;<b>par 40qe</b>&quot;:</p> 
<pre>        Joe Public writes:
        &gt; Jane Doe writes:
        &gt;
        &gt; &gt; I can't find the source for
        &gt; &gt; uncompress.
        &gt;
        &gt; Oh no, not again!!!
        &gt;
        &gt; Isn't there a FAQ for this?
        That wasn't very helpful, Joe.
        Jane, just make a link from
        uncompress to compress.
</pre> <p>Or after &quot;<b>par 40qi</b>&quot;:</p> 
<pre>        Joe Public writes:
        &gt; Jane Doe writes:
        &gt; &gt;
        &gt; &gt;
        &gt; &gt; I can't find the source for
        &gt; &gt; uncompress.
        &gt; Oh no, not again!!!
        &gt;
        &gt;
        &gt; Isn't there a FAQ for this?
        &gt;
        &gt;
        That wasn't very helpful, Joe.
        Jane, just make a link from
        uncompress to compress.
</pre> <p>Or after &quot;<b>par 40qie</b>&quot;:</p> 
<pre>        Joe Public writes:
        &gt; Jane Doe writes:
        &gt; &gt; I can't find the source for
        &gt; &gt; uncompress.
        &gt; Oh no, not again!!!
        &gt;
        &gt; Isn't there a FAQ for this?
        That wasn't very helpful, Joe.
        Jane, just make a link from
        uncompress to compress.
</pre> <p>Before:</p> 
<pre>        I sure hope there's still room
        in Dr. Jones' section of archaeology.
        I've heard he's the bestest.  [sic]
</pre> <p>After &quot;<b>par 50g</b>&quot;:</p> 
<pre>        I sure hope there's still room in
        Dr. Jones' section of archaeology.  I've
        heard he's the bestest. [sic]
</pre> <p>Or after &quot;<b>par 50gc</b>&quot;:</p> 
<pre>        I sure hope there's still room in
        Dr. Jones' section of archaeology.  I've
        heard he's the bestest.  [sic]
</pre> <p>Before:</p> 
<pre>        John writes:
        : Mary writes:
        : + Anastasia writes:
        : + &gt; Hi all!
        : + Hi Ana!
        : Hi Ana &amp; Mary!
        Please unsubscribe me from alt.hello.
</pre> <p>After &quot;<b>par Q+:+ q</b>&quot;:</p> 
<pre>        John writes:
        : Mary writes:
        :
        : + Anastasia writes:
        : +
        : + &gt; Hi all!
        : +
        : + Hi Ana!
        :
        : Hi Ana &amp; Mary!
        Please unsubscribe me from alt.hello.
</pre> <p>Before:</p> 
<pre>        amc&gt; The b option was added primarily to deal with
        amc&gt; this new style of quotation
        amc&gt; which became popular after Par 1.41 was released.
        amc&gt;
        amc&gt; Par still pays attention to body characters.
        amc&gt; Par should not mistake &quot;Par&quot; for part of the prefix.
        amc&gt; Par should not mistake &quot;.&quot; for a suffix.
</pre> <p>After &quot;<b>par B=._A_a 50bg</b>&quot;:</p> 
<pre>        amc&gt; The b option was added primarily to
        amc&gt; deal with this new style of quotation
        amc&gt; which became popular after Par 1.41
        amc&gt; was released.
        amc&gt;
        amc&gt; Par still pays attention to body
        amc&gt; characters.  Par should not mistake
        amc&gt; &quot;Par&quot; for part of the prefix.  Par
        amc&gt; should not mistake &quot;.&quot; for a suffix.
</pre> <h2>SEE ALSO</h2>
<p><b>par.doc</b></p> <h2>LIMITATIONS</h2>
<p>The <i>guess</i> feature guesses wrong in cases like the following:</p> 
<pre>        I calc'd the approx.
        Fermi level to 3 sig. digits.
</pre> <p>With <i>guess</i> = 1, <b>par</b> will incorrectly assume that &quot;approx.&quot; ends a sentence. If the input were:</p> 
<pre>        I calc'd the approx. Fermi
        level to 3 sig. digits.
</pre> <p>then <b>par</b> would refuse to put a line break between &quot;approx.&quot; and &quot;Fermi&quot; in the output, mainly to avoid creating the first situation (in case the paragraph were to be fed back through <b>par</b> again). This non-breaking space policy does come in handy for cases like &quot;Mr. Johnson&quot; and &quot;Jan. 1&quot;, though.</p>
<p>The <i>guess</i> feature only goes one way. <b>par</b> can preserve wide sentence breaks in a paragraph, or remove them, but it can't insert them if they aren't already in the input.</p>
<p>If you use tabs, you may not like the way <b>par</b> handles (or doesn't handle) them. It expands them into spaces. I didn't let <b>par</b> output tabs because tabs don't make sense. Not everyone's terminal has the same tab settings, so text files containing tabs are sometimes mangled. In fact, almost every text file containing tabs gets mangled when something is inserted at the beginning of each line (when quoting e-mail or commenting out a section of a shell script, for example), making them a pain to edit. In my opinion, the world would be a nicer place if everyone stopped using tabs, so I'm doing my part by not letting <b>par</b> output them. (Thanks to Eric Stuebe for showing me the light about tabs.)</p>
<p>There is currently no way for the length of the output prefix to differ from the length of the input prefix. Ditto for the suffix. I may consider adding this capability in a future release, but right now I'm not sure how I'd want it to work.</p> <h2>APOLOGIES</h2>
<p>Par began in July 1993 as a small program designed to do one narrow task: reformat a single paragraph that might have a border on either side. It was pretty clean back then. Over the next three months, it very rapidly expanded to handle multiple paragraphs, offer more options, and take better guesses, at the cost of becoming extremely complex, and very unclean. It is nowhere near the optimal design for the larger task it now tries to address. Its only redeeming features are that it is extremely useful (I find it indispensable), extremely portable, and very stable since version 1.41 released on 1993-Oct-31.</p>
<p>Back in 1993 I had very little experience at writing documentation for users, so the documentation for Par became rather nightmarish. There is no separation between how-it-works (which is painfully complex) and how-to-use-it (which is fairly simple, if you can ever figure it out).</p>
<p>Someday I ought to reexamine the problem, and redesign a new, clean solution from scratch. I don't know when I might get enough free time to start on such a project. Text files may be obsolete by then.</p> <h2>BUGS</h2>
<p>If I knew of any bugs, I wouldn't release the package. Of course, there may be bugs that I haven't yet discovered.</p>
<p>If you find any bugs (in the program or in the documentation), or if you have any suggestions, please contact me:</p> <p>http://www.nicemice.net/amc/</p> <p>When reporting a bug, please include the exact input and command line options used, and the version number of <b>par</b>, so that I can reproduce it.</p>
<p>The latest release of Par is available on the Web at:</p> <p>http://www.nicemice.net/par/</p> <p>I don't expect these URLs to change in the forseeable future, but if they do, I'll try to leave forward pointers.</p>
