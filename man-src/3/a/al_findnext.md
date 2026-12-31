---

title: "al_findnext(3)"
name: "al_findnext"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_findnext/"
description: "al_findnext – Finds the next file in a search started by al_findfirst(). Allegro game programming library."
---

<p>al_findnext – Finds the next file in a search started by al_findfirst(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int al_findnext(struct al_ffblk *info);</code></pre><h2>DESCRIPTION</h2>
<p>This finds the next file in a search started by al_findfirst(). Example:</p>

<pre>   if (al_findfirst(&quot;*.pcx&quot;, &amp;info, 0) != 0)
      return;
   
   do {
      /* Do something useful here with info.name. */
   } while (al_findnext(&amp;info) == 0);
   
   al_findclose(&amp;info);</pre> <h2>RETURN VALUE</h2>
<p>Returns zero if a match is found, non-zero if none is found or if an error occurred and, in the latter case, sets errno accordingly.</p>
 <h2>SEE ALSO</h2>
<p><b>al_findfirst</b>(3alleg4), <b>al_findclose</b>(3alleg4)</p>
