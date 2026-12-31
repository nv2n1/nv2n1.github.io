---

title: "get_executable_name(3)"
name: "get_executable_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_executable_name/"
description: "get_executable_name – Obtains the full path to the current executable. Allegro game programming library."
---

<p>get_executable_name – Obtains the full path to the current executable. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void get_executable_name(char *buf, int size);</code></pre><h2>DESCRIPTION</h2>
<p>Fills `buf' with the full path to the current executable, writing at most `size' bytes. This generally comes from `argv[0]' but on Unix systems it tries to get the information from the `/proc' filesystem first, searching the directories specified in `$PATH' if necessary. If this fails too, it tries to find the executable name from the output of the `ps' command, using `argv[0]' only as a last resort if all other options fail. Example:</p>

<pre>   char name[200];
   ...
   get_executable_name(name, sizeof(name));
   allegro_message(&quot;Running `%s'\n&quot;, name);</pre>
