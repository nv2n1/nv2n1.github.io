---
title: "ustrtok(3)"
name: "ustrtok"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ustrtok/"
description: "ustrtok – Retrieves tokens from a string. Allegro game programming library."
---

<p>ustrtok – Retrieves tokens from a string. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *ustrtok(char *s, const char *set);</code></pre><h2>DESCRIPTION</h2>
<p>This function retrieves tokens from `s' which are delimited by characters from `set'. To initiate the search, pass the string to be searched as `s'. For the remaining tokens, pass NULL instead. Warning: Since ustrtok alters the string it is parsing, you should always copy the string to a temporary buffer before parsing it. Also, this function is not re-entrant (ie. you cannot parse two strings at the same time). Example:</p>

<pre>   char *word;
   char string[]=&quot;some-words with dashes&quot;;
   char *temp = ustrdup(string);
   word = ustrtok(temp, &quot; -&quot;);
   while (word) {
      allegro_message(&quot;Found `%s'\n&quot;, word);
      word = ustrtok(NULL, &quot; -&quot;);
   }
   free(temp);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the token, or NULL if no more are found.</p>
 <h2>SEE ALSO</h2>
<p><b>uconvert</b>(3alleg4), <b>ustrchr</b>(3alleg4), <b>ustrrchr</b>(3alleg4), <b>ustrstr</b>(3alleg4), <b>ustrpbrk</b>(3alleg4), <b>ustrtok_r</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>ustrncpy</b>(3alleg4), <b>exgui</b>(3alleg4)</p>
