---
title: "fvwm2-convert-2.6(1)"
name: "fvwm2-convert-2-6"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fvwm2-convert-2-6/"
description: "fvwm-convert-2.6 – convert fvwm 2.4.x configuration file to fvwm 2.6 style"
---

<p>fvwm-convert-2.6 – convert fvwm 2.4.x configuration file to fvwm 2.6 style</p> <h2>SYNOPSIS</h2>
<pre><code>fvwm-convert-2.6 [--follow-read|-f] [--help|-h] source [dest]</code></pre><h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>--help</b> | <b>-h</b></dt> 
<dd>Prints a usage message to the screen.</dd> 
<dt><b>--follow-read</b> | <b>-f</b></dt> 
<dd>Follows files found along with the <b>Read</b> command.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>fvwm-convert-2.6</b> converts an fvwm 2.4.x configuration file into a fvwm 2.6 file with compatible syntax. It is not suitable to convert older 2.x configuration files. Please use <b>fvwm-convert-2.2</b> to convert these to the 2.2.x format first, and then if necessary <b>fvwm-convert-2.4</b></p>
<p>By default, <b>fvwm-convert-2.6</b> won't look for a given config file. This must be specified as the first parameter to <b>fvwm-convert-2.6.</b> Different source and destination files may be given. If the destination file already exists, this program exits. If no destination file is given, then the filename is the same name as the source file with the suffix &quot;.converted&quot; added. Without an absolute path given as the destination path to the destination file, the program will create the destination file in the CWD.</p>
<p><b>fvwm-convert-2.6</b> makes the following changes:</p>
<dl> 
<dt><b>Style lines</b></dt> 
<dd>In fvwm 2.4, most style options could be negated from their counterparts using NoFoo -- fvwm-convert-2.6 corrects this by now using !Foo.</dd> 
<dt><b>ModulePath</b></dt> 
<dd>In fvwm 2.4 and beyond, the ModulePath is compiled into fvwm. <b>fvwm-convert-2.6</b> comments out any ModulePath commands it finds. If you are using your own modules, (not the ones that come with fvwm), you will have to fix your configuration file after using <b>fvwm-convert-2.6</b>.</dd> 
<dt><b>Conditional command syntax</b></dt> 
<dd>In fvwm 2.4, the conditional command options were whitespace-separated -- they should now be comma-separated instead. In addition, the older syntax to Next and Prev of using [*] to denote all windows has been removed entirely. Both these checks and conversions are done on function commands, key/mouse bindings.</dd> 
<dt><b>WindowShadeSteps</b></dt> 
<dd>In fvwm 2.4, the WindowShadeSteps command is replaced by the WindowShadeSteps Style option. <b>fvwm-convert-2.6</b> makes this change.</dd> 
<dt><b>FvwmTheme</b></dt> 
<dd>In fvwm 2.6, the FvwmTheme module is replaced by a series of Colorset commands. Whilst <b>fvwm-convert-2.6</b> will try and make this change, it is still recommended that this is checked after conversion.</dd> 
<dt><b>EdgeResistance</b></dt> 
<dd>In fvwm 2.6, the EdgeResistance command is has been split to include an additional style option for EdgeMoveResistance. <b>fvwm-convert-2.6</b> makes any changes necessary.</dd> 
<dt><b>StartFunction / RestartFunction / InitFunction</b></dt> 
<dd>In fvwm 2.6, the need for using InitFunction and/or RestartFunction is redundant when StartFunction is read at both of these times. <b>fvwm-convert-2.6</b> attempts to convert this.</dd> 
<dt><b>Read</b></dt> 
<dd>If <b>-f</b> or <b>--follow-read</b> is given, any files <b>fvwm-convert-2.6</b> can detect and open will be converted automatically, else a list of files that can be followed are printed to the screen.  </dd>
</dl> <h2>BUGS</h2>
<p><i>InitFunction</i> and <i>RestartFunction</i> and hence <i>StartFunction</i> are printed at the end of the files -- this slight reordering might put some comments before in an odd spot.</p>
<p>When converting over FvwmTheme lines, the colorset definitions might well be broken, but these cannot easily be converted.</p>
<p>Bug reports can be sent to the fvwm-workers mailing list (see the <i>FAQ</i>).</p> <h2>AUTHOR</h2>
<p>Thomas Adam &lt;thomas.adam22@gmail.com&gt;</p>
