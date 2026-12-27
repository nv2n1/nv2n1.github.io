---
title: "form_field_buffer(3)"
name: "form_field_buffer"
section: "3"
letter: "f"
url: "/docs/linux/man/3-form_field_buffer/"
description: "form_field_buffer – field buffer control"
---

<p><b>form_field_buffer</b> - field buffer control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_field_buffer(FIELD *field, int buf, const char *value);
char *field_buffer(const FIELD *field, int buffer);
int set_field_status(FIELD *field, bool status);
bool field_status(const FIELD *field);
int set_max_field(FIELD *field, int max);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_field_buffer</b> sets the numbered buffer of the given field to contain a given string:</p> <ul> <li>Buffer 0 is the displayed value of the field.</li> <li>Other numbered buffers may be allocated by applications through the <b>nbuf</b> argument of (see <b>field_new</b>(3FORM)) but are not manipulated by the forms library.</li>
</ul> <p>The function <b>field_buffer</b> returns a pointer to the contents of the given numbered buffer:</p> <ul> <li>The buffer contents always have the same length, and are padded with trailing spaces as needed to ensure this length is the same.</li> <li>The buffer may contain leading spaces, depending on how it was set.</li> <li>The buffer contents are set with <b>set_field_buffer</b>, or as a side effect of any editing operations on the corresponding field.</li> <li>Editing operations are based on the <i>window</i> which displays the field, rather than a <i>string</i>. The window contains only printable characters, and is filled with blanks. If you want the raw data, you must write your own routine that copies the value out of the buffer and removes the leading and trailing spaces.</li> <li>Because editing operations change the content of the buffer to correspond to the window, you should not rely on using buffers for long-term storage of form data.</li>
</ul> <p>The function <b>set_field_status</b> sets the associated status flag of <i>field</i>; <b>field_status</b> gets the current value. The status flag is set to a nonzero value whenever the field changes.</p>
<p>The function <b>set_max_field</b> sets the maximum size for a dynamic field. An argument of 0 turns off any maximum size threshold for that field.</p> <h2>RETURN VALUE</h2>
<p>The <b>field_buffer</b> function returns <i>NULL</i> on error. It sets <b>errno</b> according to their success:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd>
</dl>
<p>The <b>field_status</b> function returns <b>TRUE</b> or <b>FALSE</b>.</p>
<p>The remaining routines return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd>
</dl> <h2>NOTES</h2>
<p>When configured for wide characters, <b>field_buffer</b> returns a pointer to temporary storage (allocated and freed by the library). The application should not attempt to modify the data. It will be freed on the next call to <b>field_buffer</b> to return the same buffer.</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p>
<p>The <b>set_max_field</b> function checks for an <i>ncurses</i> extension <b>O_INPUT_FIELD</b> which allows a dynamic field to shrink if the new limit is smaller than the current field size.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES) and related pages whose names begin “form_” for detailed descriptions of the entry points.</p>
