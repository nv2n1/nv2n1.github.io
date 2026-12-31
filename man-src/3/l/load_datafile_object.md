---

title: "load_datafile_object(3)"
name: "load_datafile_object"
section: "3"
letter: "l"
url: "/docs/linux/man/3-load_datafile_object/"
description: "load_datafile_object – Loads a specific object from a datafile. Allegro game programming library."
---

<p>load_datafile_object – Loads a specific object from a datafile. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
DATAFILE *load_datafile_object(const char *filename, const char *objectname);</code></pre><h2>DESCRIPTION</h2>
<p>Loads a specific object from a datafile. This won't work if you strip the object names from the file, and it will be very slow if you save the file with global compression. Example:</p>

<pre>   /* Load only the music from the datafile. */
   music_object = load_datafile_object(&quot;datafile.dat&quot;,
                                       &quot;MUSIC&quot;);
   /* Play it and wait a moment for it. */
   play_midi(music_object-&gt;dat);
   ...
   /* Destroy unneeded music. */
   unload_datafile_object(music_object);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a single DATAFILE element whose `dat' member points to the object, or NULL if there was an error or there was no object with the requested name. Remember to free this DATAFILE later to avoid memory leaks, but use the correct unloading function!</p>
 <h2>SEE ALSO</h2>
<p><b>unload_datafile_object</b>(3alleg4), <b>load_datafile</b>(3alleg4), <b>set_color_conversion</b>(3alleg4), <b>find_datafile_object</b>(3alleg4), <b>register_datafile_object</b>(3alleg4)</p>
