---
title: "tbrandy(1)"
name: "tbrandy"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tbrandy/"
description: "brandy – a portable BBC BASIC VI interpreter"
---

<p>brandy – a portable BBC BASIC VI interpreter</p>
 <h2>SYNOPSIS</h2>
<pre><code>brandy -help
brandy -version
brandy [-size &lt;size&gt;] [-fullscreen] [-swsurface] [-path &lt;list&gt;] [-load &lt;file&gt;] [-chain &lt;file&gt;] [-quit &lt;file&gt;] [-lib &lt;file&gt;] [-ignore] [-- &lt;options&gt;] [&lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>Brandy</b> is an interpreter for <b>BBC BASIC VI</b>, the dialect of BASIC that Acorn Computers supplied with their ranges of desktop computers that use the ARM processor such as the Archimedes and Risc PC, and is still in use on these and compatibles.</p>
<p><b>BASIC V</b> is a much extended version of BBC BASIC. This was the BASIC used on the 6502-based BBC Micro that Acorn made during the 1980s.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print a summary of these options.  </dd> 
<dt><b>-size</b> &lt;<b><i>size</i></b>&gt;</dt> 
<dd>Set the size of the Basic workspace to <i>size</i> bytes when starting the interpreter. The minimum size allowed is 16384 bytes and anything below this value will be set to it. The maximum size is 2147483644 bytes (4 bytes short of 2GiB). The size may have a suffix of <b>k</b> to denote that the size is in kilobytes or <b>m</b> if it is in megabytes. For example, <b>-size 100k</b> will set the workspace size to 100 kilobytes (102400 bytes) and <b>-size 8m</b> will set it to eight megabytes (8388608 bytes).  </dd> 
<dt><b>-lib</b> &lt;<b><i>filename</i></b>&gt;</dt> 
<dd>Load Basic library <i>filename</i> when the interpreter starts. This option can be repeated as many times as required to load a number of libraries. This is equivalent to typing <b>INSTALL</b> <i>filename</i> at the interpreter's command line. The libraries are loaded in the order given on the command line. Note that the search order is the reverse of this.  </dd> 
<dt><b>-load</b> &lt;<b><i>filename</i></b>&gt;</dt> 
<dd>Load Basic program <i>filename</i> when the interpreter starts.  </dd> 
<dt><b>-path</b> &lt;<b><i>directory</i></b>&gt;[,&lt;<b><i>directory</i></b>]...</dt> 
<dd>This specifies a list of directories that the interpreter will search when looking for libraries and programs. The directory names are separated by commas. The pseudo-variable <b>FILEPATH$</b> is set to this value.  </dd> 
<dt><b>-quit</b> &lt;<b><i>filename</i></b>&gt;</dt> 
<dd>Load and run the Basic program <i>filename</i>. Leave the interpreter when the program has finished running.  </dd> 
<dt><b>-chain</b> &lt;<b><i>filename</i></b>&gt;</dt> 
<dd>Load and run the Basic program <i>filename</i>. Remain in the interpreter when the program has finished running.  </dd> 
<dt><b>-ignore</b></dt> 
<dd>Ignore certain `unsupported feature' errors. By default the interpreter reports an error whenever it comes across a BASIC V feature that it does not support. This option allows some unsupported features that do not affect the basic running of the program to be ignored.  </dd> 
<dt>&lt;<i>filename</i>&gt;</dt> 
<dd>This is exactly equivalent to <b>-chain</b>.  </dd> 
<dt>-nostar</dt> 
<dd>Do not check commands issued via <b>OSCLI</b> to see if they are dealt with by Brandy. Pass all commands to the underlying operating system.  </dd>
</dl>
<p>The case of the names of the options is ignored. It depends on the operating system under which the interpreter is running as to whether the names of files are case sensitive or insensitive.</p>

 <h2>SEE ALSO</h2>
<dl> 
<dt><i>/usr/share/doc/brandy</i></dt> 
<dd>Full documentation.  </dd> 
<dt><i>/usr/share/doc/brandy/examples</i></dt> 
<dd>Example programs.  </dd>
</dl> <h2>AUTHORS</h2>
<p>David Daniels, with contributions from Darren Salt and Colin Tuckley. Matrix Brandy modifications by Michael McConnell and contributors.</p>
