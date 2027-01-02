---
title: "example(7)"
name: "example"
section: "7"
letter: "e"
url: "/docs/linux/man/7-example/"
description: "libmawk-example – how to use the library"
---

<p>libmawk-example – how to use the library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Libmawk is a library that lets applications to embed awk scripts using the code of the popular implementation <b>mawk.</b> The normal process is to call libmawk_initialize() to set up a new mawk context (with script(s) loaded), then in the main loop feed it using libmawk_append_input(). For &quot;out of band&quot; communication, the program may also call functions implemented in awk and read (or modify) global variables of the awk script. The hos tapplication usally will also bind some of its functions to the context using libmawk_register_function, which allows the awk script to call the host applicaiton's functions directly as they were awk builtins or user defined functions. After the main loop, the application destroys the context freeing up all memory allocated for the script(s).</p>
<p>One context is for one awk program. One awk program may consist of multiple script files (just as with command line awk, with multiple -f filename arguments). Libmawk is instance safe, the host application may create multiple instances of contexts with the same or with different set of awk scripts loaded. These contexts are totally separate, no variables, functions or any sort of states are shared. However, the host application may provide means of communication between those scripts by custom functions or by copying variable contents between them.</p> <h2>Example application</h2>
<p>The following example application creates a single context to demonstrate all the above mentioned functionality.</p>
<pre>#include &lt;stdio.h&gt;
#include &lt;libmawk.h&gt;
/*
  Purpose: load and run a script using the command
           line syntax of mawk but using a virtual
           stdin buffer instead of the real stdin.
  Run: ./app -f test.awk
*/
int main(int argc, char **argv)
{
  mawk_state_t *m;
  /* init a context, execute BEGIN */
  m = libmawk_initialize(argc, argv);
  if (m == NULL) {
    fprintf(stderr, &quot;libmawk_initialize failed, exiting\n&quot;);
    return 1;
  }
  /* feed in some data on the virtual stdin */
  libmawk_append_input(m, &quot;This is a\nmultiline test input\nfor the artificial input buffer.\n&quot;);
  /* run the MAIN part of the script as long as
     there's data in the buffer of the virtual stdin */
  libmawk_run_main(m);
  /* run END and free the context */
  libmawk_uninitialize(m);
  return 0;
}
</pre>
