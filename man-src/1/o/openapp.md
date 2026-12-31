---

title: "openapp(1)"
name: "openapp"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openapp/"
description: "openapp – launch applications from the command line"
---

<p>openapp – launch applications from the command line</p>
 <h2>SYNOPSIS</h2>
<pre><code>openapp [--find] [--debug [--gdb= debuger]] [ --library-combo=library-combo ] application [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>openapp</b> command allows you to launch graphical GNUstep applications from the command line.</p>
<p><i>application</i> is the complete or relative name of the application program with or without the .app extension, like <b>Ink.app.</b></p>
<p><i>arguments</i> are the arguments passed to the application.</p>
<p><b>openapp</b> first checks whether the application is in the current working directory. If not then searches the GNUstep domains' Applications folders in the following order: User (i.e. <i>~/GNUstep/Applications</i>), Local, Network, System. First match wins.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--find</b><i> application</i></dt> 
<dd>will print out the full path of the application executable which would be executed, without actually executing it. It will also list all paths that are attempted.</dd> 
<dt><b>--debug</b><i> application</i></dt> 
<dd>starts the application in the debugger. By default <b>gdb</b>, but this can be changed with the <b>--gdb=</b> argument or through the <b>GDB</b> shell variable.</dd> 
<dt><b>--library-combo=</b><i>library-combo</i></dt> 
<dd>Starts the application with the specified library combo. This is a rarely used option in a non-flattened setup. See the <b><a href="/docs/linux/man/7-library-combo/">library-combo</a></b>(7) man-page for more information about the different library combinations.</dd> 
<dt><b>--help</b></dt> 
<dd>print above usage description.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Start <b>Ink.app</b> without additional parameters:</p>
<p><b>openapp Ink.app</b></p>
<p>Launch <b>Ink.app</b> and pass it the <b>--debug</b> argument:</p>
<p><b>openapp --debug Ink.app</b></p>
<p>To determine which executable is launched by openapp, type:</p>
<p><b>openapp --find Ink.app</b></p>
<p>The output of the above command might be something like: <i>/usr/GNUstep/Local/Applications/Ink.app/Ink</i></p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>GNUSTEP_CONFIG_FILE</b></dt> 
<dd>is used to determine where the <b>GNUstep.sh</b> configuration file is located. If the variable is not set <b>openapp</b> tries to locate it in the folder where <b>openapp</b> was started, then in the user domain, and as a last resort in the system domain (or actually the place you configured (<i>--with-config-file=</i>) during building).</dd> 
<dt><b>GDB</b></dt> 
<dd>Sets the debugger to use when <b>--debug</b> is used.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-debugapp/">debugapp</a>(1), <a href="/docs/linux/man/7-gnustep/">GNUstep</a>(7), <a href="/docs/linux/man/1-gopen/">gopen</a>(1), <a href="/docs/linux/man/7-library-combo/">library-combo</a>(7), <a href="/docs/linux/man/1-opentool/">opentool</a>(1)</p>
 <h2>HISTORY</h2>
<p>Work on <b>openapp</b> started October 1997.</p>
<p><b>openapp</b> was originally written by Ovidiu Predescu &lt;ovidiu@net-community.com&gt; and is now maintained by Nicola Pero &lt;nicola.pero@meta-innovation.com&gt;</p>
 <h2>AUTHORS</h2>
<p>This manual page was first written July 2003 by Martin Brecher &lt;martin@mb-itconsulting.com&gt;.</p>
<p>Updated with notes from Hubert Chathi &lt;uhoreg@debian.org&gt; and Dennis Leeuw &lt;dleeuw@made-it.com&gt;, December 2007 by Dennis Leeuw.</p>
