---

title: "hdf_set_buf(3)"
name: "hdf_set_buf"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hdf_set_buf/"
description: "hdf_set_buf – Set the value of a node without duplicating the value"
---

<p>hdf_set_buf – Set the value of a node without duplicating the value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/neo_hdf.h&gt;
NEOERR* hdf_set_buf (HDF *hdf, const char *name, char *value);</code></pre><h2>ARGUMENTS</h2>
<p>hdf -&gt; the hdf dataset node <br/> name -&gt; the name to walk to <br/> value -&gt; the malloc'd value</p>
 <h2>DESCRIPTION</h2>
<p>hdf_set_buf is similar to hdf_set_value, except the dataset takes ownership of the value instead of making a copy of it. The dataset assumes that value was malloc'd, since it will attempt to free it when hdf_destroy is called</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-hdf_set_symlink/">hdf_set_symlink</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_valuef/">hdf_get_valuef</a></b>(3), <b>compareFunc)</b>(3), <b><a href="/docs/linux/man/3-hdf_dump_str/">hdf_dump_str</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_int_value/">hdf_get_int_value</a></b>(3), <b><a href="/docs/linux/man/3-hdf_read_string_ignore/">hdf_read_string_ignore</a></b>(3), <b><a href="/docs/linux/man/3-hdf_copy/">hdf_copy</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_node/">hdf_get_node</a></b>(3), <b><a href="/docs/linux/man/3-hdf_set_value/">hdf_set_value</a></b>(3), <b><a href="/docs/linux/man/3-hdf_obj_child/">hdf_obj_child</a></b>(3), <b><a href="/docs/linux/man/3-hdf_read_string/">hdf_read_string</a></b>(3), <b><a href="/docs/linux/man/3-hdf_set_buf/">hdf_set_buf</a></b>(3), <b><a href="/docs/linux/man/3-hdf_register_fileload/">hdf_register_fileload</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_obj/">hdf_get_obj</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_attr/">hdf_get_attr</a></b>(3), <b><a href="/docs/linux/man/3-hdf_obj_top/">hdf_obj_top</a></b>(3), <b><a href="/docs/linux/man/3-hdf_dump_format/">hdf_dump_format</a></b>(3), <b><a href="/docs/linux/man/3-hdf_destroy/">hdf_destroy</a></b>(3), <b><a href="/docs/linux/man/3-hdf_init/">hdf_init</a></b>(3), <b><a href="/docs/linux/man/3-hdf_obj_value/">hdf_obj_value</a></b>(3), <b><a href="/docs/linux/man/3-hdf_write_string/">hdf_write_string</a></b>(3), <b>hdf_set_valuevf</b>(3), <b><a href="/docs/linux/man/3-hdf_sort_obj/">hdf_sort_obj</a></b>(3), <b><a href="/docs/linux/man/3-hdf_write_file_atomic/">hdf_write_file_atomic</a></b>(3), <b><a href="/docs/linux/man/3-hdf_obj_attr/">hdf_obj_attr</a></b>(3), <b><a href="/docs/linux/man/3-hdf_set_valuef/">hdf_set_valuef</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_copy/">hdf_get_copy</a></b>(3), <b><a href="/docs/linux/man/3-hdf_write_file/">hdf_write_file</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_valuevf/">hdf_get_valuevf</a></b>(3), <b><a href="/docs/linux/man/3-hdf_set_int_value/">hdf_set_int_value</a></b>(3), <b><a href="/docs/linux/man/3-hdf_dump/">hdf_dump</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_value/">hdf_get_value</a></b>(3), <b><a href="/docs/linux/man/3-hdf_set_copy/">hdf_set_copy</a></b>(3), <b><a href="/docs/linux/man/3-hdf_obj_next/">hdf_obj_next</a></b>(3), <b><a href="/docs/linux/man/3-hdf_search_path/">hdf_search_path</a></b>(3), <b><a href="/docs/linux/man/3-hdf_obj_name/">hdf_obj_name</a></b>(3), <b><a href="/docs/linux/man/3-hdf_set_attr/">hdf_set_attr</a></b>(3), <b><a href="/docs/linux/man/3-hdf_get_child/">hdf_get_child</a></b>(3), <b>hdf_remove_tree</b></p>
