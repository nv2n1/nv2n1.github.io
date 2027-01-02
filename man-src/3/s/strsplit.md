---
title: "strsplit(3)"
name: "strsplit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strsplit/"
description: "strsplit – split string into words"
---

<p>strsplit – split string into words</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;publib.h&gt;
int strsplit(char *src, char **words, int maxw, const char *sep);</code></pre><h2>DESCRIPTION</h2>
<p><i>strsplit</i> splits the <i>src</i> string into words separated by one or more of the characters in <i>sep</i> (or by whitespace characters, as specified by <i><a href="/docs/linux/man/3-isspace/">isspace</a></i>(3), if <i>sep</i> is the empty string). Pointers to the words are stored in successive elements in the array pointed to by <i>words</i>. No more than <i>maxw</i> pointers are stored. The input string is modifed by replacing the separator character following a word with '\0'. However, if there are more than <i>maxw</i> words, only <i>maxw</i>-1 words will be returned, and the <i>maxw</i>th pointer in the array will point to the rest of the string. If <i>maxw</i> is 0, no modification is done. This can be used for counting how many words there are, e.g., so that space for the word pointer table can be allocated dynamically.</p>
<p>strsplit splits the src string into words separated by one or more of the characters in sep (or by whitespace characters, as defined by <a href="/docs/linux/man/3-isspace/">isspace</a>(3), if sep is the empty string). The src string is modified by replacing the separator character after each word with '\0'. A pointer to each word is stored into successive elements of the array words. If there are more than maxw words, a '\0' is stored after the first maxw-1 words only, and the words[maxw-1] will contain a pointer to the rest of the string after the word in words[maxw-2].</p>
 <h2>RETURN VALUE</h2>
<p><i>strsplit</i> returns the total number of words in the input string.</p> <h2>EXAMPLE</h2>
<p>Assuming that words are separated by white space, to count the number of words on a line, one might say the following.</p>

<pre>n = strsplit(line, NULL, 0, &quot;&quot;);
</pre>
<pre>To print out the fields of a colon-separated list (such as PATH, or a
line from /etc/passwd or /etc/group), one might do the following.

char *fields[15];
int i, n;
n = strsplit(list, fields, 15, &quot;:&quot;);
if (n &gt; 15)
	n = 15;
for (i = 0; i &lt; n; ++i)
	printf(&quot;field %d: %s\n&quot;, i, fields[i]);
</pre>
<pre>In real life, one would of course prefer to not restrict the number of
fields, so one might either allocated the pointer table dynamically
(first counting the number of words using something like the first
example), or realize that since it is the original string that is
being modified, one can do the following:

char *fields[15];
int i, n;
do {
	n = strsplit(list, fields, 15, &quot;:&quot;);
	if (n &gt; 15)
		n = 15;
	for (i = 0; i &lt; n; ++i)
		printf(&quot;field %d: %s\n&quot;, i, fields[i]);
	list = field[n-1] + strlen(field[n-1]);
} while (n == 15);
</pre> <h2>SEE ALSO</h2>
<p>publib(3), <a href="/docs/linux/man/3-strtok/">strtok</a>(3)</p> <h2>AUTHOR</h2>
<p>The idea for this function came from C-News source code by Henry Spencer and Geoff Collyer. Their function is very similar, but this implementation is by Lars Wirzenius (lars.wirzenius@helsinki.fi)</p>
