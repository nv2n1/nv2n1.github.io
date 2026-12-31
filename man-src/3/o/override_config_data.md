---

title: "override_config_data(3)"
name: "override_config_data"
section: "3"
letter: "o"
url: "/docs/linux/man/3-override_config_data/"
description: "override_config_data – Specifies a block of data containing config overrides. Allegro game programming library."
---

<p>override_config_data – Specifies a block of data containing config overrides. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void override_config_data(const char *data, int length);</code></pre><h2>DESCRIPTION</h2>
<p>Version of override_config_file() which uses a block of data that has already been read into memory. The length of the block has to be specified in bytes. Example:</p>

<pre>   /* Force German as system language, Spanish keyboard map. */
   const char *override_data = &quot;[system]\n&quot;
      &quot;language=DE\n&quot;
      &quot;keyboard=ES&quot;;
   override_config_data(override_data, ustrsize(override_data));</pre>
<p>Note that this function and override_config_file() are mutually exclusive, i.e. calling one will cancel the effects of the other.</p>
 <h2>SEE ALSO</h2>
<p><b>override_config_file</b>(3alleg4), <b>set_config_data</b>(3alleg4)</p>
