---

title: "swig(1)"
name: "swig"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swig/"
description: "swig – Simplified Wrapper and Interface Generator"
---

<p>swig – Simplified Wrapper and Interface Generator</p> <h2>SYNOPSIS</h2>
<pre><code>swig [options] file</code></pre><h2>DESCRIPTION</h2>
<p>The swig command is used to create wrapper code to connect C and C++ code to scripting languages like Perl, Python, etc. from the definition of the interface. For detailed information on writing those interface definitions please refer to /usr/share/doc/swig-doc/Manual/index.html from the swig-doc package. This manpage concentrates on explaining the invocation of the swig command.</p>
 <h2>OPTIONS</h2>
<p>Supported Target Language Options</p>
<p><b>-csharp</b> - Generate C# wrappers</p>
<p><b>-d</b> - Generate D wrappers</p>
<p><b>-go</b> - Generate Go wrappers</p>
<p><b>-guile</b> - Generate Guile wrappers</p>
<p><b>-java</b> - Generate Java wrappers</p>
<p><b>-javascript</b> - Generate Javascript wrappers</p>
<p><b>-lua</b> - Generate Lua wrappers</p>
<p><b>-octave</b> - Generate Octave wrappers</p>
<p><b>-perl5</b> - Generate Perl 5 wrappers</p>
<p><b>-php7</b> - Generate PHP 8 or later wrappers</p>
<p><b>-python</b> - Generate Python wrappers</p>
<p><b>-r</b> - Generate R (aka GNU S) wrappers</p>
<p><b>-ruby</b> - Generate Ruby wrappers</p>
<p><b>-scilab</b> - Generate Scilab wrappers</p>
<p><b>-tcl8</b> - Generate Tcl 8 wrappers</p>
<p><b>-xml</b> - Generate XML wrappers</p>
<p>Experimental Target Language Options</p>
<p><b>-c</b> - Generate C wrappers</p>
<p><b>-ocaml</b> - Generate OCaml wrappers</p>
<p>General Options</p>
<p><b>-addextern</b> - Add extra extern declarations</p>
<p><b>-c</b>++ - Enable C++ processing</p>
<p><b>-co</b> &lt;file&gt; - Check &lt;file&gt; out of the SWIG library</p>
<p><b>-copyctor</b> - Automatically generate copy constructors wherever possible</p>
<p><b>-cpperraswarn</b> - Treat the preprocessor #error statement as #warning (default)</p>
<dl> 
<dt><b>-cppext</b> &lt;ext&gt; - Change file extension of generated C++ files to &lt;ext&gt;</dt> 
<dd>(default is cxx)</dd>
</dl>
<p><b>-copyright</b> - Display copyright notices</p>
<p><b>-debug-classes</b> - Display information about the classes found in the interface</p>
<p><b>-debug-module</b> &lt;n&gt;- Display module parse tree at stages 1-4, &lt;n&gt; is a csv list of stages</p>
<p><b>-debug-symtabs</b> - Display symbol tables information</p>
<p><b>-debug-symbols</b> - Display target language symbols in the symbol tables</p>
<p><b>-debug-csymbols</b> - Display C symbols in the symbol tables</p>
<p><b>-debug-lsymbols</b> - Display target language layer symbols</p>
<p><b>-debug-quiet</b> - Display less parse tree node debug info when using other <b>-debug</b> options</p>
<p><b>-debug-tags</b> - Display information about the tags found in the interface</p>
<p><b>-debug-template</b> - Display information for debugging templates</p>
<p><b>-debug-top</b> &lt;n&gt; - Display entire parse tree at stages 1-4, &lt;n&gt; is a csv list of stages</p>
<p><b>-debug-typedef</b> - Display information about the types and typedefs in the interface</p>
<p><b>-debug-typemap</b> - Display typemap debugging information</p>
<p><b>-debug-tmsearch</b> - Display typemap search debugging information</p>
<p><b>-debug-tmused</b> - Display typemaps used debugging information</p>
<p><b>-directors</b> - Turn on director mode for all the classes, mainly for testing</p>
<p><b>-dirprot</b> - Turn on wrapping of protected members for director classes (default)</p>
<p><b>-D</b>&lt;symbol&gt;[=&lt;value&gt;] - Define symbol &lt;symbol&gt; (for conditional compilation)</p>
<p><b>-E</b> - Preprocess only, does not generate wrapper code</p>
<p><b>-external-runtime</b> [file] - Export the SWIG runtime stack</p>
<p><b>-fakeversion</b> &lt;v&gt;- Make SWIG fake the program version number to &lt;v&gt;</p>
<p><b>-fcompact</b> - Compile in compact mode</p>
<dl> 
<dt><b>-features</b> &lt;list&gt;- Set global features, where &lt;list&gt; is a comma separated list of</dt> 
<dd>features, eg <b>-features</b> directors,autodoc=1 If no explicit value is given to the feature, a default of 1 is used</dd>
</dl>
<p><b>-fastdispatch</b> - Enable fast dispatch mode to produce faster overload dispatcher code</p>
<p><b>-Fmicrosoft</b> - Display error/warning messages in Microsoft format</p>
<p><b>-Fstandard</b> - Display error/warning messages in commonly used format</p>
<p><b>-fvirtual</b> - Compile in virtual elimination mode</p>
<p><b>-help</b> - Display help</p>
<p><b>-I-</b> - Don't search the current directory</p>
<p><b>-I</b>&lt;dir&gt; - Look for SWIG files in directory &lt;dir&gt;</p>
<p><b>-ignoremissing</b> - Ignore missing include files</p>
<p><b>-importall</b> - Follow all #include statements as imports</p>
<p><b>-includeall</b> - Follow all #include statements</p>
<p><b>-l</b>&lt;ifile&gt; - Include SWIG library file &lt;ifile&gt;</p>
<p><b>-macroerrors</b> - Report errors inside macros</p>
<p><b>-M</b> - List all dependencies</p>
<p><b>-MD</b> - Is equivalent to `-M <b>-MF</b> &lt;file&gt;', except `-E' is not implied</p>
<p><b>-MF</b> &lt;file&gt; - Generate dependencies into &lt;file&gt; and continue generating wrappers</p>
<p><b>-MM</b> - List dependencies, but omit files in SWIG library</p>
<p><b>-MMD</b> - Like `-MD', but omit files in SWIG library</p>
<p><b>-module</b> &lt;name&gt; - Set module name to &lt;name&gt;</p>
<p><b>-MP</b> - Generate phony targets for all dependencies</p>
<p><b>-MT</b> &lt;target&gt; - Set the target of the rule emitted by dependency generation</p>
<p><b>-nocontract</b> - Turn off contract checking</p>
<p><b>-nocpperraswarn</b> - Do not treat the preprocessor #error statement as #warning</p>
<p><b>-nodefaultctor</b> - Do not generate implicit default constructors</p>
<p><b>-nodefaultdtor</b> - Do not generate implicit default destructors</p>
<p><b>-nodirprot</b> - Do not wrap director protected members</p>
<p><b>-noexcept</b> - Do not wrap exception specifiers</p>
<p><b>-nofastdispatch</b> - Disable fast dispatch mode (default)</p>
<p><b>-nopreprocess</b> - Skip the preprocessor step</p>
<p><b>-notemplatereduce</b> - Disable reduction of the typedefs in templates</p>
<dl> 
<dt><b>-O</b> - Enable the optimization options:</dt> 
<dd><b>-fastdispatch</b> <b>-fvirtual</b></dd>
</dl>
<p><b>-o</b> &lt;outfile&gt; - Set name of C/C++ output file to &lt;outfile&gt;</p>
<p><b>-oh</b> &lt;headfile&gt; - Set name of C++ output header file for directors to &lt;headfile&gt;</p>
<p><b>-outcurrentdir</b> - Set default output dir to current dir instead of input file's path</p>
<p><b>-outdir</b> &lt;dir&gt; - Set language specific files output directory to &lt;dir&gt;</p>
<p><b>-pcreversion</b> - Display PCRE2 version information</p>
<p><b>-small</b> - Compile in virtual elimination and compact mode</p>
<p><b>-std=</b>&lt;standard&gt; - Set the C or C++ language &lt;standard&gt; for inputs</p>
<p><b>-swiglib</b> - Report location of SWIG library and exit</p>
<p><b>-templatereduce</b> - Reduce all the typedefs in templates</p>
<p><b>-U</b>&lt;symbol&gt; - Undefine symbol &lt;symbol&gt;</p>
<p><b>-v</b> - Run in verbose mode</p>
<p><b>-version</b> - Display SWIG version number</p>
<p><b>-Wall</b> - Remove all warning suppression, also implies <b>-Wextra</b></p>
<p><b>-Wallkw</b> - Enable keyword warnings for all the supported languages</p>
<p><b>-Werror</b> - Treat warnings as errors</p>
<p><b>-Wextra</b> - Adds the following additional warnings: 309,403,405,512,321,322</p>
<p><b>-w</b>&lt;list&gt; - Suppress/add warning messages, eg <b>-w401</b>,+321 - see Warnings.html</p>
<p><b>-xmlout</b> &lt;file&gt; - Write XML version of the parse tree to &lt;file&gt; after normal processing</p>
<p>Options can also be defined using the SWIG_FEATURES environment variable, for example:</p>
<dl> 
 
<dd>$ SWIG_FEATURES=&quot;-Wall&quot; <br/> $ export SWIG_FEATURES <br/> $ swig -python interface.i</dd>
</dl>
<p>is equivalent to:</p>
<dl> 
 
<dd>$ swig -Wall -python interface.i</dd>
</dl>
<p>Arguments may also be passed in a file, separated by whitespace. For example:</p>
<dl> 
 
<dd>$ echo &quot;-Wall -python interface.i&quot; &gt; args.txt <br/> $ swig @args.txt</dd>
</dl>
<p>Note: 'swig -&lt;lang&gt; <b>-help</b>' displays options for a specific target language.</p>
<p>SWIG Version 4.5.0</p>
<p>Compiled with aarch64-linux-gnu-g++ [aarch64-unknown-linux-gnu]</p>
<p>Configured options: +pcre</p>
<p>Please see https://www.swig.org for reporting bugs and further information</p> <h2>AUTHOR</h2>
<p>SWIG was originally created by David Beazley. For up-to-date information about authors and contributors please check http://www.swig.org/guilty.html. This manual page was written by Torsten Landschoff &lt;torsten@debian.org&gt; and Rafael Laboissi??re &lt;rafael@debain.org&gt; for the Debian project (but may be used by others).</p> <h2>SEE ALSO</h2>
<p>For more information, see file /usr/share/doc/swig/Manual/SWIG.html from the swig-doc package.</p>
