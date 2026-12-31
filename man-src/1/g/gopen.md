---

title: "gopen(1)"
name: "gopen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gopen/"
description: "gopen – open files"
---

<p>gopen – open files</p> <h2>SYNOPSIS</h2>
<pre><code>gopen [-a application] [-o] [-p] [-NXHost hostname] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gopen</b> command allows you open a file (or directory) as if you had double clicked the object's icon.</p>
<p>It is possible to specify one or more <i>filenames</i> which are interpreted relative to the current working directory.</p>
<p>By default, <b>gopen</b> will open <i>filename</i> with the application currently assigned to the file's extension. But by specifying the <b>-a</b> flag on the command line you can tell <b>gopen</b> to open the file with another application.</p>
<p>You can also directly print a file without ( <b>-p</b> ) or with ( <b>-p -o</b> ) opening it.</p>
<p>As with most other GNUstep software, it is easily possible to attach the process to a remote window server using the <b>-NXHost</b> flag.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a </b><i>application</i></dt> 
<dd>use <i>application</i> to open <i>filename</i></dd> 
<dt><b>-o</b></dt> 
<dd>open <i>filename</i> (may be used in conjunction with <b>-p</b> ).</dd> 
<dt><b>-p</b></dt> 
<dd>print <i>filename</i> instead of opening.</dd> 
<dt><b>-NXHost </b><i>hostname</i></dt> 
<dd>attach to remote window server on <i>hostname</i></dd>
</dl> <h2>EXAMPLES</h2>
<p>Open all files with a .txt extension in the current directory:</p>
<p><i>gopen *.txt</i></p>
<p>To open a source file in CodeEditor (instead of the current default application), type:</p>
<p><i>gopen -a CodeEditor MySourceFile.m</i></p>
<p>To print the .plan file in your home folder, use the <b>-p</b> flag:</p>
<p><i>gopen -p ~/.plan</i></p> <h2>BUGS</h2>
<p>Using the <b>-a</b> <i>application</i> argument, <b>gopen</b> allows you to open any kind of file with any application you want. This does, however, not work with applications employing the NSDocument architecture as they will only receive filenames whose types the application has registered. To circumvent this limitation, applications may advertise their ability to open all kinds of files through the &quot;*&quot; filetype. When <b>gopen</b> is used with only the <b>-a</b> <i>application</i> argument but no <i>filename</i> <br/> present, the application is simply launched without opening a specific file.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-gnustep/">GNUstep</a>(7), <a href="/docs/linux/man/1-openapp/">openapp</a>(1)</p> <h2>HISTORY</h2>
<p><b>gopen</b> was written November 2001.</p>
<p>This manual page was first written July 2003.</p> <h2>AUTHORS</h2>
<p><b>gopen</b> was written by Gregory Casamento &lt;greg_casamento@yahoo.com&gt;.</p>
<p>This man page was written by Martin Brecher &lt;martin@mb-itconsulting.com&gt;.</p>
