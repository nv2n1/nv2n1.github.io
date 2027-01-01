---
title: "m17nIntro(3)"
name: "m17nintro"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nintro/"
description: "m17nIntro_-_Introduc – – Introduction to the m17n library."
---

<p>m17nIntro_-_Introduc – - Introduction to the m17n library.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define M17NLIB_MAJOR_VERSION
#define M17NLIB_MINOR_VERSION
#define M17NLIB_PATCH_LEVEL
#define M17NLIB_VERSION_NAME
#define M17N_INIT()
Initialize the m17n library. #define M17N_FINI()
Finalize the m17n library.</code></pre><h3>Enumerations</h3><p>enum M17NStatus { M17N_NOT_INITIALIZED, M17N_CORE_INITIALIZED, M17N_SHELL_INITIALIZED, M17N_GUI_INITIALIZED } Enumeration for the status of the m17n library.</p><h3>Functions</h3><p>enum M17NStatus m17n_status (void) Report which part of the m17n library is initialized.</p><h2>Detailed Description</h2>
<p>Introduction to the m17n library.</p>
<p><i>API LEVELS</i></p>
<p>The API of the m17n library is divided into these five.</p>

<dl> 
<dt>1.</dt> 
<dd>CORE API</dd>
</dl>
<p>It provides basic modules to handle M-texts. To use this API, an application program must include &lt;m17n-core<i></i>.h&gt; and be linked with -lm17n-core.</p>
<dl> 
<dt>2.</dt> 
<dd>SHELL API</dd>
</dl>
<p>It provides modules for character properties, character set handling, code conversion, etc. They load various kinds of data from the database on demand. To use this API, an application program must include &lt;m17n<i></i>.h&gt; and be linked with -lm17n-core -lm17n.</p>
<p>When you use this API, CORE API is also available.</p>
<dl> 
<dt>3.</dt> 
<dd>FLT API</dd>
</dl>
<p>It provides modules for text shaping using <b>mdbFLT</b>. To use this API, an application program must include &lt;m17n<i></i>.h&gt; and be linked with -lm17n-core -lm17n-flt.</p>
<p>When you use this API, CORE API is also available.</p>
<dl> 
<dt>4.</dt> 
<dd>GUI API</dd>
</dl>
<p>It provides GUI modules such as drawing and inputting M-texts on a graphic device. This API itself is independent of graphic devices, but most functions require an argument <b>MFrame</b> that is created for a specific type of graphic devices. The currently supported graphic devices are null device, the X Window System, and image data (gdImagePtr) of the GD library.</p>
<p>On a frame of a null device, you cannot draw text nor use input methods. However, functions like <b>mdraw_glyph_list()</b>, etc. are available.</p>
<p>On a frame of the X Window System, you can use the whole GUI API.</p>
<p>On a frame of the GD library, you can use all drawing API but cannot use input methods.</p>
<p>To use this API, an application program must include &lt;m17n-gui<i></i>.h&gt; and be linked with -lm17n-core -lm17n -lm17n-gui.</p>
<p>When you use this API, CORE, SHELL, and FLT APIs are also available.</p>
<dl> 
<dt>5.</dt> 
<dd>MISC API</dd>
</dl>
<p>It provides miscellaneous functions to support error handling and debugging. This API cannot be used standalone; it must be used with one or more APIs listed above. To use this API, an application program must include &lt;m17n-misc<i></i>.h&gt; in addition to one of the header files described above.</p>
<p>See also the section <b>m17n-config(1)</b>.</p>
<p><i>ENVIRONMENT VARIABLES</i></p>
<p>The m17n library pays attention to the following environment variables.</p>

<dl> 
<dt>•</dt> 
<dd>M17NDIR<i></i></dd>
</dl>
<p>The name of the directory that contains data of the m17n database. See <b>Database</b> for details.</p>
<dl> 
<dt>•</dt> 
<dd>MDEBUG_XXX<b></b></dd>
</dl>
<p>Environment variables whose names start with 'MDEBUG_' control debug information output. See <b>Debugging</b> for details.</p>
<p><i>API NAMING CONVENTION</i></p>
<p>The m17n library exports functions, variables, macros, and types. All of them start with the letter 'm' or 'M', and are followed by an object name (e.g. 'symbol', 'plist') or a module name (e.g. draw, input). Note that the name of M-text objects start with 'mtext' and not with 'mmtext'.</p>

<dl> 
<dt>•</dt> 
<dd>functions -- mobject() or mobject_xxx()</dd>
</dl>
<p>They start with 'm' and are followed by an object name in lower case. Words are separated by '_'. For example, <b>msymbol()</b>, <b>mtext_ref_char()</b>, <b>mdraw_text()</b>.</p>
<dl> 
<dt>•</dt> 
<dd>non-symbol variables -- mobject, or mobject_xxx</dd>
</dl>
<p>The naming convention is the same as functions (e.g. mface_large).</p>
<dl> 
<dt>•</dt> 
<dd>symbol variables -- Mname</dd>
</dl>
<p>Variables of the type MSymbol start with 'M' and are followed by their names. Words are separated by '_'. For example, Mlanguage (the name is 'language'), Miso_2022 (the name is 'iso-2022').</p>
<dl> 
<dt>•</dt> 
<dd>macros -- MOBJECT_XXX</dd>
</dl>
<p>They start with 'M' and are followed by an object name in upper case. Words are separated by '_'.</p>
<dl> 
<dt>•</dt> 
<dd>types -- MObject or MObjectXxx</dd>
</dl>
<p>They start with 'M' and are followed by capitalized object names. Words are concatenated directly and no '_' are used. For example, <b>MConverter</b>, <b>MInputDriver</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define M17NLIB_MAJOR_VERSION</h3>
<p>The <b>M17NLIB_MAJOR_VERSION</b> macro gives the major version number of the m17n library.</p>
 <h3>#define M17NLIB_MINOR_VERSION</h3>
<p>The <b>M17NLIB_MINOR_VERSION</b> macro gives the minor version number of the m17n library.</p>
 <h3>#define M17NLIB_PATCH_LEVEL</h3>
<p>The <b>M17NLIB_PATCH_LEVEL</b> macro gives the patch level number of the m17n library.</p>
 <h3>#define M17NLIB_VERSION_NAME</h3>
<p>The <b>M17NLIB_VERSION_NAME</b> macro gives the version name of the m17n library as a string.</p>
 <h3>#define M17N_INIT()</h3>
<p>Initialize the m17n library. The macro <b>M17N_INIT()</b> initializes the m17n library. This macro must be called before any m17n functions are used.</p>
<p>It is safe to call this macro multiple times, but in that case, the macro <b>M17N_FINI()</b> must be called the same times to free the memory.</p>
<p>If the initialization was successful, the external variable <b>merror_code</b> is set to 0. Otherwise it is set to -1.</p>
<p><b>SEE ALSO</b></p>

<p><b>M17N_FINI()</b>, <b>m17n_status()</b></p> <h3>#define M17N_FINI()</h3>
<p>Finalize the m17n library. The macro <b>M17N_FINI()</b> finalizes the m17n library. It frees all the memory area used by the m17n library. Once this macro is called, no m17n functions should be used until the macro <b>M17N_INIT()</b> is called again.</p>
<p>If the macro <b>M17N_INIT()</b> was called N times, the Nth call of this macro actually free the memory.</p>
<p><b>SEE ALSO</b></p>

<p><b>M17N_INIT()</b>, <b>m17n_status()</b></p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>M17NStatus</b></h3>
<p>Enumeration for the status of the m17n library. The enum <b>M17NStatus</b> is used as a return value of the function <b>m17n_status()</b>.</p>

<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b></b><i>M17N_NOT_INITIALIZED </i><b></b><i></i></dt> 
<dd>No modules is initialized, and all modules are finalized.</dd> 
<dt><b></b><i>M17N_CORE_INITIALIZED </i><b></b><i></i></dt> 
<dd>Only the modules in CORE API are initialized.</dd> 
<dt><b></b><i>M17N_SHELL_INITIALIZED </i><b></b><i></i></dt> 
<dd>Only the modules in CORE and SHELL APIs are initialized.</dd> 
<dt><b></b><i>M17N_GUI_INITIALIZED </i><b></b><i></i></dt> 
<dd>All modules are initialized.</dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
