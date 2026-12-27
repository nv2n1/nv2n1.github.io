---
title: "field_opts_off(3)"
name: "field_opts_off"
section: "3"
letter: "f"
url: "/docs/linux/man/3-field_opts_off/"
description: "set_field_opts, field_opts_on, field_opts_off, field_opts – set and get field options"
---

<p><b>set_field_opts</b>, <b>field_opts_on</b>, <b>field_opts_off</b>, <b>field_opts</b> - set and get field options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_field_opts(FIELD *field, Field_Options opts);
Field_Options field_opts(const FIELD *field);
int field_opts_on(FIELD *field, Field_Options opts);
int field_opts_off(FIELD *field, Field_Options opts);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_field_opts</b> sets all the given field's option bits (field option bits may be logically “or”-ed together).</p>
<p>The function <b>field_opts_on</b> turns on the given option bits, and leaves others alone.</p>
<p>The function <b>field_opts_off</b> turns off the given option bits, and leaves others alone.</p>
<p>The function <b>field_opts</b> returns the field's current option bits.</p>
<p>The following standard options are defined (all are on by default):</p>
<dl> 
<dt>O_ACTIVE</dt> 
<dd>The field is visited during processing. If this option is off, the field will not be reachable by navigation keys. Please notice that an invisible field appears to be inactive also.</dd> 
<dt>O_AUTOSKIP</dt> 
<dd>Skip to the next field when this one fills.</dd> 
<dt>O_BLANK</dt> 
<dd>The field is cleared whenever a character is entered at the first position.</dd> 
<dt>O_EDIT</dt> 
<dd>The field can be edited.</dd> 
<dt>O_NULLOK</dt> 
<dd>Allow a blank field.</dd> 
<dt>O_PASSOK</dt> 
<dd>Validate field only if modified by user.</dd> 
<dt>O_PUBLIC</dt> 
<dd>The field contents are displayed as data is entered.</dd> 
<dt>O_STATIC</dt> 
<dd>Field buffers are fixed to field's original size. Turn this option off to create a dynamic field.</dd> 
<dt>O_VISIBLE</dt> 
<dd>The field is displayed. If this option is off, display of the field is suppressed.</dd> 
<dt>O_WRAP</dt> 
<dd>Words that do not fit on a line are wrapped to the next line. Words are blank-separated.</dd>
</dl>
<p>These extension options are defined (extensions are off by default):</p>
<dl> 
<dt>O_DYNAMIC_JUSTIFY</dt> 
<dd>Permit dynamic fields to be justified, like static fields.</dd> 
<dt>O_NO_LEFT_STRIP</dt> 
<dd>Preserve leading whitespace in the field buffer, which is normally discarded.</dd> 
<dt>O_EDGE_INSERT_STAY</dt> 
<dd>When inserting into a field up to the boundary position, optionally delay the scrolling, so that the last inserted character remains visible, but advance the cursor to reflect the insertion. This allows the form library to display the inserted character in one-character fields as well as allowing the library to maintain consistent state.</dd> 
<dt>O_INPUT_FIELD</dt> 
<dd>The <b>set_max_field</b> function checks for this extension, which allows a dynamic field to shrink if the new limit is smaller than the current field size.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Except for <b>field_opts</b>, each routine returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_CURRENT</b></dt> 
<dd>The field is the current field.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM), <b>field_just</b>(3FORM)</p>
