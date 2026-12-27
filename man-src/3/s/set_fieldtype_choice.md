---
title: "set_fieldtype_choice(3)"
name: "set_fieldtype_choice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_fieldtype_choice/"
description: "form_fieldtype – define validation-field types"
---

<p><b>form_fieldtype</b> - define validation-field types</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
FIELDTYPE *new_fieldtype(
    bool (* const field_check)(FIELD *, const void *),
    bool (* const char_check)(int, const void *));
int free_fieldtype(FIELDTYPE *fieldtype);
int set_fieldtype_arg(
    FIELDTYPE *fieldtype,
    void *(* const make_arg)(va_list *),
    void *(* const copy_arg)(const void *),
    void  (* const free_arg)(void *));
int set_fieldtype_choice(
    FIELDTYPE *fieldtype,
    bool (* const next_choice)(FIELD *, const void *),
    bool (* const prev_choice)(FIELD *, const void *));
FIELDTYPE *link_fieldtype(FIELDTYPE *type1,
                          FIELDTYPE *type2);</code></pre><h2>DESCRIPTION</h2> <h3>new_fieldtype</h3>
<p>The function <b>new_fieldtype</b> creates a new field type usable for data validation. Its parameters are function pointers:</p>
<dl> 
<dt><i>field_check</i></dt> 
<dd>This function checks the validity of an entered data string whenever the user attempts to leave a field. It has two arguments:</dd>
</dl> <ul> <li>The (FIELD *) argument is passed in so the validation predicate can see the field's buffer, sizes and other attributes.</li> <li>The second argument is an argument-block structure, about which more below.</li>
</ul> <dl> 
<dt><i>char_check</i></dt> 
<dd>This function validates input characters as they are entered. The form library passes it the character to be checked and a pointer to an argument-block structure.</dd>
</dl> <h3>free_fieldtype</h3>
<p>The <b>free_fieldtype</b> function frees the space allocated for a given validation type by <b>new_fieldtype</b>.</p> <h3>set_fieldtype_arg</h3>
<p>The function <b>set_fieldtype_arg</b> associates three storage-management functions with a field type:</p>
<dl> 
<dt><i>make_arg</i></dt> 
<dd>This function is automatically applied to the list of arguments you give <b>set_field_type</b> when attaching validation to a field. It stores the arguments in an allocated argument-block object which is used when validating input.</dd> 
<dt><i>copy_arg</i></dt> 
<dd>This function may be used by applications to copy argument-blocks.</dd> 
<dt><i>free_arg</i></dt> 
<dd>Frees an argument-block structure.</dd>
</dl>
<p>You must supply the <i>make_arg</i> function. The other two are optional: you may supply <i>NULL</i> for them. In this case, the form library assumes that <i>make_arg</i> does not allocate memory but simply loads the argument into a single scalar value.</p> <h3>set_fieldtype_choice</h3>
<p>The form driver requests <b>REQ_NEXT_CHOICE</b> and <b>REQ_PREV_CHOICE</b> assume that the possible values of a field form an ordered set, and provide the forms user with a way to move through the set.</p>
<p>The <b>set_fieldtype_choice</b> function allows forms programmers to define successor and predecessor functions for the field type. These functions take the field pointer and an argument-block structure as arguments.</p> <h3>link_fieldtype</h3>
<p>The function <b>link_fieldtype</b> creates a new field type from the two given types. They are connected by a logical “or”.</p> <h2>RETURN VALUE</h2>
<p>The pointer-valued routines return NULL on error. They set <b>errno</b> according to their success:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred, e.g., malloc failure.</dd>
</dl>
<p>The integer-valued routines return one of the following codes on error:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_CONNECTED</b></dt> 
<dd>The field is already connected to a form.</dd> 
<dt><b>E_CURRENT</b></dt> 
<dd>The field is the current field.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM), <b>field_validation</b>(3FORM)</p>
