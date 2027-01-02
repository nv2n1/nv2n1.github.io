---
title: "vrename(1)"
name: "vrename"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vrename/"
description: "vrename – change signal names across many Verilog files"
---

<p>vrename – change signal names across many Verilog files</p> <h2>SYNOPSIS</h2>
<pre><code>  vrename &lt;filename_or_directory&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Vrename will allow a signal to be changed across all levels of the design hierarchy, or to create a cross reference of signal names. (It actually includes module names, macros, and other definitions, so those can be changed too.)</p>
<p>Vpm uses a three step process. First, use</p>

<pre>    vrename --list  [&lt;file.v&gt;...]  [&lt;directory&gt;....]
</pre>
<p>This reads the specified files, or all files below the specified directory, and creates a signals.vrename file.</p>
<p>Now, edit the signals.vrename file manually to specify the new signal names. Then, use</p>

<pre>    vrename --change [&lt;file.v&gt;...]  [&lt;directory&gt;....]
</pre>
<p>Note that in the signals.vrename file any signal names including special characters must follow Verilog naming rules in that they must be escaped with a leading backslash and trailing space. Vrename will attempt to preserve spacing when changing escaped to non-escaped names and vice-versa, however in some cases extra whitespace may be inserted to ensure proper downstream parsing.</p> <h2>ARGUMENTS</h2>
<p>vrename takes the following arguments:</p>
<dl> 
<dt>--help</dt> 
<dd>Displays this message and program version and exits.</dd> 
<dt>--version</dt> 
<dd>Displays program version and exits.</dd> 
<dt>--change</dt> 
<dd>Take the signals file signals.vrename in the current directory and change the signals in the design as specified by the signals file. Either --list or --change must be specified.</dd> 
<dt>--changefile {file}</dt> 
<dd>Use the given filename instead of &quot;signals.vrename&quot;.</dd> 
<dt>--changelang</dt> 
<dd>Include in the signals.vrename file the template needed to change the language standard for the file. For the first run, use &quot;--list --changelang&quot; and --language to specify the file's original language, then rerun with the &quot;--change&quot; option. The files will get escaped identifiers for the most recent Verilog standard. For example with --language 1364-2005, &quot;do&quot; will become &quot;\do &quot;.</dd> 
<dt>--crypt</dt> 
<dd>With --list, randomize the signal renames. With --change, compress spaces and comments and apply those renames listed in the file (presumably created with vrename --list --crypt). <p>The comment /*ENCRYPT_ME*/ must be included in all files that need to be encrypted, or use the --cryptall flag. If a signal should not be encrypted, it can simply be set in the signals.vrename list to be changed to itself. After encrypting, you may want to save the signals.vrename file so you have a key for decoding, and also so that it may be used for the next encryption run. When used in this way for the next encryption run, only new signals will get new encryptions, all other encryptions will be encrypted the same.</p> </dd> 
<dt>--cryptall</dt> 
<dd>As with --crypt, but put cryptic names into signals.vrename even if the file does not include ENCRYPT_ME. Generally you will then need to edit the signals.vrename file manually to exclude any top level signals that should be preserved.</dd> 
<dt>--keywords</dt> 
<dd>Include keywords in the renaming list. Default is to ignore keywords, as changing a keyword will probably result in unrunnable code, however, occasionally it may be necessary to rename signals which happen to match the name of keywords recently added to the language (such as 'bit').</dd> 
<dt>--language &lt;1364-1995|1364-2001|1364-2005|1800-2005|1800-2009|1800-2012|1800-2017|1800-2023&gt;</dt> 
<dd>Set the language standard for the files. This determines which tokens are signals versus keywords, such as the ever-common &quot;do&quot; (data-out signal, versus a do-while loop keyword).</dd> 
<dt>--list</dt> 
<dd>Create a list of signals in the design and write to signals.vrename. Either --list or --change must be specified.</dd> 
<dt>--nowrite</dt> 
<dd>Don't write the actual changes, just report the files that would be changed.</dd> 
<dt>--o {dir}</dt> 
<dd>Use the given directory for output instead of the current directory.</dd> 
<dt>--read</dt> 
<dd>Read the changes list, allows --list to append to the changes already read.</dd> 
<dt>--xref</dt> 
<dd>Include a cross reference of where the signals are used. --list must also be specified.</dd>
</dl> <h2>DISTRIBUTION</h2>
<p>Verilog-Perl is part of the &lt;https://www.veripool.org/&gt; free Verilog EDA software tool suite. The latest version is available from CPAN and from &lt;https://www.veripool.org/verilog-perl&gt;.</p>
<p>Copyright 2000-2024 by Wilson Snyder. This package is free software; you can redistribute it and/or modify it under the terms of either the GNU Lesser General Public License Version 3 or the Perl Artistic License Version 2.0.</p> <h2>AUTHORS</h2>
<p>Wilson Snyder &lt;wsnyder@wsnyder.org&gt;</p> <h2>SEE ALSO</h2>
<p>Verilog-Perl, Verilog::Parser</p>
