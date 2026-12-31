---

title: "find_datafile_object(3)"
name: "find_datafile_object"
section: "3"
letter: "f"
url: "/docs/linux/man/3-find_datafile_object/"
description: "find_datafile_object – Searches a datafile for an object with a name. Allegro game programming library."
---

<p>find_datafile_object – Searches a datafile for an object with a name. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
DATAFILE *find_datafile_object(const DATAFILE *dat, const char *objectname);</code></pre><h2>DESCRIPTION</h2>
<p>Searches an already loaded datafile for an object with the specified name. In the name you can use `/' and `#' separators for nested datafile paths. Example:</p>

<pre>   char level_name[10];
   DATAFILE *dat, *level;
   ...
   uszprintf(level_name, sizeof(buffer),
             &quot;LEVEL_%02d&quot;, level_number);
   level = find_datafile_object(dat, level_name);
   if (!level)
      abort_on_error(&quot;That level doesn't exist!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a single DATAFILE element whose `dat' member points to the object, or NULL if the object could not be found.</p>
 <h2>SEE ALSO</h2>
<p><b>load_datafile</b>(3alleg4), <b>load_datafile_object</b>(3alleg4)</p>
