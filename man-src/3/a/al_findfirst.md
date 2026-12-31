---

title: "al_findfirst(3)"
name: "al_findfirst"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_findfirst/"
description: "al_findfirst – Low-level function for searching files. Allegro game programming library."
---

<p>al_findfirst – Low-level function for searching files. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int al_findfirst(const char *pattern, struct al_ffblk *info, int attrib);</code></pre><h2>DESCRIPTION</h2>
<p>Low-level function for searching files. This function finds the first file which matches the given wildcard specification and file attributes (see above). The information about the file (if any) will be put in the al_ffblk structure which you have to provide. The al_ffblk structure looks like:</p>

<pre>   struct al_ffblk
   {
      int attrib;       - actual attributes of the file found
      time_t time;      - modification time of file
      char name[512];   - name of file
   };
   </pre><p>There is some other stuff in the structure as well, but it is there for internal use only. Example:</p>
<pre>   struct al_ffblk info;
   
   if (al_findfirst(&quot;*.pcx&quot;, &amp;info, FA_ALL) != 0) {
      /* Tell user there are no PCX files. */
      return;
   }</pre> <h2>RETURN VALUE</h2>
<p>The function returns non-zero if no match is found or if an error occurred and, in the latter case, sets `errno' accordingly. It returns zero if a match is found, allocating some memory for internal use in the structure. Therefore you have to close your search when you are finished to avoid memory leaks in your program.</p>
 <h2>SEE ALSO</h2>
<p><b>al_findnext</b>(3alleg4), <b>al_findclose</b>(3alleg4), <b>al_ffblk_get_size</b>(3alleg4)</p>
