---
title: "xrmoptiondescrec(3)"
name: "xrmoptiondescrec"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrmoptiondescrec/"
description: "XrmInitialize, XrmParseCommand, XrmValue, XrmOptionKind, XrmOptionDescRec – initialize the Resource Manager, Resource Manager structures, and parse the command line"
---

<p>XrmInitialize, XrmParseCommand, XrmValue, XrmOptionKind, XrmOptionDescRec – initialize the Resource Manager, Resource Manager structures, and parse the command line</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Xresource.h&gt;</p>
<p>void XrmInitialize(void);</p>
<p>void XrmParseCommand(XrmDatabase *<i>database</i>, XrmOptionDescList <i>table</i>, int <i>table_count</i>, _Xconst char *<i>name</i>, int *<i>argc_in_out</i>, char **<i>argv_in_out</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>argc_in_out</i></dt> 
<dd>Specifies the number of arguments and returns the number of remaining arguments.</dd> 
<dt><i>argv_in_out</i></dt> 
<dd>Specifies the command line arguments and returns the remaining arguments.</dd> 
<dt><i>database</i></dt> 
<dd>Specifies the resource database.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the application name.</dd> 
<dt><i>table</i></dt> 
<dd>Specifies the table of command line arguments to be parsed.</dd> 
<dt><i>table_count</i></dt> 
<dd>Specifies the number of entries in the table.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XrmInitialize</b> function initialize the resource manager. It must be called before any other Xrm functions are used.</p>
<p>The <b>XrmParseCommand</b> function parses an (argc, argv) pair according to the specified option table, loads recognized options into the specified database with type “String,” and modifies the (argc, argv) pair to remove all recognized options. If database contains NULL, <b>XrmParseCommand</b> creates a new database and returns a pointer to it. Otherwise, entries are added to the database specified. If a database is created, it is created in the current locale.</p>
<p>The specified table is used to parse the command line. Recognized options in the table are removed from argv, and entries are added to the specified resource database in the order they occur in argv. The table entries contain information on the option string, the option name, the style of option, and a value to provide if the option kind is <b>XrmoptionNoArg</b>. The option names are compared byte-for-byte to arguments in argv, independent of any locale. The resource values given in the table are stored in the resource database without modification. All resource database entries are created using a “String” representation type. The argc argument specifies the number of arguments in argv and is set on return to the remaining number of arguments that were not parsed. The name argument should be the name of your application for use in building the database entry. The name argument is prefixed to the resourceName in the option table before storing a database entry. The name argument is treated as a single component, even if it has embedded periods. No separating (binding) character is inserted, so the table must contain either a period (.) or an asterisk (*) as the first character in each resourceName entry. To specify a more completely qualified resource name, the resourceName entry can contain multiple components. If the name argument and the resourceNames are not in the Host Portable Character Encoding, the result is implementation-dependent.</p> <h2>STRUCTURES</h2>
<p>The <b>XrmValue</b>, <b>XrmOptionKind</b>, and <b>XrmOptionDescRec</b> structures contain:</p>

<pre>typedef struct {
        unsigned int size;
        XPointer addr;
} XrmValue, *XrmValuePtr;
</pre>

<pre>typedef enum {
        XrmoptionNoArg, /* Value is specified in XrmOptionDescRec.value */
        XrmoptionIsArg, /* Value is the option string itself */
        XrmoptionStickyArg,     /* Value is characters immediately following option */
        XrmoptionSepArg,        /* Value is next argument in argv */
        XrmoptionResArg,        /* Resource and value in next argument in argv */
        XrmoptionSkipArg,       /* Ignore this option and the next argument in argv */
        XrmoptionSkipLine,      /* Ignore this option and the rest of argv */
        XrmoptionSkipNArgs      /* Ignore this option and the next
                   XrmOptionDescRec.value arguments in argv */
} XrmOptionKind;
</pre>

<pre>typedef struct {
        char *option;   /* Option specification string in argv                    */
        char *specifier;        /* Binding and resource name (sans application name)    */
        XrmOptionKind argKind;  /* Which style of option it is            */
        XPointer value; /* Value to provide if XrmoptionNoArg or
                   XrmoptionSkipNArgs   */
} XrmOptionDescRec, *XrmOptionDescList;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xrmgetresource/">XrmGetResource</a></b>(3), <b><a href="/docs/linux/man/3-xrmmergedatabases/">XrmMergeDatabases</a></b>(3), <b><a href="/docs/linux/man/3-xrmputresource/">XrmPutResource</a></b>(3), <b><a href="/docs/linux/man/3-xrmuniquequark/">XrmUniqueQuark</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
