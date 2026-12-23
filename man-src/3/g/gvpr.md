---
title: "gvpr(3)"
name: "gvpr"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gvpr/"
description: "libgvpr – library for graph filtering"
---

<p><b>libgvpr</b> - library for graph filtering</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;graphviz/gvpr.h&gt;
  /* If set, gvpr calls exit() on errors */
#define GV_USE_EXIT 1
  /* If set, gvpr stores output graphs in gvpropts */
#define GV_USE_OUTGRAPH 2
typedef ssize_t (*gvprwr) (void*, const char *buf, size_t nbyte, void*);
typedef struct {
    Agraph_t** ingraphs;      /* NULL-terminated array of input graphs */
    int n_outgraphs;          /* if GV_USE_OUTGRAPH set, output graphs */
    Agraph_t** outgraphs;
    gvprwr out;               /* write function for stdout */
    gvprwr err;               /* write function for stderr */
    int flags;
} gvpropts;
extern int gvpr (int argc, char *argv[], gvpropts* opts);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gvpr</b> library allows an application to perform general-purpose graph manipulation and filtering based on an awk-like language. (For a more complete description of this language, see <a href="/docs/linux/man/1-gvpr/">gvpr</a>(1).)</p>
<p>The library has a single entry point: the <i>gvpr()</i> function. This provides a standard <i>argc/argv</i> interface, along with a structure to support in-core graphs, application print functions, along with additional options.</p>
<p>When called, <i>gvpr()</i> processes any flags provided in the <i>argv</i> array, and compiles the <b>gvpr</b> program to be run (provided either via the <i>-f</i> flag or as an item in <i>argv</i>). It then runs the program on each input graph. If <i>opts-&gt;ingraphs</i> is non-NULL, this is taken as a NULL-terminated array of in-core graphs to be used as input. Otherwise, the unprocessed elements of <i>argv</i> are taken to be the names of files containing graphs to be processed. (If none remain, <b>gvpr</b> will read from stdin.)</p>
<p>Normally, <b>gvpr</b> writes any output graph to stdout. However, if the flag <i>GV_USE_OUTGRAPH</i> is set in <i>opts-&gt;flags</i>, the output graphs will be stored in an array pointed to be <i>opts-&gt;outgraphs</i> and the count will be stored in <i>opts-&gt;n_outgraphs</i>. In this case, the application must call <i>agclose()</i> on each output graph when it is done with it.</p>
<p>The application can override the default write functions for stdout and stderr using the <i>out</i> and <i>err</i> fields in <i>opts</i>. When called by <b>gvpr</b>, the second argument will point to a buffer of characters to be written, while the third argument provides the number of characters. The function should return the number of bytes actually written.</p> <h2>RETURN VALUES</h2>
<p>Normally, <b>gvpr</b> returns 0 on success and non-zero if an error occurs. Any relevant error message will have been written to stderr or the application's <i>opts-&gt;err</i> function will have been called. If, however, <i>GV_USE_EXIT</i> is set in <i>opts-&gt;flags</i>, <b>gvpr</b> will call <a href="/docs/linux/man/3-exit/">exit</a>(3) in case of an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gvpr/">gvpr</a></b>(1), <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1), <b><a href="/docs/linux/man/3-cgraph/">cgraph</a></b>(3)</p>
 <h2>AUTHORS</h2>
<p>Emden Gansner (erg@research.att.com).</p>
