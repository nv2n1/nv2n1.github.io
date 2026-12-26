---
title: "xgeterrordatabasetext(3)"
name: "xgeterrordatabasetext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgeterrordatabasetext/"
description: "XSetErrorHandler, XGetErrorText, XDisplayName, XSetIOErrorHandler, XSetIOErrorExitHandler, XGetErrorDatabaseText – default error handlers"
---

<p>XSetErrorHandler, XGetErrorText, XDisplayName, XSetIOErrorHandler, XSetIOErrorExitHandler, XGetErrorDatabaseText – default error handlers</p> <h2>SYNTAX</h2>
<p>int (*XSetErrorHandler(int (*<i>handler</i>)(Display *, XErrorEvent *)))();</p>
<p>int XGetErrorText(Display *<i>display</i>, int <i>code</i>, char *<i>buffer_return</i>, int <i>length</i>);</p>
<p>char *XDisplayName(_Xconst char *<i>string</i>);</p>
<p>int (*XSetIOErrorHandler(int (*<i>handler</i>)(Display *)))();</p>
<p>void (*XSetIOErrorExitHandler(Display *<i>display</i>, void (*<i>handler</i>)(Display *, void *), void *<i>user_data</i>))();</p>
<p>int XGetErrorDatabaseText(Display *<i>display</i>, _Xconst char *<i>name</i>, _Xconst char *<i>message</i>, _Xconst char *<i>default_string</i>, char *<i>buffer_return</i>, int <i>length</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>buffer_return</i></dt> 
<dd>Returns the error description.</dd> 
<dt><i>code</i></dt> 
<dd>Specifies the error code for which you want to obtain a description.</dd> 
<dt><i>default_string</i></dt> 
<dd>Specifies the default error message if none is found in the database.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>handler</i></dt> 
<dd>Specifies the program's supplied error handler.</dd> 
<dt><i>length</i></dt> 
<dd>Specifies the size of the buffer.</dd> 
<dt><i>message</i></dt> 
<dd>Specifies the type of the error message.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the application.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies the character string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Xlib generally calls the program's supplied error handler whenever an error is received. It is not called on <b>BadName</b> errors from <b>OpenFont</b>, <b>LookupColor</b>, or <b>AllocNamedColor</b> protocol requests or on <b>BadFont</b> errors from a <b>QueryFont</b> protocol request. These errors generally are reflected back to the program through the procedural interface. Because this condition is not assumed to be fatal, it is acceptable for your error handler to return; the returned value is ignored. However, the error handler should not call any functions (directly or indirectly) on the display that will generate protocol requests or that will look for input events. The previous error handler is returned.</p>
<p>The <b>XGetErrorText</b> function copies a null-terminated string describing the specified error code into the specified buffer. The returned text is in the encoding of the current locale. It is recommended that you use this function to obtain an error description because extensions to Xlib may define their own error codes and error strings.</p>
<p>The <b>XDisplayName</b> function returns the name of the display that <b>XOpenDisplay</b> would attempt to use. If a NULL string is specified, <b>XDisplayName</b> looks in the environment for the display and returns the display name that <b>XOpenDisplay</b> would attempt to use. This makes it easier to report to the user precisely which display the program attempted to open when the initial connection attempt failed.</p>
<p>The <b>XSetIOErrorHandler</b> sets the fatal I/O error handler. Xlib calls the program's supplied error handler if any sort of system call error occurs (for example, the connection to the server was lost). This is assumed to be a fatal condition, and the called routine should normally not return. If the I/O error handler does return, the client process exits by default, this behavior may be altered with the <b>XSetIOErrorExitHandler</b> function.</p>
<p>Note that the previous error handler is returned.</p>
<p>The <b>XGetErrorDatabaseText</b> function returns a null-terminated message (or the default message) from the error message database. Xlib uses this function internally to look up its error messages. The text in the default_string argument is assumed to be in the encoding of the current locale, and the text stored in the buffer_return argument is in the encoding of the current locale.</p>
<p>The name argument should generally be the name of your application. The message argument should indicate which type of error message you want. If the name and message are not in the Host Portable Character Encoding, the result is implementation-dependent. Xlib uses three predefined “application names” to report errors. In these names, uppercase and lowercase matter.</p>
<dl> 
<dt>XProtoError</dt> 
<dd>The protocol error number is used as a string for the message argument.</dd> 
<dt>XlibMessage</dt> 
<dd>These are the message strings that are used internally by the library.</dd> 
<dt>XRequest</dt> 
<dd>For a core protocol request, the major request protocol number is used for the message argument. For an extension request, the extension name (as given by <b>InitExtension</b>) followed by a period (.) and the minor request protocol number is used for the message argument. If no string is found in the error database, the default_string is returned to the buffer argument.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xopendisplay/">XOpenDisplay</a></b>(3), <b><a href="/docs/linux/man/3-xsynchronize/">XSynchronize</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
