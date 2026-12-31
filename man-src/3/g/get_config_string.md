---

title: "get_config_string(3)"
name: "get_config_string"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_config_string/"
description: "get_config_string – Retrieves a string from the configuration file. Allegro game programming library."
---

<p>get_config_string – Retrieves a string from the configuration file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
const char *get_config_string(const char *section, const char *name, const char *def);</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves a string variable from the current config file. The section name may be set to NULL to read variables from the root of the file, or used to control which set of parameters (eg. sound or joystick) you are interested in reading. Example:</p>

<pre>   const char *lang = get_config_string(&quot;system&quot;, &quot;language&quot;, &quot;EN&quot;);
   </pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the constant string found in the configuration file. If the named variable cannot be found, or its entry in the config file is empty, the value of `def' is returned.</p>
 <h2>SEE ALSO</h2>
<p><b>set_config_file</b>(3alleg4), <b>set_config_string</b>(3alleg4), <b>get_config_argv</b>(3alleg4), <b>get_config_float</b>(3alleg4), <b>get_config_hex</b>(3alleg4), <b>get_config_int</b>(3alleg4), <b>get_config_id</b>(3alleg4), <b>get_config_text</b>(3alleg4), <b>exconfig</b>(3alleg4)</p>
