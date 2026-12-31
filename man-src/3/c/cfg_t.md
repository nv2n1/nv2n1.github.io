---

title: "cfg_t(3)"
name: "cfg_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cfg_t/"
description: "cfg_t – Data structure holding information about a \"section\"."
---

<p>cfg_t – Data structure holding information about a &quot;section&quot;.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;confuse.h&gt;</code></pre><h3>Data Fields</h3><p>cfg_flag_t flags Any flags passed to cfg_init(). char * name The name of this section, the root section returned from cfg_init() is always named root". char * comment Optional annotation/comment. cfg_opt_t * opts Array of options. char * title Optional title for this section, only set if CFGF_TITLE flag is set. char * filename Name of the file being parsed. int line Line number in the config file. cfg_errfunc_t errfunc This function (if set with cfg_set_error_function) is called for any error message. cfg_searchpath_t * path Linked list of directories to search. cfg_print_filter_func_t pff Printing filter function. char * raw Verbatim body, set for CFGT_RAWSEC sections.</p><h2>Detailed Description</h2>
<p>Data structure holding information about a &quot;section&quot;.</p>
<p>Sections can be nested. A section has a list of options (strings, numbers, booleans or other sections) grouped together.</p>
<p><b>Examples</b> <br/> <b>addsec.c</b>, <b>cli.c</b>, <b>deprecated.c</b>, <b>env.c</b>, <b>ftpconf.c</b>, <b>nested.c</b>, <b>parsebuf.c</b>, <b>reread.c</b>, and <b>simple.c</b>.</p> <h2>Field Documentation</h2> <h3><b>cfg_errfunc_t</b> cfg_t::errfunc</h3>
<p>This function (if set with cfg_set_error_function) is called for any error message.</p>
<p>Referenced by <b>cfg_addtsec()</b>, <b>cfg_error()</b>, <b>cfg_init()</b>, <b>cfg_set_error_function()</b>, and <b>cfg_setopt()</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libConfuse from the source code.</p>
