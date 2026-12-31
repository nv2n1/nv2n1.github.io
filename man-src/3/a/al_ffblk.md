---

title: "al_ffblk(3)"
name: "al_ffblk"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_ffblk/"
description: "al_ffblk – Cross platform structure storing file information. Allegro game programming library."
---

<p>al_ffblk – Cross platform structure storing file information. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>struct al_ffblk</p><h2>DESCRIPTION</h2>
<pre>   int attrib;       - actual attributes of the file found
   time_t time;      - modification time of file
   char name[512];   - name of file
   </pre>
<p>Read the description of al_findfirst for a description on how to obtain/use this structure.</p>
 <h2>SEE ALSO</h2>
<p><b>al_findfirst</b>(3alleg4), <b>al_ffblk_get_size</b>(3alleg4)</p>
