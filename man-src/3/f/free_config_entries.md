---

title: "free_config_entries(3)"
name: "free_config_entries"
section: "3"
letter: "f"
url: "/docs/linux/man/3-free_config_entries/"
description: "free_config_entries – Frees memory allocated for config entry lists. Allegro game programming library."
---

<p>free_config_entries – Frees memory allocated for config entry lists. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int free_config_entries(const char ***names);</code></pre><h2>DESCRIPTION</h2>
<p>Once you are done with the string arrays filled in by list_config_entries and list_config_sections, you can free them again with this function. The passed array pointer will be set to NULL, and you directly can pass the same pointer again to list_config_entries or list_config_sections later - but you also could pass them again without freeing first, since the memory is re-allocated when the pointer is not NULL.</p>
<p>See list_config_entries for an example of how to use it.</p>
 <h2>SEE ALSO</h2>
<p><b>list_config_entries</b>(3alleg4), <b>list_config_sections</b>(3alleg4)</p>
