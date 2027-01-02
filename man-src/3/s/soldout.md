---
title: "soldout(3)"
name: "soldout"
section: "3"
letter: "s"
url: "/docs/linux/man/3-soldout/"
description: "soldout – markdown parser library"
---

<p><code>soldout</code> – markdown parser library</p> <h2>DESCRIPTION</h2>
<p>The <code>soldout</code> library only performs the parsing of markdown input, the construction of the output is left to a renderer, which is a set of callback functions called when markdown elements are encountered. Pointers to these functions are gathered into a <var>struct mkd_renderer</var> along with some renderer-related data.</p>
<p>Basic usage will be:</p>
<ol> <li>Create output, input buffers by <code>bufnew</code>() function.</li> <li>Fill input buffer by <code>bufput</code>() function.</li> <li>Create <var>struct mkd_renderer</var> or use provided renderer.</li> <li>Call <code>markdown</code>() function.</li> <li>Process output buffer.</li> <li>Call <code>bufrelease</code>() function to clean up buffers.</li>
</ol> <h2>EXAMPLES</h2>
<p>Simple example that uses first argument as a markdown string, converts it to an HTML and outputs it to stdout.</p> <pre>#include &lt;stdio.h&gt;

#include &lt;buffer.h&gt;
#include &lt;markdown.h&gt;
#include &lt;renderers.h&gt;

#define INPUT_UNIT  1024
#define OUTPUT_UNIT 64

int
main(int argc, char *argv[])
{
  struct buf *ib, *ob;

  /* Make sure we have enough arguments. */
  if (argc != 2) {
    return 1;
  }

  ib = bufnew(INPUT_UNIT);
  ob = bufnew(OUTPUT_UNIT);

  /* bufputs() is a wrapper over bufput() for NUL-terminated string. */
  bufputs(ib, argv[1]);

  markdown(ob, ib, &amp;mkd_html);

  /* Note the resulted data is not NUL-terminated string;
   * to make it use bufnullterm(). */
  printf(&quot;%.*s&quot;, (int)ob-&gt;size, ob-&gt;data);

  bufrelease(ib);
  bufrelease(ob);
  return 0;
}</pre> <h2>SEE ALSO</h2>
<p>soldout_array(3), soldout_buffer(3), soldout_markdown(3), soldout_renderers(3), <a href="http://daringfireball.net/projects/markdown/">John Gruber's markdown format</a></p> <h2>AUTHORS</h2>
<p>The <code>soldout</code> library was written by Natasha &quot;Kerensikova&quot; Porte &lt;<a href="mailto:natacha@instinctive.eu">natacha@instinctive.eu</a>&gt;. Manual page was originally written by Massimo Manghi &lt;<a href="mailto:mxmanghi@apache.org">mxmanghi@apache.org</a>&gt;, and rewritten to mdoc format by Svyatoslav Mishyn &lt;<a href="mailto:juef@openmailbox.org">juef@openmailbox.org</a>&gt;.</p>
