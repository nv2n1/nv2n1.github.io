---

title: "allegro_exit(3)"
name: "allegro_exit"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_exit/"
description: "allegro_exit – Closes down the Allegro system."
---

<p>allegro_exit – Closes down the Allegro system.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void allegro_exit();</code></pre><h2>DESCRIPTION</h2>
<p>Closes down the Allegro system. This includes returning the system to text mode and removing whatever mouse, keyboard, and timer routines have been installed. You don't normally need to bother making an explicit call to this function, because allegro_init() installs it as an atexit() routine so it will be called automatically when your program exits.</p>
<p>Note that after you call this function, other functions like destroy_bitmap() will most likely crash. This is a problem for C++ global destructors, which usually get called after atexit(), so don't put Allegro calls in them. You can write the destructor code in another method which you can manually call before your program exits, avoiding this problem.</p>
 <h2>SEE ALSO</h2>
<p><b>install_allegro</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>destroy_bitmap</b>(3alleg4), <b>ex3d</b>(3alleg4), <b>exscn3d</b>(3alleg4), <b>exswitch</b>(3alleg4), <b>exxfade</b>(3alleg4), <b>exzbuf</b>(3alleg4)</p>
