---
title: "s3dw_ani_mate(3)"
name: "s3dw_ani_mate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_ani_mate/"
description: "s3dw_ani_mate – doing the whole animation thing"
---

<p>s3dw_ani_mate – doing the whole animation thing</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
void s3dw_ani_mate(void);</code></pre><h2>DESCRIPTION</h2>
<p>Just call this in your mainloop if you want some nice window sliding animations. it's somewhat bloating, but you don't want to miss it ;)</p>
 <pre> #include &lt;time.h&gt;   // nanosleep()
 static struct timespec t={0.33*1000*1000}; // 33 mili seconds
 void mainloop()
 {
         // keep this in your mainloop. this will do smooth animations for you ...
         s3dw_ani_mate();
         nanosleep(&amp;t,NULL);
 }
 ....
 s3d_mainloop(mainloop);</pre> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
