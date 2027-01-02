---
title: "tbl(3)"
name: "tbl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tbl/"
description: "tbl_alloc, tbl_read, tbl_restart, tbl_span, tbl_end, tbl_free – roff table parser library for mandoc"
---

<p><code>tbl_alloc</code>, <code>tbl_read</code>, <code>tbl_restart</code>, <code>tbl_span</code>, <code>tbl_end</code>, <code>tbl_free</code> – roff table parser library for mandoc</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/types.h&gt;
#include &lt;tbl.h&gt;
#include &lt;tbl_parse.h&gt;
struct tbl_node *
tbl_alloc(int pos, int line);
void
tbl_read(struct tbl_node *tbl, int ln, const char *p, int offs);
void
tbl_restart(int line, int pos, struct tbl_node *tbl);
const struct tbl_span *
tbl_span(struct tbl_node *tbl);
void
tbl_end(struct tbl_node **tblp);
void
tbl_free(struct tbl_node *tbl);</code></pre><h2>DESCRIPTION</h2>
<p>This library is tightly integrated into the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) utility and not designed for stand-alone use. The present manual is intended as a reference for developers working on <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1).</p> <h3>Data structures</h3>
<p>Unless otherwise noted, all of the following data structures are declared in <code>&lt;tbl.h&gt;</code> and are deleted in <code>tbl_free</code>().</p>
<dl> 
<dt><var>struct tbl_node</var></dt> 
<dd>This structure describes a complete table. It is declared in <code>&lt;tbl_int.h&gt;</code>, created in <code>tbl_alloc</code>(), and stored in the members <var>first_tbl</var>, <var>last_tbl</var>, and <var>tbl</var> of <var>struct roff</var> [roff.c]. <p>The <var>first_span</var>, <var>current_span</var>, <var>last_span</var>, and <var>next</var> members may be <code>NULL</code>. The <var>first_row</var> and <var>last_row</var> members may be <code>NULL</code>, but if there is a span, the function <code>tbl_layout</code>() guarantees that these pointers are not <code>NULL</code>.</p> </dd> 
<dt><var>struct tbl_opts</var></dt> 
<dd>This structure describes the options of one table. It is used as a substructure of <var>struct tbl_node</var> and thus created and deleted together with it. It is filled in <code>tbl_options</code>().</dd> 
<dt><var>struct tbl_row</var></dt> 
<dd>This structure describes one layout line in a table by maintaining a list of all the cells in that line. It is allocated and filled in <code>row</code>() [tbl_layout.c] and referenced from the <var>layout</var> member of <var>struct tbl_node</var>. <p>The <var>next</var> member may be <code>NULL</code>. The function <code>tbl_layout</code>() guarantees that the <var>first</var> and <var>last</var> members are not NULL.</p> </dd> 
<dt><var>struct tbl_cell</var></dt> 
<dd>This structure describes one layout cell in a table, in particular its alignment, membership in spans, and usage for lines. It is allocated and filled in <code>cell_alloc</code>() [tbl_layout.c] and referenced from the <var>first</var> and <var>last</var> members of <var>struct tbl_row</var>. <p>The <var>next</var> member may be <code>NULL</code>.</p> </dd> 
<dt><var>struct tbl_span</var></dt> 
<dd>This structure describes one data line in a table by maintaining a list of all data cells in that line or by specifying that it is a horizontal line. It is allocated and filled in <code>newspan</code>() [tbl_data.c] which is called from <code>tbl_data</code>() and referenced from the <var>first_span</var>, <var>current_span</var>, and <var>last_span</var> members of <var>struct tbl_node</var>, and from the <var>span</var> members of <var>struct man_node</var> and <var>struct mdoc_node</var> from <code>&lt;man.h&gt;</code> and <code>&lt;mdoc.h&gt;</code>. <p>The <var>first</var>, <var>last</var>, <var>prev</var>, and <var>next</var> members may be <code>NULL</code>. The function <code>newspan</code>() [tbl_data.c] guarantees that the <var>opts</var> and <var>layout</var> members are not <code>NULL</code>.</p> </dd> 
<dt><var>struct tbl_dat</var></dt> 
<dd>This structure describes one data cell in a table by specifying whether it contains a line or data, whether it spans additional layout cells, and by storing the data. It is allocated and filled in <code>tbl_data</code>() and referenced from the <var>first</var> and <var>last</var> members of <var>struct tbl_span</var>. <p>The <var>string</var> and <var>next</var> members may be <code>NULL</code>. The function <code>getdata</code>() guarantees that the <var>layout</var> member is not <code>NULL</code>.</p> </dd>
</dl> <h3>Interface functions</h3>
<p>The following functions are implemented in tbl.c, and all callers are in roff.c.</p>
<dl> 
<dt><code>tbl_alloc</code>()</dt> 
<dd>Allocates, initializes, and returns a new <var>struct tbl_node</var>. Called from <code>roff_TS</code>().</dd> 
<dt><code>tbl_read</code>()</dt> 
<dd>Dispatches to <code>tbl_option</code>(), <code>tbl_layout</code>(), <code>tbl_cdata</code>(), and <code>tbl_data</code>(), see below. Called from <code>roff_parseln</code>().</dd> 
<dt><code>tbl_restart</code>()</dt> 
<dd>Resets the <var>part</var> member of <var>struct tbl_node</var> to <code>TBL_PART_LAYOUT</code>. Called from <code>roff_T_</code>().</dd> 
<dt><code>tbl_span</code>()</dt> 
<dd>On the first call, return the first <var>struct tbl_span</var>; for later calls, return the next one or <code>NULL</code>. Called from <code>roff_span</code>().</dd> 
<dt><code>tbl_end</code>()</dt> 
<dd>Flags the last span as <code>TBL_SPAN_LAST</code> and clears the pointer passed as an argment. Called from <code>roff_TE</code>() and <code>roff_endparse</code>().</dd> 
<dt><code>tbl_free</code>()</dt> 
<dd>Frees the specified <var>struct tbl_node</var> and all the tbl_row, tbl_cell, tbl_span, and tbl_dat structures referenced from it. Called from <code>roff_free</code>() and <code>roff_reset</code>().</dd>
</dl> <h3>Private functions</h3>
<p>The following functions are declared in <code>&lt;tbl_int.h&gt;</code>.</p>
<dl> 
<dt><var>int</var> <code>tbl_options</code>(<var>struct tbl_node *tbl</var>, <var>int ln</var>, <var>const char *p</var>)</dt> 
<dd>Parses the options line into <var>struct tbl_opts</var>. Implemented in tbl_opts.c, called from <code>tbl_read</code>().</dd> 
<dt><var>int</var> <code>tbl_layout</code>(<var>struct tbl_node *tbl</var>, <var>int ln</var>, <var>const char *p</var>)</dt> 
<dd>Allocates and fills one <var>struct tbl_row</var> for each layout line and one <var>struct tbl_cell</var> for each layout cell. Implemented in tbl_layout.c, called from <code>tbl_read</code>().</dd> 
<dt><var>int</var> <code>tbl_data</code>(<var>struct tbl_node *tbl</var>, <var>int ln</var>, <var>const char *p</var>)</dt> 
<dd>Allocates one <var>struct tbl_span</var> for each data line and calls <code>getdata</code>() for each data cell. Implemented in tbl_data.c, called from <code>tbl_read</code>().</dd> 
<dt><var>int</var> <code>tbl_cdata</code>(<var>struct tbl_node *tbl</var>, <var>int ln</var>, <var>const char *p</var>)</dt> 
<dd>Continues parsing a data line: When finding ‘T}’, switches back to <code>TBL_PART_DATA</code> mode and calls <code>getdata</code>() if there are more data cells on the line. Otherwise, appends the data to the current data cell. Implemented in tbl_data.c, called from <code>tbl_read</code>().</dd> 
<dt><var>int</var> <code>getdata</code>(<var>struct tbl_node *tbl</var>, <var>struct tbl_span *dp</var>, <var>int ln</var>, <var>const char *p</var>, <var>int *pos</var>);</dt> 
<dd>Parses one data cell into one <var>struct tbl_dat</var>. Implemented in tbl_data.c, called from <code>tbl_data</code>() and <code>tbl_cdata</code>().</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), mandoc(3), tbl(7)</p> <h2>AUTHORS</h2>
<p>The <code>tbl</code> library was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; with contributions from Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p>
