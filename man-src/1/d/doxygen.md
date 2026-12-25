---

title: "doxygen(1)"
name: "doxygen"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doxygen/"
description: "doxygen – documentation system for various programming languages"
---

<p>Doxygen – documentation system for various programming languages</p> <h2>DESCRIPTION</h2>
<p>Doxygen is a documentation system for C++, C, Java, Objective-C, IDL (CORBA and Microsoft flavors), Fortran, Python, VHDL and to some extent PHP, C#, and D.</p>
<p>You can use Doxygen in several ways:</p>
<dl> 
<dt>1) Generate a template configuration file*:</dt> 

<dd>doxygen [-s] <b>-g</b> [configName]</dd></dl>
<dl> 
<dt>2) Update an existing configuration file*:</dt> 

<dd>doxygen [-s] <b>-u</b> [configName]</dd></dl>
<dl> 
<dt>3) Generate documentation using an existing configuration file*:</dt> 

<dd>doxygen [configName]</dd></dl>
<dl> 
<dt>4) Generate a template file that controls the layout of the generated documentation:</dt> 

<dd>doxygen <b>-l</b> [layoutFileName]</dd></dl>
<p><br/> If layoutFileName is omitted, DoxygenLayout.xml will be used as the filename.
<br/> If - is used for layoutFileName, Doxygen writes to standard output.</p>
<dl> 
<dt>5) Generate a template style sheet file for RTF, HTML or LaTeX:</dt> 

<dd>RTF: doxygen <b>-w</b> rtf styleSheetFile</dd> 
 
<dd>HTML: doxygen <b>-w</b> html headerFile footerFile styleSheetFile [configFile]</dd> 
 
<dd>LaTeX: doxygen <b>-w</b> latex headerFile footerFile styleSheetFile [configFile]</dd></dl>
<dl> 
<dt>6) Generate an RTF extensions file:</dt> 

<dd>RTF: doxygen <b>-e</b> rtf extensionsFile</dd></dl>
<p><br/> If - is used for extensionsFile Doxygen will write to standard output.</p>
<dl> 
<dt>7) Compare the used configuration file with the template configuration file:</dt> 

<dd>doxygen <b>-x</b> [configFile]</dd></dl>
<dl> 
<dt> <br/> Compare the used configuration file with the template configuration file</dt> 

</dl>
<p><br/> without replacing the environment variables or CMake type replacement variables:</p>
<dl> 
 
<dd>doxygen <b>-x_noenv</b> [configFile]</dd>
</dl>
<dl> 
<dt>8) Show a list of built-in emojis.</dt> 

<dd>doxygen <b>-f</b> emoji outputFileName</dd></dl>
<p><br/> If - is used for outputFileName Doxygen will write to standard output.</p>

<p>*) If <b>-s</b> is specified, the comments of the configuration items in the config file will be omitted.
<br/> If configName is omitted, 'Doxyfile' will be used by default.
<br/> If - is used for configFile, Doxygen will write / read the configuration to / from standard output / input.</p>
<p>If <b>-q</b> is used for a Doxygen documentation run, Doxygen will see this as if QUIET=YES has been set.</p>
<p><b>-v</b> print version string, <b>-V</b> print extended version information</p>
<p><b>-h</b>,<b>-?</b> prints usage help information</p>
<p>doxygen <b>-d</b> prints additional usage flags for debugging purposes</p> <h2>AUTHOR</h2>
<p>Doxygen version 1.15.0, Copyright Dimitri van Heesch 1997-2026</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doxywizard/">doxywizard</a>(1).</p>
<p>Please consider installing the doxygen-doc package as it contains additional documentation on how to use doxygen.</p>
