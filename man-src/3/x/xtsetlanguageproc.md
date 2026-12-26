---
title: "xtsetlanguageproc(3)"
name: "xtsetlanguageproc"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtsetlanguageproc/"
description: "XtSetLanguageProc – set the language procedure"
---

<p>XtSetLanguageProc – set the language procedure</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtLanguageProc XtSetLanguageProc(XtAppContext <i>app_context</i>, XtLanguageProc <i>proc</i>, XtPointer <i>client_data</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context in which the language procedure is to be used, or NULL.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the language procedure, or NULL.</dd> 
<dt><i>client_data</i></dt> 
<dd>Specifies additional client data to be passed to the language procedure when it is called.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>XtSetLanguageProc</b> sets the language procedure that will be called from <b>XtDisplayInitialize</b> for all subsequent Displays initialized in the specified application context. If <i>app_context</i> is NULL, the specified language procedure is registered in all application contexts created by the calling process, including any future application contexts that may be created. If <i>proc</i> is NULL a default language procedure is registered. <b>XtSetLanguageProc</b> returns the previously registered language procedure. If a language procedure has not yet been registered, the return value is unspecified but if this return value is used in a subsequent call to <b>XtSetLanguageProc</b>, it will cause the default language procedure to be registered.</p>
<p>The default language procedure does the following:</p>
<ul> <li>Sets the locale according to the environment. On ANSI C-based systems this is done by calling <b>setlocale</b>( <b>LC_ALL</b>, language ). If an error is encountered a warning message is issued with <b>XtWarning</b>.</li> <li>Calls <b>XSupportsLocale</b> to verify that the current locale is supported. If the locale is not supported, a warning message is issued with <b>XtWarning</b> and the locale is set to “C”.</li> <li>Calls <b>XSetLocaleModifiers</b> specifying the empty string.</li> <li>Returns the value of the current locale. On ANSI C-based systems this is the return value from a final call to <b>setlocale</b>( <b>LC_ALL</b>, NULL ).</li>
</ul>
<p>A client wishing to use this mechanism to establish locale can do so by calling <b>XtSetLanguageProc</b> prior to <b>XtDisplayInitialize.</b></p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
