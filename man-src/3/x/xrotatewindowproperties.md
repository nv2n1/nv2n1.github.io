---
title: "xrotatewindowproperties(3)"
name: "xrotatewindowproperties"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrotatewindowproperties/"
description: "XGetWindowProperty, XListProperties, XChangeProperty, XRotateWindowProperties, XDeleteProperty – obtain and change window properties"
---

<p>XGetWindowProperty, XListProperties, XChangeProperty, XRotateWindowProperties, XDeleteProperty – obtain and change window properties</p> <h2>SYNTAX</h2>
<p>int XGetWindowProperty(Display *<i>display</i>, Window <i>w</i>, Atom <i>property</i>, long <i>long_offset</i>, long <i>long_length</i>, Bool <i>delete</i>, Atom <i>req_type</i>, Atom *<i>actual_type_return</i>, int *<i>actual_format_return</i>, unsigned long *<i>nitems_return</i>, unsigned long *<i>bytes_after_return</i>, unsigned char **<i>prop_return</i>);</p>
<p>Atom *XListProperties(Display *<i>display</i>, Window <i>w</i>, int *<i>num_prop_return</i>);</p>
<p>int XChangeProperty(Display *<i>display</i>, Window <i>w</i>, Atom <i>property</i>, Atom <i>type</i>, int <i>format</i>, int <i>mode</i>, _Xconst unsigned char *<i>data</i>, int <i>nelements</i>);</p>
<p>int XRotateWindowProperties(Display *<i>display</i>, Window <i>w</i>, Atom <i>properties</i>[], int <i>num_prop</i>, int <i>npositions</i>);</p>
<p>int XDeleteProperty(Display *<i>display</i>, Window <i>w</i>, Atom <i>property</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>actual_format_return</i></dt> 
<dd>Returns the actual format of the property.</dd> 
<dt><i>actual_type_return</i></dt> 
<dd>Returns the atom identifier that defines the actual type of the property.</dd> 
<dt><i>bytes_after_return</i></dt> 
<dd>Returns the number of bytes remaining to be read in the property if a partial read was performed.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the property data.</dd> 
<dt><i>delete</i></dt> 
<dd>Specifies a Boolean value that determines whether the property is deleted.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>format</i></dt> 
<dd>Specifies whether the data should be viewed as a list of 8-bit, 16-bit, or 32-bit quantities. Possible values are 8, 16, and 32. This information allows the X server to correctly perform byte-swap operations as necessary. If the format is 16-bit or 32-bit, you must explicitly cast your data pointer to an (unsigned char *) in the call to <b>XChangeProperty</b>.</dd> 
<dt><i>long_length</i></dt> 
<dd>Specifies the length in 32-bit multiples of the data to be retrieved.</dd> 
<dt><i>long_offset</i></dt> 
<dd>Specifies the offset in the specified property (in 32-bit quantities) where the data is to be retrieved.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the mode of the operation. You can pass <b>PropModeReplace</b>, <b>PropModePrepend</b>, or <b>PropModeAppend</b>.</dd> 
<dt><i>nelements</i></dt> 
<dd>Specifies the number of elements of the specified data format.</dd> 
<dt><i>nitems_return</i></dt> 
<dd>Returns the actual number of 8-bit, 16-bit, or 32-bit items stored in the prop_return data.</dd> 
<dt><i>num_prop</i></dt> 
<dd>Specifies the length of the properties array.</dd> 
<dt><i>num_prop_return</i></dt> 
<dd>Returns the length of the properties array.</dd> 
<dt><i>npositions</i></dt> 
<dd>Specifies the rotation amount.</dd> 
<dt><i>prop_return</i></dt> 
<dd>Returns the data in the specified format. If the returned format is 8, the returned data is represented as a char array. If the returned format is 16, the returned data is represented as a array of short int type and should be cast to that type to obtain the elements. If the returned format is 32, the property data will be stored as an array of longs (which in a 64-bit application will be 64-bit values that are padded in the upper 4 bytes).</dd> 
<dt><i>property</i></dt> 
<dd>Specifies the property name.</dd> 
<dt><i>properties</i></dt> 
<dd>Specifies the array of properties that are to be rotated.</dd> 
<dt><i>req_type</i></dt> 
<dd>Specifies the atom identifier associated with the property type or <b>AnyPropertyType</b>.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of the property. The X server does not interpret the type but simply passes it back to an application that later calls <b>XGetWindowProperty</b>.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window whose property you want to obtain, change, rotate or delete.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XGetWindowProperty</b> function returns the actual type of the property; the actual format of the property; the number of 8-bit, 16-bit, or 32-bit items transferred; the number of bytes remaining to be read in the property; and a pointer to the data actually returned. <b>XGetWindowProperty</b> sets the return arguments as follows:</p>
<ul> <li>If the specified property does not exist for the specified window, <b>XGetWindowProperty</b> returns <b>None</b> to actual_type_return and the value zero to actual_format_return and bytes_after_return. The nitems_return argument is empty. In this case, the delete argument is ignored.</li> <li>If the specified property exists but its type does not match the specified type, <b>XGetWindowProperty</b> returns the actual property type to actual_type_return, the actual property format (never zero) to actual_format_return, and the property length in bytes (even if the actual_format_return is 16 or 32) to bytes_after_return. It also ignores the delete argument. The nitems_return argument is empty.</li> <li>If the specified property exists and either you assign <b>AnyPropertyType</b> to the req_type argument or the specified type matches the actual property type, <b>XGetWindowProperty</b> returns the actual property type to actual_type_return and the actual property format (never zero) to actual_format_return. It also returns a value to bytes_after_return and nitems_return, by defining the following values:</li>
</ul>
<dl> 
 
<dd> <pre>	N = actual length of the stored property in bytes
	     (even if the format is 16 or 32)
	I = 4 * long_offset
	T = N - I
	L = MINIMUM(T, 4 * long_length)
	A = N - (I + L)</pre> </dd> 
 
<dd>The returned value starts at byte index I in the property (indexing from zero), and its length in bytes is L. If the value for long_offset causes L to be negative, a <b>BadValue</b> error results. The value of bytes_after_return is A, giving the number of trailing unread bytes in the stored property.</dd>
</dl>
<p>If the returned format is 8, the returned data is represented as a <b>char</b> array. If the returned format is 16, the returned data is represented as a <b>short</b> array and should be cast to that type to obtain the elements. If the returned format is 32, the returned data is represented as a <b>long</b> array and should be cast to that type to obtain the elements.</p>
<p><b>XGetWindowProperty</b> always allocates one extra byte in prop_return (even if the property is zero length) and sets it to zero so that simple properties consisting of characters do not have to be copied into yet another string before use.</p>
<p>If delete is <b>True</b> and bytes_after_return is zero, <b>XGetWindowProperty</b> deletes the property from the window and generates a <b>PropertyNotify</b> event on the window.</p>
<p>The function returns <b>Success</b> if it executes successfully. To free the resulting data, use <b>XFree</b>.</p>
<p><b>XGetWindowProperty</b> can generate <b>BadAtom</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XListProperties</b> function returns a pointer to an array of atom properties that are defined for the specified window or returns NULL if no properties were found. To free the memory allocated by this function, use <b>XFree</b>.</p>
<p><b>XListProperties</b> can generate a <b>BadWindow</b> error.</p>
<p>The <b>XChangeProperty</b> function alters the property for the specified window and causes the X server to generate a <b>PropertyNotify</b> event on that window. <b>XChangeProperty</b> performs the following:</p>
<ul> <li>If mode is <b>PropModeReplace</b>, <b>XChangeProperty</b> discards the previous property value and stores the new data.</li> <li>If mode is <b>PropModePrepend</b> or <b>PropModeAppend</b>, <b>XChangeProperty</b> inserts the specified data before the beginning of the existing data or onto the end of the existing data, respectively. The type and format must match the existing property value, or a <b>BadMatch</b> error results. If the property is undefined, it is treated as defined with the correct type and format with zero-length data.</li>
</ul>
<p>If the specified format is 8, the property data must be a <b>char</b> array. If the specified format is 16, the property data must be a <b>short</b> array. If the specified format is 32, the property data must be a <b>long</b> array.</p>
<p>The lifetime of a property is not tied to the storing client. Properties remain until explicitly deleted, until the window is destroyed, or until the server resets. For a discussion of what happens when the connection to the X server is closed, see section 2.6. The maximum size of a property is server dependent and can vary dynamically depending on the amount of memory the server has available. (If there is insufficient space, a <b>BadAlloc</b> error results.)</p>
<p><b>XChangeProperty</b> can generate <b>BadAlloc</b>, <b>BadAtom</b>, <b>BadMatch</b>, <b>BadValue</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XRotateWindowProperties</b> function allows you to rotate properties on a window and causes the X server to generate <b>PropertyNotify</b> events. If the property names in the properties array are viewed as being numbered starting from zero and if there are num_prop property names in the list, then the value associated with property name I becomes the value associated with property name (I + npositions) mod N for all I from zero to N - 1. The effect is to rotate the states by npositions places around the virtual ring of property names (right for positive npositions, left for negative npositions). If npositions mod N is nonzero, the X server generates a <b>PropertyNotify</b> event for each property in the order that they are listed in the array. If an atom occurs more than once in the list or no property with that name is defined for the window, a <b>BadMatch</b> error results. If a <b>BadAtom</b> or <b>BadMatch</b> error results, no properties are changed.</p>
<p><b>XRotateWindowProperties</b> can generate <b>BadAtom</b>, <b>BadMatch</b>, and <b>BadWindow</b> errors.</p>
<p>The <b>XDeleteProperty</b> function deletes the specified property only if the property was defined on the specified window and causes the X server to generate a <b>PropertyNotify</b> event on the window unless the property does not exist.</p>
<p><b>XDeleteProperty</b> can generate <b>BadAtom</b> and <b>BadWindow</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadAtom</b></dt> 
<dd>A value for an Atom argument does not name a defined Atom.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xinternatom/">XInternAtom</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
