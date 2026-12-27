---
title: "form(3)"
name: "form"
section: "3"
letter: "f"
url: "/docs/linux/man/3-form/"
description: "form – present user-fillable forms in curses windows"
---

<p><b>form</b> - present user-fillable forms in <i>curses</i> windows</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>form</b> library provides terminal-independent facilities for composing form screens on character-cell terminals. The library includes: field routines, which create and modify form fields; and form routines, which group fields into forms, display forms on the screen, and handle interaction with the user.</p>
<p>The <b>form</b> library uses the <b>curses</b> libraries. To use the <b>form</b> library, link with the options <b>-lform -lcurses</b>.</p>
<p>Your program should set up the locale, e.g.,</p>
<p> <br/> <b>setlocale(LC_ALL, &quot;&quot;);</b></p>
<p>so that input/output processing will work.</p>
<p>A curses initialization routine such as <b>initscr</b> must be called before using any of these functions.</p> <h3>Current Default Values for Field Attributes</h3>
<p>The <b>form</b> library maintains a default value for field attributes. You can get or set this default by calling the appropriate <b>set_</b> or retrieval routine with a <i>NULL</i> field pointer. Changing this default with a <b>set_</b> function affects future field creations, but does not change the rendering of fields already created.</p> <h3>Routine Name Index</h3>
<p>The following table lists each <b>form</b> routine and the name of the manual page on which it is described. Routines flagged with “*” are <i>ncurses</i>-specific, not present in SVr4.</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>curses</b> Routine Name</td> <td>Manual Page Name</td> </tr> <tr> <td>current_field</td> <td><b>page</b>(3FORM)</td> </tr> <tr> <td>data_ahead</td> <td><b>data</b>(3FORM)</td> </tr> <tr> <td>data_behind</td> <td><b>data</b>(3FORM)</td> </tr> <tr> <td>dup_field</td> <td><b>field_new</b>(3FORM)</td> </tr> <tr> <td>dynamic_field_info</td> <td><b>field_info</b>(3FORM)</td> </tr> <tr> <td>field_arg</td> <td><b>field_validation</b>(3FORM)</td> </tr> <tr> <td>field_back</td> <td><b>field_attributes</b>(3FORM)</td> </tr> <tr> <td>field_buffer</td> <td><b>field_buffer</b>(3FORM)</td> </tr> <tr> <td>field_count</td> <td><b>field</b>(3FORM)</td> </tr> <tr> <td>field_fore</td> <td><b>field_attributes</b>(3FORM)</td> </tr> <tr> <td>field_index</td> <td><b>page</b>(3FORM)</td> </tr> <tr> <td>field_info</td> <td><b>field_info</b>(3FORM)</td> </tr> <tr> <td>field_init</td> <td><b>hook</b>(3FORM)</td> </tr> <tr> <td>field_just</td> <td><b>field_just</b>(3FORM)</td> </tr> <tr> <td>field_opts</td> <td><b>field_opts</b>(3FORM)</td> </tr> <tr> <td>field_opts_off</td> <td><b>field_opts</b>(3FORM)</td> </tr> <tr> <td>field_opts_on</td> <td><b>field_opts</b>(3FORM)</td> </tr> <tr> <td>field_pad</td> <td><b>field_attributes</b>(3FORM)</td> </tr> <tr> <td>field_status</td> <td><b>field_buffer</b>(3FORM)</td> </tr> <tr> <td>field_term</td> <td><b>hook</b>(3FORM)</td> </tr> <tr> <td>field_type</td> <td><b>field_validation</b>(3FORM)</td> </tr> <tr> <td>field_userptr</td> <td><b>field_userptr</b>(3FORM)</td> </tr> <tr> <td>form_driver</td> <td><b>driver</b>(3FORM)</td> </tr> <tr> <td>form_driver_w</td> <td><b>driver</b>(3FORM)*</td> </tr> <tr> <td>form_fields</td> <td><b>field</b>(3FORM)</td> </tr> <tr> <td>form_init</td> <td><b>hook</b>(3FORM)</td> </tr> <tr> <td>form_opts</td> <td><b>opts</b>(3FORM)</td> </tr> <tr> <td>form_opts_off</td> <td><b>opts</b>(3FORM)</td> </tr> <tr> <td>form_opts_on</td> <td><b>opts</b>(3FORM)</td> </tr> <tr> <td>form_page</td> <td><b>page</b>(3FORM)</td> </tr> <tr> <td>form_request_by_name</td> <td><b>requestname</b>(3FORM)*</td> </tr> <tr> <td>form_request_name</td> <td><b>requestname</b>(3FORM)*</td> </tr> <tr> <td>form_sub</td> <td><b>win</b>(3FORM)</td> </tr> <tr> <td>form_term</td> <td><b>hook</b>(3FORM)</td> </tr> <tr> <td>form_userptr</td> <td><b>userptr</b>(3FORM)</td> </tr> <tr> <td>form_win</td> <td><b>win</b>(3FORM)</td> </tr> <tr> <td>free_field</td> <td><b>field_new</b>(3FORM)</td> </tr> <tr> <td>free_fieldtype</td> <td><b>fieldtype</b>(3FORM)</td> </tr> <tr> <td>free_form</td> <td><b>new</b>(3FORM)</td> </tr> <tr> <td>link_field</td> <td><b>field_new</b>(3FORM)</td> </tr> <tr> <td>link_fieldtype</td> <td><b>fieldtype</b>(3FORM)</td> </tr> <tr> <td>move_field</td> <td><b>field</b>(3FORM)</td> </tr> <tr> <td>new_field</td> <td><b>field_new</b>(3FORM)</td> </tr> <tr> <td>new_fieldtype</td> <td><b>fieldtype</b>(3FORM)</td> </tr> <tr> <td>new_form</td> <td><b>new</b>(3FORM)</td> </tr> <tr> <td>new_page</td> <td><b>new_page</b>(3FORM)</td> </tr> <tr> <td>pos_form_cursor</td> <td><b>cursor</b>(3FORM)</td> </tr> <tr> <td>post_form</td> <td><b>post</b>(3FORM)</td> </tr> <tr> <td>scale_form</td> <td><b>win</b>(3FORM)</td> </tr> <tr> <td>set_current_field</td> <td><b>page</b>(3FORM)</td> </tr> <tr> <td>set_field_back</td> <td><b>field_attributes</b>(3FORM)</td> </tr> <tr> <td>set_field_buffer</td> <td><b>field_buffer</b>(3FORM)</td> </tr> <tr> <td>set_field_fore</td> <td><b>field_attributes</b>(3FORM)</td> </tr> <tr> <td>set_field_init</td> <td><b>hook</b>(3FORM)</td> </tr> <tr> <td>set_field_just</td> <td><b>field_just</b>(3FORM)</td> </tr> <tr> <td>set_field_opts</td> <td><b>field_opts</b>(3FORM)</td> </tr> <tr> <td>set_field_pad</td> <td><b>field_attributes</b>(3FORM)</td> </tr> <tr> <td>set_field_status</td> <td><b>field_buffer</b>(3FORM)</td> </tr> <tr> <td>set_field_term</td> <td><b>hook</b>(3FORM)</td> </tr> <tr> <td>set_field_type</td> <td><b>field_validation</b>(3FORM)</td> </tr> <tr> <td>set_field_userptr</td> <td><b>field_userptr</b>(3FORM)</td> </tr> <tr> <td>set_fieldtype_arg</td> <td><b>fieldtype</b>(3FORM)</td> </tr> <tr> <td>set_fieldtype_choice</td> <td><b>fieldtype</b>(3FORM)</td> </tr> <tr> <td>set_form_fields</td> <td><b>field</b>(3FORM)</td> </tr> <tr> <td>set_form_init</td> <td><b>hook</b>(3FORM)</td> </tr> <tr> <td>set_form_opts</td> <td><b>field_opts</b>(3FORM)</td> </tr> <tr> <td>set_form_page</td> <td><b>page</b>(3FORM)</td> </tr> <tr> <td>set_form_sub</td> <td><b>win</b>(3FORM)</td> </tr> <tr> <td>set_form_term</td> <td><b>hook</b>(3FORM)</td> </tr> <tr> <td>set_form_userptr</td> <td><b>userptr</b>(3FORM)</td> </tr> <tr> <td>set_form_win</td> <td><b>win</b>(3FORM)</td> </tr> <tr> <td>set_max_field</td> <td><b>field_buffer</b>(3FORM)</td> </tr> <tr> <td>set_new_page</td> <td><b>new_page</b>(3FORM)</td> </tr> <tr> <td>unfocus_current_field</td> <td><b>page</b>(3FORM)*</td> </tr> <tr> <td>unpost_form</td> <td><b>post</b>(3FORM)</td> </tr>
</table> <h2>RETURN VALUE</h2>
<p>Routines that return pointers return <i>NULL</i> on error, and set <b>errno</b> to the corresponding error-code returned by functions returning an integer. Routines that return an integer return one of the following error codes:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_CONNECTED</b></dt> 
<dd>The field is already connected to a form.</dd> 
<dt><b>E_INVALID_FIELD</b></dt> 
<dd>Contents of a field are not valid.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No fields are connected to the form.</dd> 
<dt><b>E_NOT_POSTED</b></dt> 
<dd>The form has not been posted.</dd> 
<dt><b>E_NO_ROOM</b></dt> 
<dd>Form is too large for its window.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The form is already posted.</dd> 
<dt><b>E_REQUEST_DENIED</b></dt> 
<dd>The form driver could not process the request.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_UNKNOWN_COMMAND</b></dt> 
<dd>The form driver code saw an unknown request code.</dd>
</dl> <h2>NOTES</h2>
<p>The header file <i>form.h</i> itself includes <i>curses.h</i>.</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p>
<p>A form facility was documented in SVr4.2's <i>Character User Interface Programming</i> document.</p>
<p>It is not part of X/Open Curses.</p>
<p>Aside from <i>ncurses</i>, there are few implementations:</p>
<ul> <li>systems based on SVr4 source code, e.g., Solaris.</li> <li>NetBSD curses.</li>
</ul>
<p>A few functions in this implementation are extensions added for <i>ncurses</i>, but not provided by other implementations, e.g., <b>form_driver_w</b>, <b>unfocus_current_field</b>.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for <i>ncurses</i> by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES) and related pages whose names begin “form_” for detailed descriptions of the entry points.</p>
