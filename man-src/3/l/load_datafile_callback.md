---

title: "load_datafile_callback(3)"
name: "load_datafile_callback"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_datafile_callback/"
description: "load_datafile_callback – Loads a datafile into memory, calling a hook per object. Allegro game programming library."
---

<p>load_datafile_callback – Loads a datafile into memory, calling a hook per object. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
DATAFILE *load_datafile_callback(const char *filename, void (*callback)(DATAFILE *d));</code></pre><h2>DESCRIPTION</h2>
<p>Loads a datafile into memory, calling the specified hook function once for each object in the file, passing it a pointer to the object just read. You can use this to implement very simple loading screens where every time the hook is called, the screen is updated to let the user know your program is still loading from disk:</p>

<pre>   void load_callback(DATAFILE *dat_obj)
   {
      static const char indicator[] = &quot;-\\|/-.oOXOo.&quot;;
      static int current = 0;
       
      /* Show a different character every time. */
      textprintf_ex(screen, font, 0, 0, makecol(0, 0, 0),
                    makecol(255, 255, 255), &quot;%c Loading %c&quot;,
                    indicator[current], indicator[current]);
      /* Increase index and check if we need to reset it. */
      current++;
      if (!indicator[current])
         current = 0;
   }
      ...
      dat = load_datafile_callback(&quot;data.dat&quot;, load_callback);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the DATAFILE or NULL on error. Remember to free this DATAFILE later to avoid memory leaks.</p>
 <h2>SEE ALSO</h2>
<p><b>load_datafile</b>(3alleg4), <b>unload_datafile</b>(3alleg4), <b>load_datafile_object</b>(3alleg4), <b>set_color_conversion</b>(3alleg4), <b>fixup_datafile</b>(3alleg4), <b>packfile_password</b>(3alleg4), <b>find_datafile_object</b>(3alleg4), <b>register_datafile_object</b>(3alleg4)</p>
