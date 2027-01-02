---
title: "odffindbasic(1)"
name: "odffindbasic"
section: "1"
letter: "o"
url: "/docs/linux/man/1-odffindbasic/"
description: "odffindbasic – Basic macro removal from OpenOffice.org files"
---

<p>odffindbasic – Basic macro removal from OpenOffice.org files</p> <h2>USAGE</h2>
<p>odffindbasic [options] &lt;sourcefile&gt; [&lt;targetfile&gt;]</p> <h2>DESCRIPTION</h2>
<p>A simple command that allows the user to detect, export or remove the Basic modules from a regular OpenOffice.org file.</p>
<p>Without option, the program displays the number of Basic modules found in the file.</p>
<p>The 2nd filename is used in combination with the --delete option.</p> <h2>OPTIONS</h2>
<pre>        --nocount
                Prevents the program from displaying the number of Basic
                modules found.
 
        --delete -d
                If this option is set, the Basic modules are physically
                deleted. The file manifest is updated accordingly.
                However, the document content remains unchanged, even if
                it contains some references to the deleted macros. The
                code is removed (so the macros are no longer executable).
                If a target file name is provided as a 2nd argument, the
                changes are saved in it and the source file remains
                unchanged.
                
        --export -e
                Exports the macros. Every Basic module is extracted and
                converted to a flat Basic source file in the current
                directory. The name of each created file is constructed
                according to the corresponding path in the ODF file, and
                its suffix is &quot;bas&quot;.
                
        --list -l
                The Basic modules are listed through the standard
                output.
        --verbose
                Some information messages are printed.
</pre>
