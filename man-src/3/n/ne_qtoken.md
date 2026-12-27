---
title: "ne_qtoken(3)"
name: "ne_qtoken"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_qtoken/"
description: "ne_token, ne_qtoken – string tokenizers"
---

<p>ne_token, ne_qtoken – string tokenizers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
char *ne_token(char **str, char sep);
char *ne_qtoken(char **str, char sep, const char *quotes);</code></pre><h2>DESCRIPTION</h2>
<p><b>ne_token</b> and <b>ne_qtoken</b> tokenize the string at the location stored in the pointer <i>str</i>. Each time the function is called, it returns the next token, and modifies the <i>str</i> pointer to point to the remainder of the string, or NULL if there are no more tokens in the string. A token is delimited by the separator character <i>sep</i>; if <b>ne_qtoken</b> is used any quoted segments of the string are skipped when searching for a separator. A quoted segment is enclosed in a pair of one of the characters given in the <i>quotes</i> string.</p>
<p>The string being tokenized is modified each time the tokenizing function is called; replacing the next separator character with a NUL terminator.</p> <h2>EXAMPLES</h2>
<p>The following function prints out each token in a comma-separated string <i>list</i>, which is modified in-place:</p>
 <pre>static void splitter(char *list)
{
  do {
    printf(&quot;Token: %s\n&quot;, ne_token(&amp;list, ','));
  while (list);
}</pre> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
