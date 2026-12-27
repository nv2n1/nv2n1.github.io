---
title: "form_driver_w(3)"
name: "form_driver_w"
section: "3"
letter: "f"
url: "/docs/linux/man/3-form_driver_w/"
description: "form_driver, form_driver_w – command-processing loop of the form system"
---

<p><b>form_driver</b>, <b>form_driver_w</b> - command-processing loop of the form system</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int form_driver(FORM *form, int c);
int form_driver_w(FORM *form, int c, wchar_t wc);</code></pre><h2>DESCRIPTION</h2> <h3>form_driver</h3>
<p>Once a form has been posted (displayed), you should funnel input events to it through <b>form_driver</b>. This routine has three major input cases:</p>
<ul> <li>The input is a form navigation request. Navigation request codes are constants defined in <i>form.h</i>, which are distinct from the key- and character codes returned by <b>wgetch</b>(3NCURSES).</li> <li>The input is a printable character. Printable characters (which must be positive, less than 256) are checked according to the program's locale settings.</li> <li>The input is the KEY_MOUSE special key associated with an mouse event.</li>
</ul> <h3>form_driver_w</h3>
<p>This extension simplifies the use of the forms library using wide characters. The input is either a key code (a request) or a wide character returned by <b>get_wch</b>(3NCURSES). The type must be passed as well, to enable the library to determine whether the parameter is a wide character or a request.</p> <h3>Form Driver Requests</h3>
<p>The form driver requests are as follows:</p>

<table> <tr style="border-bottom-style: solid;"> <td><b>Name</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>REQ_BEG_FIELD</b></td> <td>Move to beginning of field.</td> </tr> <tr> <td><b>REQ_BEG_LINE</b></td> <td>Move to beginning of the line.</td> </tr> <tr> <td><b>REQ_CLR_EOF</b></td> <td>Clear to end of field from cursor.</td> </tr> <tr> <td><b>REQ_CLR_EOL</b></td> <td>Clear to end of line from cursor.</td> </tr> <tr> <td><b>REQ_CLR_FIELD</b></td> <td>Clear the entire field.</td> </tr> <tr> <td><b>REQ_DEL_CHAR</b></td> <td>Delete character at the cursor.</td> </tr> <tr> <td><b>REQ_DEL_LINE</b></td> <td>Delete line at the cursor.</td> </tr> <tr> <td><b>REQ_DEL_PREV</b></td> <td>Delete character before the cursor.</td> </tr> <tr> <td><b>REQ_DEL_WORD</b></td> <td>Delete blank-delimited word at cursor.</td> </tr> <tr> <td><b>REQ_DOWN_CHAR</b></td> <td>Move down in field.</td> </tr> <tr> <td><b>REQ_DOWN_FIELD</b></td> <td>Move down to a field.</td> </tr> <tr> <td><b>REQ_END_FIELD</b></td> <td>Move to the end of field.</td> </tr> <tr> <td><b>REQ_END_LINE</b></td> <td>Move to the end of the line.</td> </tr> <tr> <td><b>REQ_FIRST_FIELD</b></td> <td>Move to the first field.</td> </tr> <tr> <td><b>REQ_FIRST_PAGE</b></td> <td>Move to the first page.</td> </tr> <tr> <td><b>REQ_INS_CHAR</b></td> <td>Insert a blank at the cursor.</td> </tr> <tr> <td><b>REQ_INS_LINE</b></td> <td>Insert a blank line at the cursor.</td> </tr> <tr> <td><b>REQ_INS_MODE</b></td> <td>Enter insert mode.</td> </tr> <tr> <td><b>REQ_LAST_FIELD</b></td> <td>Move to the last field.</td> </tr> <tr> <td><b>REQ_LAST_PAGE</b></td> <td>Move to the last field.</td> </tr> <tr> <td><b>REQ_LEFT_CHAR</b></td> <td>Move left in field.</td> </tr> <tr> <td><b>REQ_LEFT_FIELD</b></td> <td>Move left to a field.</td> </tr> <tr> <td><b>REQ_NEW_LINE</b></td> <td>Insert or overlay a new line.</td> </tr> <tr> <td><b>REQ_NEXT_CHAR</b></td> <td>Move to the next char.</td> </tr> <tr> <td><b>REQ_NEXT_CHOICE</b></td> <td>Display next field choice.</td> </tr> <tr> <td><b>REQ_NEXT_FIELD</b></td> <td>Move to the next field.</td> </tr> <tr> <td><b>REQ_NEXT_LINE</b></td> <td>Move to the next line.</td> </tr> <tr> <td><b>REQ_NEXT_PAGE</b></td> <td>Move to the next page.</td> </tr> <tr> <td><b>REQ_NEXT_PAGE</b></td> <td>Move to the next page.</td> </tr> <tr> <td><b>REQ_NEXT_WORD</b></td> <td>Move to the next word.</td> </tr> <tr> <td><b>REQ_OVL_MODE</b></td> <td>Enter overlay mode.</td> </tr> <tr> <td><b>REQ_PREV_CHAR</b></td> <td>Move to the previous char.</td> </tr> <tr> <td><b>REQ_PREV_CHOICE</b></td> <td>Display previous field choice.</td> </tr> <tr> <td><b>REQ_PREV_FIELD</b></td> <td>Move to the previous field.</td> </tr> <tr> <td><b>REQ_PREV_LINE</b></td> <td>Move to the previous line.</td> </tr> <tr> <td><b>REQ_PREV_PAGE</b></td> <td>Move to the previous page.</td> </tr> <tr> <td><b>REQ_PREV_WORD</b></td> <td>Move to the previous word.</td> </tr> <tr> <td><b>REQ_RIGHT_CHAR</b></td> <td>Move right in field.</td> </tr> <tr> <td><b>REQ_RIGHT_FIELD</b></td> <td>Move right to a field.</td> </tr> <tr> <td><b>REQ_SCR_BCHAR</b></td> <td>Scroll field backward 1 character.</td> </tr> <tr> <td><b>REQ_SCR_BHPAGE</b></td> <td>Scroll field backward ½ page.</td> </tr> <tr> <td><b>REQ_SCR_BLINE</b></td> <td>Scroll field backward 1 line.</td> </tr> <tr> <td><b>REQ_SCR_BPAGE</b></td> <td>Scroll field backward 1 page.</td> </tr> <tr> <td><b>REQ_SCR_FCHAR</b></td> <td>Scroll field forward 1 character.</td> </tr> <tr> <td><b>REQ_SCR_FHPAGE</b></td> <td>Scroll field forward ½ page.</td> </tr> <tr> <td><b>REQ_SCR_FLINE</b></td> <td>Scroll field forward 1 line.</td> </tr> <tr> <td><b>REQ_SCR_FPAGE</b></td> <td>Scroll field forward 1 page.</td> </tr> <tr> <td><b>REQ_SCR_HBHALF</b></td> <td>Horizontal scroll field backward ½ line.</td> </tr> <tr> <td><b>REQ_SCR_HBLINE</b></td> <td>Horizontal scroll field backward 1 line.</td> </tr> <tr> <td><b>REQ_SCR_HFHALF</b></td> <td>Horizontal scroll field forward ½ line.</td> </tr> <tr> <td><b>REQ_SCR_HFLINE</b></td> <td>Horizontal scroll field forward 1 line.</td> </tr> <tr> <td><b>REQ_SFIRST_FIELD</b></td> <td>Move to the sorted first field.</td> </tr> <tr> <td><b>REQ_SLAST_FIELD</b></td> <td>Move to the sorted last field.</td> </tr> <tr> <td><b>REQ_SNEXT_FIELD</b></td> <td>Move to the sorted next field.</td> </tr> <tr> <td><b>REQ_SPREV_FIELD</b></td> <td>Move to the sorted previous field.</td> </tr> <tr> <td><b>REQ_UP_CHAR</b></td> <td>Move up in field.</td> </tr> <tr> <td><b>REQ_UP_FIELD</b></td> <td>Move up to a field.</td> </tr> <tr> <td><b>REQ_VALIDATION</b></td> <td>Validate field.</td> </tr>
</table>
<p>If the second argument is a printable character, the driver places it in the current position in the current field. If it is one of the forms requests listed above, that request is executed.</p> <h3>Field Validation</h3>
<p>The form library makes updates to the window associated with form fields rather than directly to the field buffers.</p>
<p>The form driver provides low-level control over updates to the form fields. The form driver also provides for validating modified fields to ensure that the contents meet whatever constraints an application may attach using <b>set_field_type</b>.</p>
<p>You can validate a field without making any changes to it using <b>REQ_VALIDATION</b>. The form driver also validates a field in these cases:</p>
<ul> <li>a call to <b>set_current_field</b> attempts to move to a different field.</li> <li>a call to <b>set_current_page</b> attempts to move to a different page of the form.</li> <li>a request attempts to move to a different field.</li> <li>a request attempts to move to a different page of the form.</li>
</ul>
<p>In each case, the move fails if the field is invalid.</p>
<p>If the modified field is valid, the form driver copies the modified data from the window associated with the field to the field buffer.</p> <h3>Mouse Handling</h3>
<p>If the second argument is the KEY_MOUSE special key, the associated mouse event is translated into one of the above pre-defined requests. Currently only clicks in the user window (e.g., inside the form display area or the decoration window) are handled.</p>
<p>If you click above the display region of the form:</p> <dl> 
<dt>a REQ_PREV_FIELD is generated for a single click,</dt> 
 
<dt>a REQ_PREV_PAGE is generated for a double-click and</dt> 
 
<dt>a REQ_FIRST_FIELD is generated for a triple-click.</dt> 

</dl> <p>If you click below the display region of the form:</p> <dl> 
<dt>a REQ_NEXT_FIELD is generated for a single click,</dt> 
 
<dt>a REQ_NEXT_PAGE is generated for a double-click and</dt> 
 
<dt>a REQ_LAST_FIELD is generated for a triple-click.</dt> 

</dl> <p>If you click at an field inside the display area of the form:</p> <ul> <li>the form cursor is positioned to that field.</li> <li>If you double-click a field, the form cursor is positioned to that field and <b>E_UNKNOWN_COMMAND</b> is returned. This return value makes sense, because a double click usually means that an field-specific action should be returned. It is exactly the purpose of this return value to signal that an application specific command should be executed.</li> <li>If a translation into a request was done, <b>form_driver</b> returns the result of this request.</li>
</ul> <p>If you clicked outside the user window or the mouse event could not be translated into a form request an <b>E_REQUEST_DENIED</b> is returned.</p> <h3>Application-defined Commands</h3>
<p>If the second argument is neither printable nor one of the above pre-defined form requests, the driver assumes it is an application-specific command and returns <b>E_UNKNOWN_COMMAND</b>. Application-defined commands should be defined relative to <b>MAX_COMMAND</b>, the maximum value of these pre-defined requests.</p> <h2>RETURN VALUE</h2>
<p><b>form_driver</b> returns one of the following error codes:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_NOT_POSTED</b></dt> 
<dd>The form has not been posted.</dd> 
<dt><b>E_INVALID_FIELD</b></dt> 
<dd>Contents of field is invalid.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No fields are connected to the form.</dd> 
<dt><b>E_REQUEST_DENIED</b></dt> 
<dd>The form driver could not process the request.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_UNKNOWN_COMMAND</b></dt> 
<dd>The form driver code saw an unknown request code.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM), <b>fieldtype</b>(3FORM), <b>field_buffer</b>(3FORM), <b>field_validation</b>(3FORM), <b>form_variables</b>(3FORM), <b>getch</b>(3NCURSES)</p>
