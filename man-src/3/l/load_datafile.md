---

title: "load_datafile(3)"
name: "load_datafile"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_datafile/"
description: "load_datafile – Loads a datafile into memory. Allegro game programming library."
---

<p>load_datafile – Loads a datafile into memory. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
DATAFILE *load_datafile(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a datafile into memory in one go. If the datafile has been encrypted, you must first call packfile_password() to set the appropriate key. If the datafile contains truecolor graphics, you must set the video mode or call set_color_conversion() before loading it. Example:</p>

<pre>   /* Load the resources for our game. */
   DATAFILE *dat = load_datafile(&quot;game.dat&quot;);
   if (!dat)
      abort_on_error(&quot;Couldn't load sound resources!&quot;);
   /* Use resources. */
   ...
   /* Destroy them when we don't need them any more. */
   unload_datafile(dat);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the DATAFILE, or NULL on error. Remember to free this DATAFILE later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_datafile_callback</b>(3alleg4), <b>unload_datafile</b>(3alleg4), <b>load_datafile_object</b>(3alleg4), <b>set_color_conversion</b>(3alleg4), <b>fixup_datafile</b>(3alleg4), <b>packfile_password</b>(3alleg4), <b>find_datafile_object</b>(3alleg4), <b>register_datafile_object</b>(3alleg4), <b>excustom</b>(3alleg4), <b>exdata</b>(3alleg4), <b>exexedat</b>(3alleg4), <b>exgui</b>(3alleg4), <b>exsprite</b>(3alleg4), <b>exunicod</b>(3alleg4)</p>
