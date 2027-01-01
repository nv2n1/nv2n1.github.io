---
title: "ec_editline(3)"
name: "ec_editline"
section: "3"
letter: "e"
url: "/docs/linux/man/3-ec_editline/"
description: "ec_editline – Create an editline instance with default behavior."
---

<p>ec_editline – Create an editline instance with default behavior.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ecoli/editline.h&gt;
struct ec_editline * ec_editline(
    /*
     * The name of the invoking program, used when reading the editrc(5) file
     * to determine which settings to use.
     */
    const char                  *prog,
    FILE                        *f_in,   /* The input stream to use. */
    FILE                        *f_out,  /* The output stream to use. */
    FILE                        *f_err,  /* The error stream to use. */
    /*
     * Flags to customize initialization. See ec_editline_init_flags.
     */
    enum ec_editline_init_flags  flags
);</code></pre><h2>DESCRIPTION</h2>
<p>It allocates and initializes an <i>ec_editline</i> structure, calls editline's el_init(), and does the editline configuration according to given flags.</p>
<p>After that, the user must call <i>ec_editline_set_node()</i> to attach the grammar to the editline.</p> <h2>STRUCTURES</h2>
<pre><b></b>
<b>enum ec_editline_init_flags {</b>
<b></b>
<b></b>
<b></b>    /*
     * The <b>ctrl-c</b>, <b>ctrl-z</b> will be interpreted as standard
     * characters. An action can be associated with these characters with:
static int
     * cb(EditLine *editline, int c) {
{
 see editline documentation for details
}
if
     * (el_set(el, EL_ADDFN, &quot;ed-foobar&quot;, &quot;Help string about foobar&quot;, cb))
     * handle_error;
if (el_set(el, EL_BIND, &quot;^C&quot;, &quot;ed-break&quot;, NULL))
 handle_error;</pre>
<p>The <br/> * default behavior (without this flag) is to let the signal pass: ctrl-c will stop <br/> * program and ctrl-z will suspend it. <br/> */ <br/> <b> </b><i>EC_EDITLINE_DISABLE_SIGNALS</i>; <b></b> <b></b> /* <br/> * The default behavior creates a history with <br/> * <i>EC_EDITLINE_HISTORY_SIZE</i> entries. To change this value, use <i>ec_editline_set_history()</i>. <br/> */ <br/> <b> </b><i>EC_EDITLINE_DISABLE_HISTORY</i>; <b></b> <b></b> /* <br/> * The default behavior is to complete when <b>?</b> or <b>&lt;tab&gt;</b> is hit. <br/> * You can register your own callback with:</p>
<pre>if (el_set(el, EL_ADDFN,
     * &quot;ed-complete&quot;, &quot;Complete buffer&quot;, callback))
 handle_error;
if (el_set(el, EL_BIND,
     * &quot;^I&quot;, &quot;ed-complete&quot;, NULL))
 handle_error;</pre>
<p>The default used callback is <br/> * <i>ec_editline_complete()</i>. <br/> */ <br/> <b> </b><i>EC_EDITLINE_DISABLE_COMPLETION</i>; <b></b> <b></b> /* <br/> * Otherwise, the current signal handlers will be used. <br/> */ <br/> <b> </b><i>EC_EDITLINE_DEFAULT_SIGHANDLER</i>; }; <i></i> <br/>
</p> <h2>RETURN VALUE</h2>
<p>The allocated ec_editline structure, or NULL on error.</p> <h2>SEE ALSO</h2>
<p><i>ec_editline_get_el</i>(3), <i>ec_editline_set_prompt</i>(3), <i>ec_editline_complete</i>(3), <i>ec_editline_set_prompt_esc</i>(3), <i>ec_editline_parse</i>(3), <i>ec_editline_free</i>(3), <i>ec_editline_term_size</i>(3), <i>ec_editline_gets</i>(3), <i>ec_editline_interact</i>(3), <i>ec_editline_set_node</i>(3), <i>ec_editline_set_history</i>(3), <i>ec_editline_get_node</i>(3), <i>ec_editline_curline</i>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010-2026 Olivier Matz, Robin Jarry.</p>
