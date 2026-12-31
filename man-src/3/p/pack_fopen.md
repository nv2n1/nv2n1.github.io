---
title: "pack_fopen(3)"
name: "pack_fopen"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fopen/"
description: "pack_fopen – Opens a file according to mode. Allegro game programming library."
---

<p>pack_fopen – Opens a file according to mode. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
PACKFILE *pack_fopen(const char *filename, const char *mode);</code></pre><h2>DESCRIPTION</h2>
<p>Opens a file according to mode, which may contain any of the flags:</p>
<p>`r' - open file for reading.</p>
<p>`w' - open file for writing, overwriting any existing data.</p>
<p>`p' - open file in packed mode. Data will be compressed as it is written to the file, and automatically uncompressed during read operations. Files created in this mode will produce garbage if they are read without this flag being set.</p>
<p>`!' - open file for writing in normal, unpacked mode, but add the value F_NOPACK_MAGIC to the start of the file, so that it can later be opened in packed mode and Allegro will automatically detect that the data does not need to be decompressed.</p>
<p>Instead of these flags, one of the constants F_READ, F_WRITE, F_READ_PACKED, F_WRITE_PACKED or F_WRITE_NOPACK may be used as the mode parameter.</p>
<p>The packfile functions also understand several &quot;magic&quot; filenames that are used for special purposes. These are:</p>
<p>`#' - read data that has been appended to your executable file with the exedat utility, as if it was a regular independent disk file.</p>
<p>`filename.dat#object_name' - open a specific object from a datafile, and read from it as if it was a regular file. You can treat nested datafiles exactly like a normal directory structure, for example you could open `filename.dat#graphics/level1/mapdata'.</p>
<p>`#object_name' - combination of the above, reading an object from a datafile that has been appended onto your executable.</p>
<p>With these special filenames, the contents of a datafile object or appended file can be read in an identical way to a normal disk file, so any of the file access functions in Allegro (eg. load_pcx() and set_config_file()) can be used to read from them. Note that you can't write to these special files, though: the fake file is read only. Also, you must save your datafile uncompressed or with per-object compression if you are planning on loading individual objects from it (otherwise there will be an excessive amount of seeking when it is read).</p>
<p>Finally, be aware that the special Allegro object types aren't the same format as the files you import the data from. When you import data like bitmaps or samples into the grabber, they are converted into a special Allegro-specific format, but the `#' marker file syntax reads the objects as raw binary chunks. This means that if, for example, you want to use load_pcx() to read an image from a datafile, you should import it as a binary block rather than as a BITMAP object.</p>
<p>Example:</p>

<pre>   PACKFILE *input_file;
   
   input_file = pack_fopen(&quot;scores.dat&quot;, &quot;rp&quot;);
   if (!input_file)
      abort_on_error(&quot;Couldn't read `scores.dat'!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>On success, pack_fopen() returns a pointer to a PACKFILE structure, and on error it returns NULL and stores an error code in `errno'. An attempt to read a normal file in packed mode will cause `errno' to be set to EDOM.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fclose</b>(3alleg4), <b>pack_fopen_chunk</b>(3alleg4), <b>packfile_password</b>(3alleg4), <b>pack_fread</b>(3alleg4), <b>pack_getc</b>(3alleg4), <b>file_select_ex</b>(3alleg4), <b>pack_fopen_vtable</b>(3alleg4), <b>expackf</b>(3alleg4)</p>
