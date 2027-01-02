---
title: "parform(1)"
name: "parform"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parform/"
description: "FORM – Symbolic manipulation system"
---

<p>FORM – Symbolic manipulation system</p> <h2>SYNOPSIS</h2>
<pre><code>form [ options ] inputfile</code></pre><h2>DESCRIPTION</h2>
<p>FORM is a symbolic manipulation system. The <b>form</b> command reads a text file (which should have a name that ends with the extension <b>.frm</b>, or <b>-</b> to read the standard input) containing definitions of mathematical expressions as well as statements that tell it how to manipulate these expressions. It is widely used in the theoretical particle physics community, but it is not restricted to applications in this specific field.</p>
<p><b>tform</b> is the threaded version using POSIX Threads.</p>
<p><b>parform</b> is the multiprocessing version using MPI.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-</b></dt> 
<dd>Read the input from stdin instead of from a file.</dd> 
<dt><b>-c</b></dt> 
<dd>Error checking only. Notice that this will not work properly if there are conditionals in the preprocessor phase that depend on results obtained at earlier stages of the program.</dd> 
<dt><b>-C</b></dt> 
<dd>Next argument is the filename of the log file. The default is the filename of the FORM script with the .log extension.</dd> 
<dt><b>-d, -D</b></dt> 
<dd>Next argument/option is the name of a preprocessor variable that will be defined before the run starts. A specific value can be assigned with the syntax <b>-d</b> <i>VARIABLENAME</i>=<i>VALUE</i>. The default value is 1.</dd> 
<dt><b>-f</b></dt> 
<dd>Output goes only to log file.</dd> 
<dt><b>-F</b></dt> 
<dd>Output only to log file. Further like <b>-L</b> or <b>-ll</b>.</dd> 
<dt><b>-h</b></dt> 
<dd>Wait for some key to be touched before finishing the run. Basically only for some old window based systems.</dd> 
<dt><b>-I</b></dt> 
<dd>Next argument/option is the path of a directory for include, procedure and subroutine files.</dd> 
<dt><b>-l</b></dt> 
<dd>Make a regular log file.</dd> 
<dt><b>-ll, -L</b></dt> 
<dd>Make a log file without intermediate statistics.</dd> 
<dt><b>-M</b></dt> 
<dd>This option is ignored. The PID (process identifier) of the process is now always included in the name of the temporary files.</dd> 
<dt><b>-p</b></dt> 
<dd>Next argument/option is the path of a directory for input, include, procedure and subroutine files.</dd> 
<dt><b>-pipe</b></dt> 
<dd>Indicates that FORM is started up as the receiving end of a pipe. Action will be taken to set up the proper communication channels.</dd> 
<dt><b>-q, -si</b></dt> 
<dd>Quiet option. Only output expressions are printed.</dd> 
<dt><b>-R</b></dt> 
<dd>Recover from a crash.</dd> 
<dt><b>-s</b></dt> 
<dd>Next argument/option is the path of a directory for a setup file.</dd> 
<dt><b>-S</b></dt> 
<dd>Next argument/option is the name of a setup file.</dd> 
<dt><b>-t</b></dt> 
<dd>Next argument/option is the path of a directory for temporary files.</dd> 
<dt><b>-ts</b></dt> 
<dd>Next argument/option is the path of a directory for temporary sort files.</dd> 
<dt><b>-T</b></dt> 
<dd>Puts FORM in a mode in which the maximum totalsize is measured and printed at the end of the program.</dd> 
<dt><b>-v</b></dt> 
<dd>Only the version will be printed. The program terminates immediately after it.</dd> 
<dt><b>-vv</b></dt> 
<dd>Same as <b>-v</b>, but prints verbose version information.</dd> 
<dt><b>-w</b></dt> 
<dd>This should be followed immediately by a number without any space. The number indicates the number of worker threads for <b>tform</b>. All other versions of FORM ignore this parameter.</dd> 
<dt><b>-W</b></dt> 
<dd>Turn on the wall-clock time mode in the statistics.</dd> 
<dt><b>-z</b></dt> 
<dd>The number following is a timelimit for the program in second.</dd> 
<dt><b>-Z</b></dt> 
<dd>Removes the <b>.str</b> file on crash, whatever its contents. Under ordinary circumstances at a crash a <b>.str</b> file will not be removed if it has a nonzero content.</dd> 
<dt><b>-y</b></dt> 
<dd>Run only the preprocessor and dump its output.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>FORMPATH</b></dt> 
<dd>The directory in which FORM will look for procedures and header files, assuming it cannot find them in the current directory.</dd> 
<dt><b>FORMTMP</b></dt> 
<dd>The directory in which FORM will make its temporary files.</dd> 
<dt><b>FORMTMPSORT</b></dt> 
<dd>The directory in which FORM will make its temporary sort files.</dd> 
<dt><b>FORMSETUP</b></dt> 
<dd>The full path and name of a setup file.</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b>https://www.nikhef.nl/~form/</b></dt> 
<dd>The FORM home site.</dd> 
<dt><b>https://github.com/form-dev/form/</b></dt> 
<dd>The repository on GitHub.</dd>
</dl>
