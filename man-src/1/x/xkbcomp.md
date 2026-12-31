---

title: "xkbcomp(1)"
name: "xkbcomp"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkbcomp/"
description: "xkbcomp – compile XKB keyboard description"
---

<p>xkbcomp – compile XKB keyboard description</p> <h2>SYNOPSIS</h2>
<pre><code>xkbcomp [option] source [ destination ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>xkbcomp</i> keymap compiler converts a description of an XKB keymap into one of several output formats. The most common use for xkbcomp is to create a compiled keymap file (.xkm extension) which can be read directly by XKB-capable X servers or utilities. The keymap compiler can also produce C header files or XKB source files. The C header files produced by xkbcomp can be included by X servers or utilities that need a built-in default keymap. The XKB source files produced by <i>xkbcomp</i> are fully resolved and can be used to verify that the files which typically make up an XKB keymap are merged correctly or to create a single file which contains a complete description of the keymap.</p>
<p>The <i>source</i> may specify an X display, or an <i>.xkb</i> or <i>.xkm</i> file; unless explicitly specified, the format of <i>destination</i> depends on the format of the source. Compiling a <i>.xkb</i> (keymap source) file generates a <i>.xkm</i> (compiled keymap file) by default. If the source is a <i>.xkm</i> file or an X display, <i>xkbcomp</i> generates a keymap source file by default.</p>
<p>If the <i>destination</i> is an X display, the keymap for the display is updated with the compiled keymap.</p>
<p>The name of the <i>destination</i> is usually computed from the name of the source, with the extension replaced as appropriate. When compiling a single map from a file which contains several maps, <i>xkbcomp</i> constructs the destination file name by appending an appropriate extension to the name of the map to be used.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Show all keyboard information, reporting implicit or derived information as a comment. Only affects <i>.xkb</i> format output.</dd> 
<dt><b>-C</b></dt> 
<dd>Produce a C header file as output (.h extension).</dd> 
<dt><b>-dflts</b></dt> 
<dd>Compute defaults for any missing components, such as key names.</dd> 
<dt><b>-em1 <i>msg</i></b></dt> 
<dd>Print <i>msg</i> before printing first error message.</dd> 
<dt><b>-emp <i>msg</i></b></dt> 
<dd>Print <i>msg</i> at the start of each message line.</dd> 
<dt><b>-eml <i>msg</i></b></dt> 
<dd>If there were any errors, print <i>msg</i> before exiting.</dd> 
<dt><b>-help, -?</b></dt> 
<dd>Show available options.</dd> 
<dt><b>-I<i>dir</i></b></dt> 
<dd>Specifies top-level directories to be searched for files included by the keymap description. After all directories specified by -I options have been searched, the current directory and finally, the default xkb directory /usr/share/X11/xkb will be searched. <p>To prevent the current and default directories from being searched, use the -I option alone (i.e. without a directory), before any -I options that specify the directories you do want searched.</p> </dd> 
<dt><b>-i <i>deviceid</i></b></dt> 
<dd>If <i>source</i> or <i>destination</i> is a valid X display, load the keymap from/into the device with the specified ID (not name).</dd> 
<dt><b>-l</b></dt> 
<dd>List maps that specify the <i>map</i> pattern in any files listed on the command line (not implemented yet).</dd> 
<dt><b>-m <i>name</i></b></dt> 
<dd>Specifies a map to be compiled from an file with multiple entries.</dd> 
<dt><b>-merge</b></dt> 
<dd>Merge the compiled information with the map from the server (not implemented yet).</dd> 
<dt><b>-o <i>name</i></b></dt> 
<dd>Specifies a name for the generated output file. The default is the name of the source file with an appropriate extension for the output format.</dd> 
<dt><b>-opt <i>parts</i></b></dt> 
<dd>Specifies a list of optional parts. Compilation errors in any optional parts are not fatal. Parts may consist of any combination of the letters <i>c</i>, <i>g</i>,<i>k</i>,<i>s</i>,<i>t</i> which specify the compatibility map, geometry, keycodes, symbols and types, respectively.</dd> 
<dt><b>-R<i>dir</i></b></dt> 
<dd>Specifies the root directory for relative path names.</dd> 
<dt><b>-synch</b></dt> 
<dd>Force synchronization for X requests.</dd> 
<dt><b>-version</b></dt> 
<dd>Print version number.</dd> 
<dt><b>-w <i>lvl</i></b></dt> 
<dd>Controls the reporting of warnings during compilation. A warning level of 0 disables all warnings; a warning level of 10 enables them all.</dd> 
<dt><b>-xkb</b></dt> 
<dd>Generate a source description of the keyboard as output (.xkb extension).</dd> 
<dt><b>-xkm</b></dt> 
<dd>Generate a compiled keymap file as output (.xkm extension).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-x/">X</a>(7)</p> <h2>AUTHOR</h2>
<p>Erik Fortune, Silicon Graphics</p>
