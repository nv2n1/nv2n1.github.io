---

title: "allegro_error(3)"
name: "allegro_error"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_error/"
description: "allegro_error – Stores the last Allegro error message."
---

<p>allegro_error – Stores the last Allegro error message.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern char allegro_error[ALLEGRO_ERROR_SIZE];</code></pre><h2>DESCRIPTION</h2>
<p>Text string used by set_gfx_mode(), install_sound() and other functions to report error messages. If they fail and you want to tell the user why, this is the place to look for a description of the problem. Example:</p>

<pre>   void abort_on_error(const char *message)
   {
      if (screen != NULL)
         set_gfx_mode(GFX_TEXT, 0, 0, 0, 0);
   
      allegro_message(&quot;%s.\nLast Allegro error `%s'\n&quot;,
                      message, allegro_error);
      exit(-1);
   }
   ...
      if (some_allegro_function() == ERROR_CODE)
         abort_on_error(&quot;Error calling some function!&quot;);</pre> <h2>SEE ALSO</h2>
<p><b>set_gfx_mode</b>(3alleg4), <b>install_sound</b>(3alleg4)</p>
