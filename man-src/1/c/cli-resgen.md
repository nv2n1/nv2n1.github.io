---
title: "cli-resgen(1)"
name: "cli-resgen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cli-resgen/"
description: "resgen, resgen2 – Mono/CLI Resource Generator"
---

<p>resgen, resgen2 – Mono/CLI Resource Generator</p> <h2>SYNOPSIS</h2>
<p>resgen source.ext [dest.ext]</p><p>resgen /compile source.ext[,dest.resources] [...]</p><p>resgen2</p><h2>DESCRIPTION</h2>
<p>Convert a resource file from one format to another.</p>
<p>The currently supported formats are text, resources, resx and po.</p>
<dl> 
<dt><i>.txt, .text</i></dt> 
<dd> <p>Used to process text files, the format of the text file is of the form:</p> <pre>	key=value
    </pre> The value argument can contain special characters as long as they are escaped. The escape sequences currently supported are \n, \r, \t, \\ (to get the escape sequence itself) and with resgen2 unicode escape sequences are supported with the \uXXXX escape sequence, where XXXX is a four digit number. <p>Lines that start with the # or ; character are considered comments and ignored.</p> </dd> 
<dt><i>'.resources'</i></dt> 
<dd> <p>This is the binary file format implemented by the <i>System.Resources.ResourceReader</i> class, part of mscorlib.dll</p> </dd> 
<dt><i>'.resx'</i></dt> 
<dd> <p>This is the binary file format implemented by the <i>System.Resources.ResXResourceReader</i> class. This class is not part of mscorlib.dll, this class is part of System.Windows.Forms.</p> </dd> 
<dt><i>'.po'.</i></dt> 
<dd> <p>PO files are the source files used by the Unix gettext infrastructure that is typically used to internationalize applications.</p> <p>Lines starting with the '#' character are comment lines.</p> <p>The file contains many instance of strings like this:</p> <pre>     msgid KEY
     msgstr VALUE
    </pre> The KEY is typically the string to translate and the VALUE is the translation. On PO files instead of using codes as the KEY (as it is customary with resource files) the KEY is typically a complete english message that applications embed in their source code and will be used as a fallback if no translation resources are used. <p>Since resources are key value pairs, the extended features in PO files are not supported (plurals and support for N-cases).</p> <p>To learn more about the po file format, use your info browser and point it to the &quot;(gettext)PO Files&quot; node.</p> </dd>
</dl>
<p>If the destination file is not specified, source.resources will be used.</p>
<p>The /compile option takes a list of .resX or .txt files to convert to the output file name.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-compile</i></dt> 
<dd> <p>This switch instructs <i>resgen</i> to compile multiple files. It must appear before any resources are specified on the command line.</p> </dd> 
<dt><i>-usesourcepath</i></dt> 
<dd> <p>This option is only available for <i>resgen2</i>, and it instructs resgen to resolve relative paths using the directory of the resx file as current directory.</p> </dd>
</dl> <h2>FILES</h2>
<p>This program will load referenced assemblies from the Mono assembly cache.</p> <h2>MAILING LISTS</h2>
<p>Visit http://lists.ximian.com/mailman/listinfo/mono-devel-list for details.</p> <h2>WEB SITE</h2>
<p>Visit: http://www.mono-project.com for details</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mcs/">mcs</a></b>(1), <b><a href="/docs/linux/man/1-mono/">mono</a></b>(1), <b><a href="/docs/linux/man/5-mono-config/">mono-config</a></b>(5)</p>
