---
title: "free_field(3)"
name: "free_field"
section: "3"
letter: "f"
url: "/docs/linux/man/3-free_field/"
description: "new_field, dup_field, link_field, free_field – create and destroy form fields"
---

<p><b>new_field</b>, <b>dup_field</b>, <b>link_field</b>, <b>free_field</b> - create and destroy form fields</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
FIELD *new_field(int height, int width,
                 int toprow, int leftcol,
                 int offscreen, int nbuffers);
FIELD *dup_field(FIELD *field, int toprow, int leftcol);
FIELD *link_field(FIELD *field, int toprow, int leftcol);
int free_field(FIELD *field);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>new_field</b> allocates a new field and initializes it from the parameters given: height, width, row of upper-left corner, column of upper-left corner, number off-screen rows, and number of additional working buffers.</p>
<p>The function <b>dup_field</b> duplicates a field at a new location. Most attributes (including current contents, size, validation type, buffer count, growth threshold, justification, foreground, background, pad character, options, and user pointer) are copied. Field status and the field page bit are not copied.</p>
<p>The function <b>link_field</b> acts like <b>dup_field</b>, but the new field shares buffers with its parent. Attribute data is separate.</p>
<p>The function <b>free_field</b> de-allocates storage associated with a field.</p> <h2>RETURN VALUE</h2>
<p>The functions <b>new_field</b>, <b>dup_field</b>, <b>link_field</b> return <i>NULL</i> on error. They set <b>errno</b> according to their success:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred, e.g., malloc failure.</dd>
</dl>
<p>The function <b>free_field</b> returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_CONNECTED</b></dt> 
<dd>field is connected.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p>
<p>It may be unwise to count on the set of attributes copied by <b>dup_field</b> being portable; the System V forms library documents are not very explicit about what gets copied and what does not.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
