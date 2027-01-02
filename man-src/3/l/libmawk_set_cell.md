---
title: "libmawk_set_cell(3)"
name: "libmawk_set_cell"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libmawk_set_cell/"
description: "libmawk_set_cell – set the value of a mawk cell."
---

<p>libmawk_set_cell – set the value of a mawk cell.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libmawk.h&gt;
CELL *libmawk_set_cell(mawk_state_t *m, CELL *cell, const charargtype,...);
CELL *libmawk_set_cellp(mawk_state_t *m, CELL *cell, const charargtype, void *argp);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>libmawk_set_cell</b>() function modifies the value of a mawk cell (variable). Argumetn argtype is a format character that describes the type of the payload (accessed trough vararg).</p>
<p>The <b>libmawk_set_cellp</b>() function performs the same action but accepts a generic pointer to the payload.</p>
<p><b>Format character</b> is one of the followings: <br/>
</p>
<dl> 
<dt> <br/> 'd' for int payload</dt> 
 
<dt> <br/> 'f' for double payload</dt> 
 
<dt> <br/> 's' for (zero terminated) char * payload.</dt> 
<dd><p>Argument m is a libmawk context previously returned by libmawk_initialize() or libmawk_initialize_stage3().</p>  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>A pointer to the cell modified.</p> <h2>SEE ALSO</h2>
<p><b>libmawk_initialize_stage</b>(3libmawk), <b>libmawk_initialize</b>(3libmawk), <b>libmawk_get_var</b>(3libmawk).</p>
