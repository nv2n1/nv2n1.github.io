---
title: "wmc-stable(1)"
name: "wmc-stable"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmc-stable/"
description: "wmc – Wine Message Compiler"
---

<p>wmc – Wine Message Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>wmc [options] [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>wmc</b> compiles messages from <b>inputfile</b> into FormatMessage[AW] compatible format encapsulated in a resourcescript format. <b>wmc</b> outputs the data either in a standard <i>.bin</i> formatted binary file, or can generated inline resource data.</p>
<p><b>wmc</b> takes only one <i>inputfile</i> as argument (see <b>BUGS</b>). The <i>inputfile</i> normally has extension <i>.mc</i>. The messages are read from standard input if no inputfile is given. If the outputfile is not specified with <b>-o</b>, then <b>wmc</b> will write the output to <i>inputfile.{rc,h}</i>. The outputfile is named <i>wmc.tab.{rc,h}</i> if no inputfile was given.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Set 'custom-bit' in message-code values.</dd> 
<dt><b>-d</b></dt> 
<dd>NON-FUNCTIONAL; Use decimal values in output</dd> 
<dt><b>-D</b></dt> 
<dd>Set debug flag. This results is a parser trace and a lot of extra messages.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print an informative usage message and exits.</dd> 
<dt><b>-H </b><i>file</i></dt> 
<dd>Write headerfile to <i>file</i>. Default is <i>inputfile.h</i>.</dd> 
<dt><b>-i</b></dt> 
<dd>Inline messagetable(s). This option skips the generation of all <i>.bin</i> files and writes all output into the <i>.rc</i> file. This encoding is parsable with <a href="/docs/linux/man/1-wrc/">wrc</a>(1).</dd> 
<dt><b>--nls-dir=</b><i>directory</i></dt> 
<dd>Specify the directory to search for the NLS files containing the codepage mapping tables.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>file</i></dt> 
<dd>Output to <i>file</i>. Default is <i>inputfile.rc</i>.</dd> 
<dt><b>-O</b>, <b>--output-format</b>=<i>format</i></dt> 
<dd>Set the output format. Supported formats are <b>rc</b> (the default), <b>res</b>, and <b>pot</b>.</dd> 
<dt><b>-P</b>, <b>--po-dir</b>=<i>directory</i></dt> 
<dd>Enable the generation of resource translations based on po files loaded from the specified directory. That directory must follow the gettext convention, in particular in must contain one <i>.po</i> file for each language, and a LINGUAS file listing the available languages.</dd> 
<dt><b>-u</b></dt> 
<dd>Assume that the input file is in Unicode or UTF-8 format and skip codepage conversions.</dd> 
<dt><b>-v</b></dt> 
<dd>Show all supported codepages and languages.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version end exit.</dd> 
<dt><b>-W</b>, <b>--pedantic</b></dt> 
<dd>Enable pedantic warnings.</dd>
</dl> <h2>EXTENSIONS</h2>
<p>The original syntax is extended to support codepages more smoothly. Normally, codepages are based on the DOS codepage from the language setting. The original syntax only allows the destination codepage to be set. However, this is not enough for non-DOS systems which do not use unicode source-files.</p>
<p>A new keyword <b>Codepages</b> is introduced to set both input and output codepages to anything one wants for each language. The syntax is similar to the other constructs:</p>
<p>Codepages '=' '(' language '=' cpin ':' cpout ... ')'</p>
<p>The <i>language</i> is the numerical language-ID or the alias set with LanguageNames. The input codepage <i>cpin</i> and output codepage <i>cpout</i> are the numerical codepage IDs. There can be multiple mappings within the definition and the definition may occur more than once.</p> <h2>AUTHORS</h2>
<p><b>wmc</b> was written by Bertho A. Stultiens.</p> <h2>BUGS</h2>
<p>The message compiler should be able to have multiple input files and combine them into one output file. This would enable the splitting of languages into separate files.</p>
<p>Decimal output is completely lacking. Don't know whether it should be implemented because it is a, well, non-informative format change. It is recognized on the commandline for some form of compatibility.</p>
<p>Bugs can be reported on the <a href="https://bugs.winehq.org"><b>Wine bug tracker</b></a>.</p> <h2>AVAILABILITY</h2>
<p><b>wmc</b> is part of the Wine distribution, which is available through WineHQ, the <a href="https://www.winehq.org/"><b>Wine development headquarters</b></a>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-wine/">wine</a></b>(1), <b><a href="/docs/linux/man/1-wrc/">wrc</a></b>(1), <br/> <a href="https://www.winehq.org/help"><b>Wine documentation and support</b></a>.</p>
