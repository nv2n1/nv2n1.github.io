---

title: "bsetbg(1)"
name: "bsetbg"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bsetbg/"
description: "bsetbg – utility to manipulate the appearance of the X11 desktop's root window."
---

<p>bsetbg – utility to manipulate the appearance of the X11 desktop's root window.</p> <h2>SYNOPSIS</h2>
<pre><code>bsetbg [options] image</code></pre><h2>DESCRIPTION</h2>
<p><b>bsetbg</b> is intended to provide a standard method for the <i>Blackbox</i> window manager to alter the background of the root window (although it will work with any other window manager as well). <b>bsetbg</b> acts as a wrapper both to <i>bsetroot</i> and to a flexible variety of third-party applications that it uses when handling images files.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b>, <b>-full</b> <i>image</i></dt> 
<dd><i>image</i> is stretched to fill the entire desktop.</dd> 
<dt><b>-t</b>, <b>-tile</b> <i>image</i></dt> 
<dd><i>image</i> is tiled on the desktop.</dd> 
<dt><b>-c</b>, <b>-center</b> <i>image</i></dt> 
<dd><i>image</i> is centered on the desktop.</dd> 
<dt><b>-e</b>, <b>-exec</b> <i>program</i> <i>options</i> <i>fallback-</i><i>arg</i> <i>image</i></dt> 
<dd>This option tells <b>bsetbg</b> to run a separate command by executing <i>program</i> with <i>options</i>, where <i>options</i> are arguments to <i>program</i>. <p>If a <i>fallback-arg</i> is supplied (<b>-full</b>, <b>-tile</b>, or <b>-center</b> as described above), <b>bsetbg</b> will assume that the last argument is a filename. In the case that <i>program</i> exits non-zero or isn't available on the target system, <b>bsetbg</b> will try to handle the file with the fallback argument.</p> <p>See the <b>EXAMPLES</b> section for more information on <b>-exec</b>.</p> </dd> 
<dt><b>-p</b>, <b>-post</b> <i>list</i></dt> 
<dd>Specifies a list of arguments to pass to the $POST_COMMAND.</dd> 
<dt><b>-d</b>, <b>-debug</b></dt> 
<dd>Debugging mode. <b>bsetbg</b> will print commands without executing them.</dd> 
<dt><b>-g</b>, <b>-generate</b> <i>list</i></dt> 
<dd>Output a list of default configuration values, suitable for redirecting into <i>~/.bsetbgrc</i>. Any arguments that are supplied will be considered applications to search for in the system path, overriding <b>bsetbg</b>'s internal defaults.</dd> 
<dt><b>-app</b> <i>imageApp</i></dt> 
<dd>Use this flag to specify which image application to use. This application may be one of the pre-defined list or any application capable of displaying an image on the root window. This flag may be used in conjunction with passing application specific parameters to the application, in which case they should be enclosed in double quotes.</dd> 
<dt><b>-v</b>, <b>-version</b></dt> 
<dd>Output version number.</dd> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>Output a brief usage message.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<p><b>bsetbg</b> will also accept all of the arguments for <i>bsetroot</i>. Consult the <i><a href="/docs/linux/man/1-bsetroot/">bsetroot</a></i>(1) man page for further information.</p>
 <h2>CONFIGURATION</h2>
<p><b>bsetbg</b> will read its configuration values from the file <i>~/.bsetbgrc</i> if it exists. Otherwise, it will scan the system path for a pre-defined list of image applications to use (currently this list consists of qiv, xli, xv, wmsetbg, Esetroot, display, and xsetbg). <i></i> <i></i><i>~/.bsetbgrc</i> should contain the following variables:</p>
<dl> 
<dt><b> CENTER=</b><i>&quot;string&quot;</i></dt> 
<dd>Application and arguments to be used to center an image on the root window when the <b>-center</b> argument is specified.  </dd> 
<dt><b> FULL=</b><i>&quot;string&quot;</i></dt> 
<dd>Application and arguments to be used to stretch an image to fill the root window when the <b>-full</b> argument is specified.  </dd> 
<dt><b> TILE=</b><i>&quot;string&quot;</i></dt> 
<dd>Application and arguments to be used to tile an image on the root window when the <b>-tile</b> argument is specified.  </dd> 
<dt><b> DEFAULT=</b><i>&quot;string&quot;</i></dt> 
<dd>Action to take place by default if none of the above have been specified.  </dd> 
<dt>The following variables are optional:</dt> 
 
<dt><b> NO_EXEC=</b><i>&quot;boolean&quot;</i></dt> 
<dd>If this variable is set, bsetbg will never modify the root window.  </dd> 
<dt><b> POST_COMMAND=</b><i>&quot;string&quot;</i></dt> 
<dd>This variable specifies a command that <b>bsetbg</b> will run after every successful modification of the root window.  </dd> 
<dt><b> LOG_LAST_CMD=</b><i>&quot;boolean&quot;</i></dt> 
<dd>If this variable is set, <b>bsetbg</b> will keep a logfile of the last two successful commands.  </dd> 
<dt><b> LOGFILE=</b><i>&quot;string&quot;</i></dt> 
<dd>This variable can specify the logfile to be used when $LOG_LAST_CMD is defined. The default is ~/.bsetbg_last_cmd .  </dd> 
<dt>As mentioned above, <b>bsetbg</b> will function perfectly for the majority of users without having a configuration file. Power users who want more control over <b>bsetbg</b>'s behavior should run <b>bsetbg -g</b> and use the output to create a <i>~/.bsetbgrc</i> which may then be tweaked by hand.</dt> 

</dl> <h2>EXAMPLES</h2>
<p>In this example, bsetbg will set the image in centered mode:</p>
<p> <br/> bsetbg -center foo.png</p>
<p>An example of the <b>-exec</b> argument:</p>
<p> <br/> bsetbg -exec xv -root -quit -rmode 5 -rbg rgb:2/2/2 \ 	-center foo.png</p>
<p>An example in which bsetbg creates a configuration file using xv and qiv:</p>
<p>	bsetbg -g xv qiv &gt; ~/.bsetbgrc</p>
<p>An example of the use of the <b>-app</b> argument:</p>
<p> <br/> bsetbg -app qiv &quot;-o rgb:d6/c5/a2 -x&quot; -c foo.png</p>
 <h2>AUTHOR</h2>
<p>The author of <b>bsetbg</b> may be reached at <i>tmk@lordzork.com</i>.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-blackbox/">blackbox</a></i>(1), <i><a href="/docs/linux/man/1-bsetroot/">bsetroot</a></i>(1), <i>qiv</i>(1), <i>xli</i>(1), <i><a href="/docs/linux/man/1-xv/">xv</a></i>(1), <i><a href="/docs/linux/man/1-display/">display</a></i>(1), <i>wmsetbg</i>(1)</p>
