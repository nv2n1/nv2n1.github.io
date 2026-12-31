---

title: "create_datafile_index(3)"
name: "create_datafile_index"
section: "3"
letter: "c"
url: "/docs/linux/man/3-create_datafile_index/"
description: "create_datafile_index – Creates an index for a datafile. Allegro game programming library."
---

<p>create_datafile_index – Creates an index for a datafile. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
DATAFILE_INDEX *create_datafile_index(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Creates an index for a datafile, to speed up loading single objects out of it. This is mostly useful for big datafiles, which you don't want to load as a whole. The index will store the offset of all objects inside the datafile, and then you can load it quickly with &quot;load_datafile_object_indexed&quot; later. Use destroy_datafile_index to free the memory used by it again.</p>
<p>Note: If the datafile uses global compression, there is no performance gain from using an index, because seeking to the offset still requires to uncompress the whole datafile up to that offset. Example:</p>

<pre>   DATAFILE_INDEX *index = create_datafile_index(&quot;huge.dat&quot;);
   DATAFILE *object = load_datafile_object_indexed(index, 1234);
   ...
   unload_datafile_object(object);
   destroy_datafile_index(index);</pre> <h2>RETURN VALUE</h2>
<p>A pointer value which you can pass to load_datafile_object_indexed.</p>
 <h2>SEE ALSO</h2>
<p><b>destroy_datafile_index</b>(3alleg4), <b>load_datafile_object_indexed</b>(3alleg4)</p>
