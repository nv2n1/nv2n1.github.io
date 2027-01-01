---
title: "libinn_uwildmat(3)"
name: "libinn_uwildmat"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libinn_uwildmat/"
description: "uwildmat, uwildmat_simple, uwildmat_poison – Perform wildmat matching"
---

<p>uwildmat, uwildmat_simple, uwildmat_poison – Perform wildmat matching</p> <h2>SYNOPSIS</h2>
<pre><code>    #include &lt;inn/libinn.h&gt;
    bool uwildmat(const char *text, const char *pattern);
    bool uwildmat_simple(const char *text, const char *pattern);
    enum uwildmat uwildmat_poison(const char *text, const char *pattern);</code></pre><h2>DESCRIPTION</h2>
<p><b>uwildmat</b> compares <i>text</i> against the wildmat expression <i>pattern</i>, returning true if and only if the expression matches the text. &quot;@&quot; has no special meaning in <i>pattern</i> when passed to <b>uwildmat</b>. Both <i>text</i> and <i>pattern</i> are assumed to be in the UTF-8 character encoding, although malformed UTF-8 sequences are treated in a way that attempts to be mostly compatible with single-octet character sets like ISO 8859-1. (In other words, if you try to match ISO 8859-1 text with these routines everything should work as expected unless the ISO 8859-1 text contains valid UTF-8 sequences, which thankfully is somewhat rare.)</p>
<p><b>uwildmat_simple</b> is identical to <b>uwildmat</b> except that neither &quot;!&quot; nor &quot;,&quot; have any special meaning and <i>pattern</i> is always treated as a single pattern. This function exists solely to support legacy interfaces like NNTP's XPAT command, and should be avoided when implementing new features.</p>
<p><b>uwildmat_poison</b> works similarly to <b>uwildmat</b>, except that &quot;@&quot; as the first character of one of the patterns in the expression (see below) &quot;poisons&quot; the match if it matches. <b>uwildmat_poison</b> returns <b>UWILDMAT_MATCH</b> if the expression matches the text, <b>UWILDMAT_FAIL</b> if it doesn't, and <b>UWILDMAT_POISON</b> if the expression doesn't match because a poisoned pattern matched the text. These enumeration constants are defined in the <b>inn/libinn.h</b> header.</p> <h2>WILDMAT EXPRESSIONS</h2>
<p>A wildmat expression follows rules similar to those of shell filename wildcards but with some additions and changes. A wildmat <i>expression</i> is composed of one or more wildmat <i>patterns</i> separated by commas. Each character in the wildmat pattern matches a literal occurrence of that same character in the text, with the exception of the following metacharacters:</p>
<dl> 
<dt>?</dt> 
<dd>Matches any single character (including a single UTF-8 multibyte character, so &quot;?&quot; can match more than one byte).</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>Matches any sequence of zero or more characters.</dd>
</dl>
<dl> 
<dt>\</dt> 
<dd>Turns off any special meaning of the following character; the following character will match itself in the text. &quot;\&quot; will escape any character, including another backslash or a comma that otherwise would separate a pattern from the next pattern in an expression. Note that &quot;\&quot; is not special inside a character range (no metacharacters are).</dd> 
<dt>[...]</dt> 
<dd>A character set, which matches any single character that falls within that set. The presence of a character between the brackets adds that character to the set; for example, &quot;[amv]&quot; specifies the set containing the characters &quot;a&quot;, &quot;m&quot;, and &quot;v&quot;. A range of characters may be specified using &quot;-&quot;; for example, &quot;[0-5abc]&quot; is equivalent to &quot;[012345abc]&quot;. The order of characters is as defined in the UTF-8 character set, and if the start character of such a range falls after the ending character of the range in that ranking the results of attempting a match with that pattern are undefined. <p>In order to include a literal &quot;]&quot; character in the set, it must be the first character of the set (possibly following &quot;^&quot;); for example, &quot;[]a]&quot; matches either &quot;]&quot; or &quot;a&quot;. To include a literal &quot;-&quot; character in the set, it must be either the first or the last character of the set. Backslashes have no special meaning inside a character set, nor do any other of the wildmat metacharacters.</p> </dd> 
<dt>[^...]</dt> 
<dd>A negated character set. Follows the same rules as a character set above, but matches any character <b>not</b> contained in the set. So, for example, &quot;[^]-]&quot; matches any character except &quot;]&quot; and &quot;-&quot;.</dd>
</dl>
<p>In addition, &quot;!&quot; (and possibly &quot;@&quot;) have special meaning as the first character of a pattern; see below.</p>
<p>When matching a wildmat expression against some text, each comma-separated pattern is matched in order from left to right. In order to match, the pattern must match the whole text; in regular expression terminology, it's implicitly anchored at both the beginning and the end. For example, the pattern &quot;a&quot; matches only the text &quot;a&quot;; it doesn't match &quot;ab&quot; or &quot;ba&quot; or even &quot;aa&quot;. If none of the patterns match, the whole expression doesn't match. Otherwise, whether the expression matches is determined entirely by the rightmost matching pattern; the expression matches the text if and only if the rightmost matching pattern is not negated.</p>
<p>For example, consider the text &quot;news.misc&quot;. The expression &quot;*&quot; matches this text, of course, as does &quot;comp.*,news.*&quot; (because the second pattern matches). &quot;news.*,!news.misc&quot; does not match this text because both patterns match, meaning that the rightmost takes precedence, and the rightmost matching pattern is negated. &quot;news.*,!news.misc,*.misc&quot; does match this text, since the rightmost matching pattern is not negated.</p>
<p>Note that the expression &quot;!news.misc&quot; can't match anything. Either the pattern doesn't match, in which case no patterns match and the expression doesn't match, or the pattern does match, in which case because it's negated the expression doesn't match. &quot;*,!news.misc&quot;, on the other hand, is a useful pattern that matches anything except &quot;news.misc&quot;.</p>
<p>&quot;!&quot; has significance only as the first character of a pattern; anywhere else in the pattern, it matches a literal &quot;!&quot; in the text like any other non-metacharacter.</p>
<p>If the <b>uwildmat_poison</b> interface is used, then &quot;@&quot; behaves the same as &quot;!&quot; except that if an expression fails to match because the rightmost matching pattern began with &quot;@&quot;, <b>UWILDMAT_POISON</b> is returned instead of <b>UWILDMAT_FAIL</b>.</p>
<p>If the <b>uwildmat_simple</b> interface is used, the matching rules are the same as above except that none of &quot;!&quot;, &quot;@&quot;, or &quot;,&quot; have any special meaning at all and only match those literal characters.</p> <h2>BUGS</h2>
<p>All of these functions internally convert the passed arguments to const unsigned char pointers. The only reason why they take regular char pointers instead of unsigned char is for the convenience of INN and other callers that may not be using unsigned char everywhere they should. In a future revision, the public interface should be changed to just take unsigned char pointers.</p> <h2>HISTORY</h2>
<p>Written by Rich $alz &lt;rsalz@uunet.uu.net&gt; in 1986, and posted to Usenet several times since then, most notably in comp.sources.misc in March, 1991.</p>
<p>Lars Mathiesen &lt;thorinn@diku.dk&gt; enhanced the multi-asterisk failure mode in early 1991.</p>
<p>Rich and Lars increased the efficiency of star patterns and reposted it to comp.sources.misc in April, 1991.</p>
<p>Robert Elz &lt;kre@munnari.oz.au&gt; added minus sign and close bracket handling in June, 1991.</p>
<p>Russ Allbery &lt;eagle@eyrie.org&gt; added support for comma-separated patterns and the &quot;!&quot; and &quot;@&quot; metacharacters to the core wildmat routines in July, 2000. He also added support for UTF-8 characters, changed the default behavior to assume that both the text and the pattern are in UTF-8, and largely rewrote this documentation to expand and clarify the description of how a wildmat expression matches.</p>
<p>Please note that the interfaces to these functions are named <b>uwildmat</b> and the like rather than <b>wildmat</b> to distinguish them from the <b>wildmat</b> function provided by Rich $alz's original implementation. While this code is heavily based on Rich's original code, it has substantial differences, including the extension to support UTF-8 characters, and has noticeable functionality changes. Any bugs present in it aren't Rich's fault.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-grep/">grep</a>(1), <a href="/docs/linux/man/3-fnmatch/">fnmatch</a>(3), <a href="/docs/linux/man/3-regex/">regex</a>(3), <a href="/docs/linux/man/3-regexp/">regexp</a>(3).</p>
