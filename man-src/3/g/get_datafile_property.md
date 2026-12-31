---

title: "get_datafile_property(3)"
name: "get_datafile_property"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_datafile_property/"
description: "get_datafile_property – Returns the property string for the object. Allegro game programming library."
---

<p>get_datafile_property – Returns the property string for the object. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
const char *get_datafile_property(const DATAFILE *dat, int type);</code></pre><h2>DESCRIPTION</h2>
<p>Finds the property type of a DATAFILE object. The type parameter must be a value created with the DAT_ID() macro. Example:</p>

<pre>   const char *name;
   ...
   name = get_datafile_property(game_data,
                                DAT_ID('N','A','M','E'));
   if (name == empty_string)
      abort_on_error(&quot;Object doesn't have a name!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the text string for the object, or a pointer to the variable empty_string if the property isn't present.</p>
 <h2>SEE ALSO</h2>
<p><b>DAT_ID</b>(3alleg4), <b>empty_string</b>(3alleg4)</p>
