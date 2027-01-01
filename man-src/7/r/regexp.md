---
title: "regexp(7)"
name: "regexp"
section: "7"
letter: "r"
url: "/docs/linux/man/7-regexp/"
description: "regexp – Plan 9 regular expression notation"
---

<p>regexp – Plan 9 regular expression notation</p> <h2>DESCRIPTION</h2>
<p>This manual page describes the regular expression syntax used by the Plan 9 regular expression library <i><a href="/docs/linux/man/3-regexp/">regexp</a></i>(3). It is the form used by <i><a href="/docs/linux/man/1-egrep/">egrep</a></i>(1) before <i>egrep</i> got complicated.</p>
<p>A <i>regular expression</i> specifies a set of strings of characters. A member of this set of strings is said to be <i>matched</i> by the regular expression. In many applications a delimiter character, commonly bounds a regular expression. In the following specification for regular expressions the word `character' means any character (rune) but newline.</p>
<p>The syntax for a regular expression <b>e0</b> is</p>
<dl> 
 
<dd> <pre>e3:  literal | charclass | '.' | '^' | '$' | '(' e0 ')'
e2:  e3
  |  e2 REP
REP: '*' | '+' | '?'
e1:  e2
  |  e1 e2
e0:  e1
  |  e0 '|' e1
    </pre> </dd>
</dl>
<p>A <b>literal</b> is any non-metacharacter, or a metacharacter (one of <b>.*+?[]()|\^$</b>), or the delimiter preceded by</p>
<p>A <b>charclass</b> is a nonempty string <i>s</i> bracketed <b>[</b><i>s</i><b>]</b> (or <b>[^</b><i>s</i><b>]);</b> it matches any character in (or not in) <i>s</i>. A negated character class never matches newline. A substring <i>a</i><b>-</b><i>b,</i> with <i>a</i> and <i>b</i> in ascending order, stands for the inclusive range of characters between <i>a</i> and <i>b</i>. In <i>s</i>, the metacharacters an initial and the regular expression delimiter must be preceded by a other metacharacters have no special meaning and may appear unescaped.</p>
<p>A matches any character.</p>
<p>A matches the beginning of a line; matches the end of the line.</p>
<p>The <b>REP</b> operators match zero or more (<b>*</b>), one or more (<b>+</b>), zero or one (<b>?</b>), instances respectively of the preceding regular expression <b>e2</b>.</p>
<p>A concatenated regular expression, <b>e1e2</b>, matches a match to <b>e1</b> followed by a match to <b>e2</b>.</p>
<p>An alternative regular expression, <b>e0|e1</b>, matches either a match to <b>e0</b> or a match to <b>e1</b>.</p>
<p>A match to any part of a regular expression extends as far as possible without preventing a match to the remainder of the regular expression.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-regexp/">regexp</a></i>(3)</p>
