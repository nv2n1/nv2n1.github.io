---
title: "tcl_registerconfig(3)"
name: "tcl_registerconfig"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_registerconfig/"
description: "Tcl_RegisterConfig – procedures to register embedded configuration information"
---

<p>Tcl_RegisterConfig – procedures to register embedded configuration information</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
void
Tcl_RegisterConfig(interp, pkgName, configuration, valEncoding)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Refers to the interpreter the embedded configuration information is registered for. Must not be NULL.</dd> 
<dt>const char <i>*pkgName</i> (in)</dt> 
<dd>Contains the name of the package registering the embedded configuration as ASCII string. This means that this information is in UTF-8 too. Must not be NULL.</dd> 
<dt>const Tcl_Config <i>*configuration</i> (in)</dt> 
<dd>Refers to an array of Tcl_Config entries containing the information embedded in the binary library. Must not be NULL. The end of the array is signaled by either a key identical to NULL, or a key referring to the empty string.</dd> 
<dt>const char <i>*valEncoding</i> (in)</dt> 
<dd>Contains the name of the encoding used to store the configuration values as ASCII string. This means that this information is in UTF-8 too. Must not be NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The function described here has its base in TIP 59 and provides extensions with support for the embedding of configuration information into their binary library and the generation of a Tcl-level interface for querying this information.</p>
<p>To embed configuration information into their binary library an extension has to define a non-volatile array of Tcl_Config entries in one if its source files and then call <b>Tcl_RegisterConfig</b> to register that information.</p>
<p><b>Tcl_RegisterConfig</b> takes four arguments; first, a reference to the interpreter we are registering the information with, second, the name of the package registering its configuration information, third, a pointer to an array of structures, and fourth a string declaring the encoding used by the configuration values.</p>
<p>The string <i>valEncoding</i> contains the name of an encoding known to Tcl. All these names are use only characters in the ASCII subset of UTF-8 and are thus implicitly in the UTF-8 encoding. It is expected that keys are legible English text and therefore using the ASCII subset of UTF-8. In other words, they are expected to be in UTF-8 too. The values associated with the keys can be any string however. For these the contents of <i>valEncoding</i> define which encoding was used to represent the characters of the strings.</p>
<p>Each element of the <i>configuration</i> array refers to two strings containing the key and the value associated with that key. The end of the array is signaled by either an empty key or a key identical to NULL. The function makes <b>no</b> copy of the <i>configuration</i> array. This means that the caller has to make sure that the memory holding this array is never released. This is the meaning behind the word <b>non-volatile</b> used earlier. The easiest way to accomplish this is to define a global static array of Tcl_Config entries. See the file “generic/tclPkgConfig.c” in the sources of the Tcl core for an example.</p>
<p>When called <b>Tcl_RegisterConfig</b> will</p>
<dl> 
<dt>(1)</dt> 
<dd>create a namespace having the provided <i>pkgName</i>, if not yet existing.</dd> 
<dt>(2)</dt> 
<dd>create the command <b>pkgconfig</b> in that namespace and link it to the provided information so that the keys from <i>configuration</i> and their associated values can be retrieved through calls to <b>pkgconfig</b>.</dd>
</dl>
<p>The command <b>pkgconfig</b> will provide two subcommands, <b>list</b> and <b>get</b>:</p> <dl> 
<dt>::<i>pkgName</i>::<b>pkgconfig</b> list</dt> 
<dd>Returns a list containing the names of all defined keys.</dd> 
<dt>::<i>pkgName</i>::<b>pkgconfig</b> get <i>key</i></dt> 
<dd>Returns the configuration value associated with the specified <i>key</i>.</dd>
</dl> <h2>TCL_CONFIG</h2>
<p>The <b>Tcl_Config</b> structure contains the following fields:</p>
 <pre>typedef struct Tcl_Config {
    const char *<i>key</i>;
    const char *<i>value</i>;
} <b>Tcl_Config</b>;</pre> <h2>KEYWORDS</h2>
<p>embedding, configuration, binary library</p>
