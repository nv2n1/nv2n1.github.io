---
title: "xrmstringtobindingquarklist(3)"
name: "xrmstringtobindingquarklist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrmstringtobindingquarklist/"
description: "XrmUniqueQuark, XrmStringToQuark, XrmPermStringToQuark, XrmQuarkToString, XrmStringToQuarkList, XrmStringToBindingQuarkList – manipulate resource quarks"
---

<p>XrmUniqueQuark, XrmStringToQuark, XrmPermStringToQuark, XrmQuarkToString, XrmStringToQuarkList, XrmStringToBindingQuarkList – manipulate resource quarks</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;X11/Xresource.h&gt;
XrmQuark XrmUniqueQuark(void);
#define XrmStringToName(string) XrmStringToQuark(string)
  
  #define XrmStringToClass(string) XrmStringToQuark(string)
  
  #define XrmStringToRepresentation(string) XrmStringToQuark(string)
XrmQuark XrmStringToQuark(char *string);
XrmQuark XrmPermStringToQuark(_Xconst char *string);
#define XrmStringToName(string) XrmStringToQuark(string)
  
  #define XrmStringToClass(string) XrmStringToQuark(string)
  
  #define XrmStringToRepresentation(string) XrmStringToQuark(string)
XrmQuark XrmStringToQuark(char *string);
XrmQuark XrmPermStringToQuark(_Xconst char *string);
#define XrmNameToString(name) XrmQuarkToString(name)
  
  #define XrmClassToString(class) XrmQuarkToString(class)
  
  #define XrmRepresentationToString(type) XrmQuarkToString(type)
char *XrmQuarkToString(XrmQuark quark);
#define XrmStringToNameList(str, name) XrmStringToQuarkList((str),
    (name))
  
  #define XrmStringToClassList(str,class) XrmStringToQuarkList((str),
  (class))
void XrmStringToQuarkList(char *string, XrmQuarkList
    quarks_return);
void XrmStringToBindingQuarkList(_Xconst char *string,
    XrmBindingList bindings_return, XrmQuarkList
  quarks_return);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>bindings_return</i></dt> 
<dd>Returns the binding list.</dd> 
<dt><i>quark</i></dt> 
<dd>Specifies the quark for which the equivalent string is desired.</dd> 
<dt><i>quarks_return</i></dt> 
<dd>Returns the list of quarks.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the string for which a quark or quark list is to be allocated.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XrmUniqueQuark</b> function allocates a quark that is guaranteed not to represent any string that is known to the resource manager.</p>
<p>These functions can be used to convert from string to quark representation. If the string is not in the Host Portable Character Encoding, the conversion is implementation-dependent. The string argument to <b>XrmStringToQuark</b> need not be permanently allocated storage. <b>XrmPermStringToQuark</b> is just like <b>XrmStringToQuark</b>, except that Xlib is permitted to assume the string argument is permanently allocated, and, hence, that it can be used as the value to be returned by <b>XrmQuarkToString</b>.</p>
<p>For any given quark, if <b>XrmStringToQuark</b> returns a non-NULL value, all future calls will return the same value (identical address).</p>
<p>These functions can be used to convert from quark representation to string. The string pointed to by the return value must not be modified or freed. The returned string is byte-for-byte equal to the original string passed to one of the string-to-quark routines. If no string exists for that quark, <b>XrmQuarkToString</b> returns NULL. For any given quark, if <b>XrmQuarkToString</b> returns a non-NULL value, all future calls will return the same value (identical address).</p>
<p>These functions can be used to convert from string to quark representation. If the string is not in the Host Portable Character Encoding, the conversion is implementation-dependent. The string argument to <b>XrmStringToQuark</b> need not be permanently allocated storage. <b>XrmPermStringToQuark</b> is just like <b>XrmStringToQuark</b>, except that Xlib is permitted to assume the string argument is permanently allocated, and, hence, that it can be used as the value to be returned by <b>XrmQuarkToString</b>.</p>
<p>For any given quark, if <b>XrmStringToQuark</b> returns a non-NULL value, all future calls will return the same value (identical address).</p>
<p>The <b>XrmStringToQuarkList</b> function converts the null-terminated string (generally a fully qualified name) to a list of quarks. The caller must allocate sufficient space for the quarks list before calling <b>XrmStringToQuarkList</b>. Note that the string must be in the valid ResourceName format (see section 15.1). If the string is not in the Host Portable Character Encoding, the conversion is implementation-dependent.</p>
<p>A binding list is a list of type <b>XrmBindingList</b> and indicates if components of name or class lists are bound tightly or loosely (that is, if wildcarding of intermediate components is specified).</p>

<pre>typedef enum {XrmBindTightly, XrmBindLoosely} XrmBinding, *XrmBindingList;
</pre>
<p><b>XrmBindTightly</b> indicates that a period separates the components, and <b>XrmBindLoosely</b> indicates that an asterisk separates the components.</p>
<p>The <b>XrmStringToBindingQuarkList</b> function converts the specified string to a binding list and a quark list. The caller must allocate sufficient space for the quarks list and the binding list before calling <b>XrmStringToBindingQuarkList</b>. If the string is not in the Host Portable Character Encoding the conversion is implementation-dependent. Component names in the list are separated by a period or an asterisk character. If the string does not start with period or asterisk, a period is assumed. For example, “*a.b*c” becomes:</p>

<table> <tr> <td>quarks</td> <td>a</td> <td>b</td> <td>c</td> </tr> <tr> <td>bindings</td> <td>loose</td> <td>tight</td> <td>loose</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xrmgetresource/">XrmGetResource</a></b>(3), <b><a href="/docs/linux/man/3-xrminitialize/">XrmInitialize</a></b>(3), <b><a href="/docs/linux/man/3-xrmmergedatabases/">XrmMergeDatabases</a></b>(3), <b><a href="/docs/linux/man/3-xrmputresource/">XrmPutResource</a></b>(3)</p>
<p><i>Xlib - C Language X Interface</i></p>
