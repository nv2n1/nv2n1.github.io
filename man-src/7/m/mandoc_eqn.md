---
title: "mandoc_eqn(7)"
name: "mandoc_eqn"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mandoc_eqn/"
description: "eqn – eqn language reference for mandoc"
---

<p><code>eqn</code> – eqn language reference for mandoc</p> <h2>DESCRIPTION</h2>
<p>The <code>eqn</code> language is an equation-formatting language. It is used within <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7) and <a href="/docs/linux/man/7-man/">man</a>(7) UNIX manual pages. It describes the <i>structure</i> of an equation, not its mathematical meaning. This manual describes the <code>eqn</code> language accepted by the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) utility, which corresponds to the Second Edition <code>eqn</code> specification (see SEE ALSO for references).</p>
<p>An equation starts with an input line containing exactly the characters ‘.EQ’, may contain multiple input lines, and ends with an input line containing exactly the characters ‘.EN’. Equivalently, an equation can be given in the middle of a single text input line by surrounding it with the equation delimiters defined with the <code>delim</code> statement.</p>
<p>The equation grammar is as follows, where quoted strings are case-sensitive literals in the input:</p> <pre>eqn     : box | eqn box
box     : text
        | &quot;{&quot; eqn &quot;}&quot;
        | &quot;define&quot; text text
        | &quot;ndefine&quot; text text
        | &quot;tdefine&quot; text text
        | &quot;gfont&quot; text
        | &quot;gsize&quot; text
        | &quot;set&quot; text text
        | &quot;undef&quot; text
        | &quot;sqrt&quot; box
        | box pos box
        | box mark
        | &quot;matrix&quot; &quot;{&quot; [col &quot;{&quot; list &quot;}&quot;]* &quot;}&quot;
        | pile &quot;{&quot; list &quot;}&quot;
        | font box
        | &quot;size&quot; text box
        | &quot;left&quot; text eqn [&quot;right&quot; text]
col     : &quot;lcol&quot; | &quot;rcol&quot; | &quot;ccol&quot; | &quot;col&quot;
text    : [^space\&quot;]+ | \&quot;.*\&quot;
pile    : &quot;lpile&quot; | &quot;cpile&quot; | &quot;rpile&quot; | &quot;pile&quot;
pos     : &quot;over&quot; | &quot;sup&quot; | &quot;sub&quot; | &quot;to&quot; | &quot;from&quot;
mark	: &quot;dot&quot; | &quot;dotdot&quot; | &quot;hat&quot; | &quot;tilde&quot; | &quot;vec&quot;
        | &quot;dyad&quot; | &quot;bar&quot; | &quot;under&quot;
font    : &quot;roman&quot; | &quot;italic&quot; | &quot;bold&quot; | &quot;fat&quot;
list    : eqn
        | list &quot;above&quot; eqn
space   : [\^~ \t]</pre> <p>White-space consists of the space, tab, circumflex, and tilde characters. It is required to delimit tokens consisting of alphabetic characters and it is ignored at other places. Braces and quotes also delimit tokens. If within a quoted string, these space characters are retained. Quoted strings are also not scanned for keywords, glyph names, and expansion of definitions. To print a literal quote character, it can be prepended with a backslash or expressed with the \(dq escape sequence.</p>
<p>Subequations can be enclosed in braces to pass them as arguments to operation keywords, overriding standard operation precedence. Braces can be nested. To set a brace verbatim, it needs to be enclosed in quotes.</p>
<p>The following text terms are translated into a rendered glyph, if available: alpha, beta, chi, delta, epsilon, eta, gamma, iota, kappa, lambda, mu, nu, omega, omicron, phi, pi, psi, rho, sigma, tau, theta, upsilon, xi, zeta, DELTA, GAMMA, LAMBDA, OMEGA, PHI, PI, PSI, SIGMA, THETA, UPSILON, XI, inter (intersection), union (union), prod (product), int (integral), sum (summation), grad (gradient), del (vector differential), times (multiply), cdot (center-dot), nothing (zero-width space), approx (approximately equals), prime (prime), half (one-half), partial (partial differential), inf (infinity), &gt;&gt; (much greater), &lt;&lt; (much less), &lt;- (left arrow), -&gt; (right arrow), +- (plus-minus), != (not equal), == (equivalence), &lt;= (less-than-equal), and &gt;= (more-than-equal). The character escape sequences documented in mandoc_char(7) can be used, too.</p>
<p>The following control statements are available:</p>
<dl> 
<dt><code>define</code></dt> 
<dd>Replace all occurrences of a key with a value. Its syntax is as follows:  <p><code>define</code> <var>key cvalc</var></p> <p>The first character of the value string, <var>c</var>, is used as the delimiter for the value <var>val</var>. This allows for arbitrary enclosure of terms (not just quotes), such as</p>  <p><code>define</code> <var>foo 'bar baz'</var></p> <p><code>define</code> <var>foo cbar bazc</var></p> <p>It is an error to have an empty <var>key</var> or <var>val</var>. Note that a quoted <var>key</var> causes errors in some <code>eqn</code> implementations and should not be considered portable. It is not expanded for replacements. Definitions may refer to other definitions; these are evaluated recursively when text replacement occurs and not when the definition is created.</p> <p>Definitions can create arbitrary strings, for example, the following is a legal construction.</p> <pre>define foo 'define'
foo bar 'baz'</pre> <p>Self-referencing definitions will raise an error. The <code>ndefine</code> statement is a synonym for <code>define</code>, while <code>tdefine</code> is discarded.</p> </dd> 
<dt><code>delim</code></dt> 
<dd>This statement takes a string argument consisting of two bytes, to be used as the opening and closing delimiters for equations in the middle of text input lines. Conventionally, the dollar sign is used for both delimiters, as follows: <pre>.EQ
delim $$
.EN
An equation like $sin pi = 0$ can now be entered
in the middle of a text input line.</pre> <p>The special statement <code>delim off</code> temporarily disables previously declared delimiters and <code>delim on</code> reenables them.</p> </dd> 
<dt><code>gfont</code></dt> 
<dd>Set the default font of subsequent output. Its syntax is as follows:  <p><code>gfont</code> <var>font</var></p> <p>In mandoc, this value is discarded.</p> </dd> 
<dt><code>gsize</code></dt> 
<dd>Set the default size of subsequent output. Its syntax is as follows:  <p><code>gsize</code> [+|-]<var>size</var></p> <p>The <var>size</var> value should be an integer. If prepended by a sign, the font size is changed relative to the current size.</p> </dd> 
<dt><code>set</code></dt> 
<dd>Set an equation mode. In mandoc, both arguments are thrown away. Its syntax is as follows:  <p><code>set</code> <var>key val</var></p> <p>The <var>key</var> and <var>val</var> are not expanded for replacements. This statement is a GNU extension.</p> </dd> 
<dt><code>undef</code></dt> 
<dd>Unset a previously-defined key. Its syntax is as follows:  <p><code>define</code> <var>key</var></p> <p>Once invoked, the definition for <var>key</var> is discarded. The <var>key</var> is not expanded for replacements. This statement is a GNU extension.</p> </dd>
</dl>
<p>Operation keywords have the following semantics:</p>
<dl> 
<dt><code>above</code></dt> 
<dd>See <code>pile</code>.</dd> 
<dt><code>bar</code></dt> 
<dd>Draw a line over the preceding box.</dd> 
<dt><code>bold</code></dt> 
<dd>Set the following box using bold font.</dd> 
<dt><code>ccol</code></dt> 
<dd>Like <code>cpile</code>, but for use in <code>matrix</code>.</dd> 
<dt><code>cpile</code></dt> 
<dd>Like <code>pile</code>, but with slightly increased vertical spacing.</dd> 
<dt><code>dot</code></dt> 
<dd>Set a single dot over the preceding box.</dd> 
<dt><code>dotdot</code></dt> 
<dd>Set two dots (dieresis) over the preceding box.</dd> 
<dt><code>dyad</code></dt> 
<dd>Set a dyad symbol (left-right arrow) over the preceding box.</dd> 
<dt><code>fat</code></dt> 
<dd>A synonym for <code>bold</code>.</dd> 
<dt><code>font</code></dt> 
<dd>Set the second argument using the font specified by the first argument; currently not recognized by the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) <code>eqn</code> parser.</dd> 
<dt><code>from</code></dt> 
<dd>Set the following box below the preceding box, using a slightly smaller font. Used for sums, integrals, limits, and the like.</dd> 
<dt><code>hat</code></dt> 
<dd>Set a hat (circumflex) over the preceding box.</dd> 
<dt><code>italic</code></dt> 
<dd>Set the following box using italic font.</dd> 
<dt><code>lcol</code></dt> 
<dd>Like <code>lpile</code>, but for use in <code>matrix</code>.</dd> 
<dt><code>left</code></dt> 
<dd>Set the first argument as a big left delimiter before the second argument. As an optional third argument, <code>right</code> can follow. In that case, the fourth argument is set as a big right delimiter after the second argument.</dd> 
<dt><code>lpile</code></dt> 
<dd>Like <code>cpile</code>, but subequations are left-justified.</dd> 
<dt><code>matrix</code></dt> 
<dd>Followed by a list of columns enclosed in braces. All columns need to have the same number of subequations. The columns are set as a matrix. The difference compared to multiple subsequent <code>pile</code> operators is that in a <code>matrix</code>, corresponding subequations in all columns line up horizontally, while each <code>pile</code> does vertical spacing independently.</dd> 
<dt><code>over</code></dt> 
<dd>Set a fraction. The preceding box is the numerator, the following box is the denominator.</dd> 
<dt><code>pile</code></dt> 
<dd>Followed by a list of subequations enclosed in braces, the subequations being separated by <code>above</code> keywords. Sets the subequations one above the other, each of them centered. Typically used to represent vectors in coordinate representation.</dd> 
<dt><code>rcol</code></dt> 
<dd>Like <code>rpile</code>, but for use in <code>matrix</code>.</dd> 
<dt><code>right</code></dt> 
<dd>See <code>left</code>; <code>right</code> cannot be used without <code>left</code>. To set a big right delimiter without a big left delimiter, the following construction can be used:  <p><code>left</code> &quot;&quot; <var>box</var> <code>right</code> <var>delimiter</var></p> </dd> 
<dt><code>roman</code></dt> 
<dd>Set the following box using the default font.</dd> 
<dt><code>rpile</code></dt> 
<dd>Like <code>cpile</code>, but subequations are right-justified.</dd> 
<dt><code>size</code></dt> 
<dd>Set the second argument with the font size specified by the first argument; currently ignored by <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). By prepending a plus or minus sign to the first argument, the font size can be selected relative to the current size.</dd> 
<dt><code>sqrt</code></dt> 
<dd>Set the square root of the following box.</dd> 
<dt><code>sub</code></dt> 
<dd>Set the following box as a subscript to the preceding box.</dd> 
<dt><code>sup</code></dt> 
<dd>Set the following box as a superscript to the preceding box. As a special case, if a <code>sup</code> clause immediately follows a <code>sub</code> clause as in  <p><var>mainbox</var> <code>sub</code> <var>subbox</var> <code>sup</code> <var>supbox</var></p> <p>both are set with respect to the same <var>mainbox</var>, that is, <var>supbox</var> is set above <var>subbox</var>.</p> </dd> 
<dt><code>tilde</code></dt> 
<dd>Set a tilde over the preceding box.</dd> 
<dt><code>to</code></dt> 
<dd>Set the following box above the preceding box, using a slightly smaller font. Used for sums and integrals and the like. As a special case, if a <code>to</code> clause immediately follows a <code>from</code> clause as in  <p><var>mainbox</var> <code>from</code> <var>frombox</var> <code>to</code> <var>tobox</var></p> <p>both are set below and above the same <var>mainbox</var>.</p> </dd> 
<dt><code>under</code></dt> 
<dd>Underline the preceding box.</dd> 
<dt><code>vec</code></dt> 
<dd>Set a vector symbol (right arrow) over the preceding box.</dd>
</dl>
<p>The binary operations <code>from</code>, <code>to</code>, <code>sub</code>, and <code>sup</code> group to the right, that is,</p>

<p><var>mainbox</var> <code>sup</code> <var>supbox</var> <code>sub</code> <var>subbox</var></p>
<p>is the same as</p>

<p><var>mainbox</var> <code>sup</code> {<var>supbox</var> <code>sub</code> <var>subbox</var>}</p>
<p>and different from</p>

<p>{<var>mainbox</var> <code>sup</code> <var>supbox</var>} <code>sub</code> <var>subbox</var></p><p>.</p><p>By contrast, <code>over</code> groups to the left.</p>
<p>In the following list, earlier operations bind more tightly than later operations:</p>

<ol> <li><code>dyad</code>, <code>vec</code>, <code>under</code>, <code>bar</code>, <code>tilde</code>, <code>hat</code>, <code>dot</code>, <code>dotdot</code></li> <li><code>fat</code>, <code>roman</code>, <code>italic</code>, <code>bold</code>, <code>size</code></li> <li><code>sub</code>, <code>sup</code></li> <li><code>sqrt</code></li> <li><code>over</code></li> <li><code>from</code>, <code>to</code></li>
</ol> <h2>COMPATIBILITY</h2>
<p>This section documents the compatibility of mandoc <code>eqn</code> and the troff <code>eqn</code> implementation (including GNU troff).</p>

<ul> <li>The text string ‘\&quot;’ is interpreted as a literal quote in troff. In mandoc, this is interpreted as a comment.</li> <li>In troff, The circumflex and tilde white-space symbols map to fixed-width spaces. In mandoc, these characters are synonyms for the space character.</li> <li>The troff implementation of <code>eqn</code> allows for equation alignment with the <code>mark</code> and <code>lineup</code> tokens. mandoc discards these tokens. The <code>back</code> <var>n</var>, <code>fwd</code> <var>n</var>, <code>up</code> <var>n</var>, and <code>down</code> <var>n</var> commands are also ignored.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), <a href="/docs/linux/man/7-man/">man</a>(7), mandoc_char(7), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7), <a href="/docs/linux/man/7-roff/">roff</a>(7)</p>
<p><cite>Brian W. Kernighan and Lorinda L. Cherry, System for Typesetting Mathematics, <i>Communications of the ACM</i>, 18, pp. 151–157, March, 1975.</cite></p>
<p><cite>Brian W. Kernighan and Lorinda L. Cherry, Typesetting Mathematics, User's Guide, 1976.</cite></p>
<p><cite>Brian W. Kernighan and Lorinda L. Cherry, Typesetting Mathematics, User's Guide (Second Edition), 1978.</cite></p> <h2>HISTORY</h2>
<p>The eqn utility, a preprocessor for troff, was originally written by Brian W. Kernighan and Lorinda L. Cherry in 1975. The GNU reimplementation of eqn, part of the GNU troff package, was released in 1989 by James Clark. The eqn component of <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) was added in 2011.</p> <h2>AUTHORS</h2>
<p>This <code>eqn</code> reference was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt;.</p>
