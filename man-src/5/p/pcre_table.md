---
title: "pcre_table(5)"
name: "pcre_table"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pcre_table/"
description: "pcre_table – format of Postfix PCRE tables"
---

<p>pcre_table – format of Postfix PCRE tables</p> <h2>SYNOPSIS</h2>
<pre><code>postmap -q "string" pcre:/etc/postfix/filename
postmap -q - pcre:/etc/postfix/filename &lt;inputfile
postmap -hmq - pcre:/etc/postfix/filename &lt;inputfile
postmap -bmq - pcre:/etc/postfix/filename &lt;inputfile</code></pre><h2>DESCRIPTION</h2><p>The Postfix mail system uses optional tables for address rewriting or mail routing. These tables are usually in <b>lmdb:</b>, <b>cdb:</b>, <b>hash:</b>, or <b>dbm:</b> format.</p>
<p>Alternatively, lookup tables can be specified in Perl Compatible Regular Expression form. In this case, each input is compared against a list of patterns. When a match is found, the corresponding result is returned and the search is terminated.</p>
<p>To find out what types of lookup tables your Postfix system supports use the &quot;<b>postconf -m</b>&quot; command.</p>
<p>To test lookup tables, use the &quot;<b>postmap -q</b>&quot; command as described in the SYNOPSIS above. Use &quot;<b>postmap -hmq</b> <b>-</b> &lt;<i>file</i>&quot; for <a href="/docs/linux/man/5-header_checks/">header_checks</a>(5) patterns, and &quot;<b>postmap -bmq -</b> &lt;<i>file</i>&quot; for <a href="/docs/linux/man/5-body_checks/">body_checks</a>(5) (Postfix 2.6 and later).</p>
<p>This driver can be built with the pcre2 library (Postfix 3.7 and later), or with the legacy pcre library (all Postfix versions).</p> <h2>COMPATIBILITY</h2>
<pre></pre>
<p>With Postfix version 2.2 and earlier specify &quot;<b>postmap</b> <b>-fq</b>&quot; to query a table that contains case sensitive patterns. Patterns are case insensitive by default.</p> <h2>TABLE FORMAT</h2>
<pre></pre>
<p>The general form of a PCRE table is:</p>
<dl> 
<dt><b>/</b><i>pattern</i><b>/</b><i>flags result</i></dt> 
<dd>When <i>pattern</i> matches the input string, use the corresponding <i>result</i> value.</dd> 
<dt><b>!/</b><i>pattern</i><b>/</b><i>flags result</i></dt> 
<dd>When <i>pattern</i> does <b>not</b> match the input string, use the corresponding <i>result</i> value.</dd> 
<dt><b>if /</b><i>pattern</i><b>/</b><i>flags</i></dt> 
 
<dt><b>endif</b></dt> 
<dd>If the input string matches /<i>pattern</i>/, then match that input string against the patterns between <b>if</b> and <b>endif</b>. The <b>if</b>..<b>endif</b> can nest. <p>Note: do not prepend whitespace to patterns inside <b>if</b>..<b>endif</b>.</p> <p>This feature is available in Postfix 2.1 and later.</p> </dd> 
<dt><b>if !/</b><i>pattern</i><b>/</b><i>flags</i></dt> 
 
<dt><b>endif</b></dt> 
<dd>If the input string does not match /<i>pattern</i>/, then match that input string against the patterns between <b>if</b> and <b>endif</b>. The <b>if</b>..<b>endif</b> can nest. <p>Note: do not prepend whitespace to patterns inside <b>if</b>..<b>endif</b>.</p> <p>This feature is available in Postfix 2.1 and later.</p> </dd> 
<dt>blank lines and comments</dt> 
<dd>Empty lines and whitespace-only lines are ignored, as are lines whose first non-whitespace character is a `#'.</dd> 
<dt>multi-line text</dt> 
<dd>A logical line starts with non-whitespace text. A line that starts with whitespace continues a logical line.</dd>
</dl>
<p>Each pattern is a perl-like regular expression. The expression delimiter can be any non-alphanumeric character, except whitespace or characters that have special meaning (traditionally the forward slash is used). The regular expression can contain whitespace.</p>
<p>By default, matching is case-insensitive, and newlines are not treated as special characters. The behavior is controlled by flags, which are toggled by appending one or more of the following characters after the pattern:</p>
<dl> 
<dt><b>i</b> (default: on)</dt> 
<dd>Toggles the case sensitivity flag. By default, matching is case insensitive.</dd> 
<dt><b>m</b> (default: off)</dt> 
<dd>Toggles the pcre MULTILINE flag. When this flag is on, the <b>^</b> and <b>$</b> metacharacters match immediately after and immediately before a newline character, respectively, in addition to matching at the start and end of the subject string.</dd> 
<dt><b>s</b> (default: on)</dt> 
<dd>Toggles the pcre DOTALL flag. When this flag is on, the <b>.</b> metacharacter matches the newline character. With Postfix versions prior to 2.0, the flag is off by default, which is inconvenient for multi-line message header matching.</dd> 
<dt><b>x</b> (default: off)</dt> 
<dd>Toggles the pcre extended flag. When this flag is on, whitespace characters in the pattern (other than in a character class) are ignored. To include a whitespace character as part of the pattern, escape it with backslash. <p>Note: do not use <b>#</b><i>comment</i> after patterns.</p> </dd> 
<dt><b>A</b> (default: off)</dt> 
<dd>Toggles the pcre ANCHORED flag. When this flag is on, the pattern is forced to be &quot;anchored&quot;, that is, it is constrained to match only at the start of the string which is being searched (the &quot;subject string&quot;). This effect can also be achieved by appropriate constructs in the pattern itself.</dd> 
<dt><b>E</b> (default: off)</dt> 
<dd>Toggles the pcre DOLLAR_ENDONLY flag. When this flag is on, a <b>$</b> metacharacter in the pattern matches only at the end of the subject string. Without this flag, a dollar also matches immediately before the final character if it is a newline character (but not before any other newline characters). This flag is ignored if the pcre MULTILINE flag is set.</dd> 
<dt><b>U</b> (default: off)</dt> 
<dd>Toggles the pcre UNGREEDY flag. When this flag is on, the pattern matching engine inverts the &quot;greediness&quot; of the quantifiers so that they are not greedy by default, but become greedy if followed by &quot;?&quot;. This flag can also set by a (?U) modifier within the pattern.</dd> 
<dt><b>X</b> (default: off)</dt> 
<dd>Toggles the pcre EXTRA flag. When this flag is on, any backslash in a pattern that is followed by a letter that has no special meaning causes an error, thus reserving these combinations for future expansion. <p>This feature is not supported with PCRE2.</p> </dd>
</dl> <h2>SEARCH ORDER</h2>
<pre></pre>
<p>Patterns are applied in the order as specified in the table, until a pattern is found that matches the input string.</p>
<p>Each pattern is applied to the entire input string. Depending on the application, that string is an entire client hostname, an entire client IP address, or an entire mail address. Thus, no parent domain or parent network search is done, and <i>user@domain</i> mail addresses are not broken up into their <i>user</i> and <i>domain</i> constituent parts, nor is <i>user+foo</i> broken up into <i>user</i> and <i>foo</i>.</p> <h2>TEXT SUBSTITUTION</h2>
<pre></pre>
<p>Substitution of substrings (text that matches patterns inside &quot;()&quot;) from the matched expression into the result string is requested with $1, $2, etc.; specify $$ to produce a $ character as output. The macros in the result string may need to be written as ${n} or $(n) if they aren't followed by whitespace. This feature does not support pcre2 substring names.</p>
<p>Note: since negated patterns (those preceded by <b>!</b>) return a result when the expression does not match, substitutions are not available for negated patterns.</p> <h2>INLINE SPECIFICATION</h2>
<pre></pre>
<p>The contents of a table may be specified in the table name (Postfix 3.7 and later). The basic syntax is:</p>

<pre>main.cf:
    <i>parameter</i> <b>= .. pcre:{ { </b><i>rule-1</i><b> }, { </b><i>rule-2</i><b> } .. } ..</b>
master.cf:
    <b>.. -o { </b><i>parameter</i> <b>= .. pcre:{ { </b><i>rule-1</i><b> }, { </b><i>rule-2</i><b> } .. } .. } ..</b></pre>
<p>Postfix recursively expands any <i>$parametername</i> instances in the above parameter value, ignores whitespace after '{' and before '}', and writes each <i>rule</i> as one text line to an in-memory file:</p>

<pre>in-memory file:
    rule-1
    rule-2
    ..</pre>
<p>Postfix parses the result as if it is a file in /etc/postfix.</p> <h2>INLINE SPECIFICATION CAVEATS</h2>
<pre></pre>
<ul> <li>When using <i>$parametername</i> inside an inlined pattern, use \Q<i>$parametername</i>\E to disable metacharacters such as '.' in the <i>$parametername</i> expansion. Otherwise, the pattern may have unexpected matches.</li> <li>When an inlined rule must contain <b>$</b>, specify <b>$$</b> to keep Postfix from trying to do <i>$name</i> expansion as it evaluates a parameter value. To check an inline configuration, use the &quot;<b>postconf -x</b>&quot; option as shown below:</li>
</ul> <ul> <li>When a main.cf &quot;<i>parametername = </i><i> value</i>&quot; setting contains an inline pcre: table, use the command &quot;<b>postconf -x</b> <b></b><i>parametername</i>&quot;. Verify that there are no &quot;undefined parameter&quot; warnings, and that the output has the syntax that one would use in a non-inlined Postfix pcre: file.</li> <li>When a master.cf &quot;<b>-o { </b><i>parametername = value</i><b> }</b>&quot; override contains an inline pcre: table, use the command &quot;<b>postconf -Px '*/*/</b><i>parametername</i><b>' </b>&quot;. Verify that there are no &quot;undefined parameter&quot; warnings, and that the output has the syntax that one would use in a non-inlined Postfix pcre: file.</li>
</ul> <h2>EXAMPLE SMTPD ACCESS MAP</h2>
<pre># Protect your outgoing majordomo exploders
/^(?!owner-)(.*)-outgoing@(.*)/ 550 Use ${1}@${2} instead
# Bounce friend@whatever, except when whatever is our domain (you would
# be better just bouncing all friend@ mail - this is just an example).
/^(friend@(?!my\.domain$).*)$/  550 Stick this in your pipe $1
# A multi-line entry. The text is sent as one line.
#
/^noddy@my\.domain$/
 550 This user is a funny one. You really don't want to send mail to
 them as it only makes their head spin.</pre> <h2>EXAMPLE HEADER FILTER MAP</h2>
<pre>/^Subject: make money fast/     REJECT
/^To: friend@public\.com/       REJECT</pre> <h2>EXAMPLE BODY FILTER MAP</h2>
<pre># First skip over base 64 encoded text to save CPU cycles.
# Requires PCRE version 3.
~^[[:alnum:]+/]{60,}$~          OK
# Put your own body patterns here.</pre> <h2>SEE ALSO</h2>
<pre>postmap(1), Postfix lookup table manager
postconf(5), configuration parameters
regexp_table(5), format of POSIX regular expression tables</pre> <h2>README FILES</h2>
<pre></pre>
<p>Use &quot;<b>postconf readme_directory</b>&quot; or &quot;<b>postconf html_directory</b>&quot; to locate this information.</p>
<pre>DATABASE_README, Postfix lookup table overview</pre> <h2>AUTHOR(S)</h2>
<pre>The PCRE table lookup code was originally written by:
Andrew McNamara
andrewm@connect.com.au
connect.com.au Pty. Ltd.
Level 3, 213 Miller St
North Sydney, NSW, Australia
Adopted and adapted by:
Wietse Venema
IBM T.J. Watson Research
P.O. Box 704
Yorktown Heights, NY 10598, USA
Wietse Venema
Google, Inc.
111 8th Avenue
New York, NY 10011, USA</pre>
