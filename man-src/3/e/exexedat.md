---

title: "exexedat(3)"
name: "exexedat"
section: "3"
letter: "e"
url: "/docs/linux/man/3-exexedat/"
description: "exexedat – Appending datafiles onto your executable. Allegro game programming library."
---

<p>exexedat – Appending datafiles onto your executable. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;</code></pre><p>Example exexedat</p><h2>DESCRIPTION</h2>
<p>This program demonstrates how to access the contents of an Allegro datafile (created by the grabber utility) linked to the executable by the exedat tool. It is basically the exdata example with minor modifications.</p>
<p>You may ask: how do you compile, append and exec your program?</p>
<p>Answer: like this...</p>
<p>1) Compile your program like normal. Use the magic filenames with '#' to load your data where needed.</p>
<p>2) Once you compressed your program, run &quot;exedat foo.exe data.dat&quot;</p>
<p>3) Finally run your program.</p>
<p>Note that appending data to the end of binaries may not be portable across all platforms supported by Allegro.</p>
 <h2>SEE ALSO</h2>
<p><b>DATAFILE</b>(3alleg4), <b>END_OF_MAIN</b>(3alleg4), <b>allegro_error</b>(3alleg4), <b>allegro_init</b>(3alleg4), <b>allegro_message</b>(3alleg4), <b>blit</b>(3alleg4), <b>font</b>(3alleg4), <b>install_keyboard</b>(3alleg4), <b>line</b>(3alleg4), <b>load_datafile</b>(3alleg4), <b>makecol</b>(3alleg4), <b>readkey</b>(3alleg4), <b>screen</b>(3alleg4), <b>set_color_conversion</b>(3alleg4), <b>set_gfx_mode</b>(3alleg4), <b>set_palette</b>(3alleg4), <b>textout_ex</b>(3alleg4), <b>unload_datafile</b>(3alleg4)</p>
