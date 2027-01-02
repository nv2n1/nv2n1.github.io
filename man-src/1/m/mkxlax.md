---
title: "mkxlax(1)"
name: "mkxlax"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkxlax/"
description: "mkxlax – xlax and xterm startup program"
---

<p>mkxlax – xlax and xterm startup program</p> <h2>SYNOPSIS</h2>
<pre><code>mkxlax [options] sendString [more sendStrings ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Mkxlax</i> is an perl script that will start up a number of xterms configured to work together with xlax, and then start up an xlax to communicate with the xterms.</p>
<p><i>Mkxlax</i> will start an xterm for each argument (send string) provided. Each xterm will have it's name hint (the `-name' option) set to xlax:sendString, where the sendString is the argument provided to <i>mkxlax.</i> The xterms will all be started with send events enabled (required for xlax).</p>
<p>The xterms will be arranged in a cascasde from upper left to lower right. Other arrangements are possible based on the provided options.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-group</b><i> name</i></dt> 
<dd>An alternate prefix should be used with xlax instead of `xlax:'. This allows multiple groups of xlax windows to be run at the same time without interfering with each other.</dd> 
<dt><b>-layout</b><i> name</i></dt> 
<dd>Selects a predefined, named layout screen (from your $HOME/.mkxlax file), and uses that layout information (and group name, if given) for the created windows.</dd> 
<dt><b>-x</b><i> num</i></dt> 
<dd>The starting x location of the first xterm</dd> 
<dt><b>-y</b><i> num</i></dt> 
<dd>The starting y location of the first xterm</dd> 
<dt><b>-dx</b><i> num</i></dt> 
<dd>The amount to add in x to the position of each additional xterm</dd> 
<dt><b>-dy</b><i> num</i></dt> 
<dd>The amount to add in y to the position of each additional xterm</dd> 
<dt><b>-wrapx</b><i> num</i></dt> 
<dd>If x is greater than this value, x wraps back around to it's starting value.</dd> 
<dt><b>-wrapy</b><i> num</i></dt> 
<dd>If y is greater than this value, y wraps back around to it's starting value.</dd> 
<dt><b>-wrapdx</b><i> num</i></dt> 
<dd>If a wrap occurs, add this value to x. Typically this is used together with `-wrapy', so that when y returns to zero, x is shifted.</dd> 
<dt><b>-wrapdy</b><i> num</i></dt> 
<dd>If a wrap occurs, add this value to y. Typically this is used together with `-wrapx', so that when x returns to zero, y is shifted.  </dd> 
<dt><b>-termsize</b><i> WIDTHxHEIGHT</i></dt> 
<dd>The width and height (columns and rows) for the xterm that will be started. Note that this is not a full geometry specifcation, as mkxlax handles the window positioning. Default is &quot;80x24&quot;</dd> 
<dt><b>-termopts</b><i> optionstring</i></dt> 
<dd>Additional options to pass on to the xterm. String must be quoted if it contains spaces. Also, you can not use geometry or name options here.</dd> 
<dt><b>-geometry</b><i> geometrystring</i></dt> 
<dd>geometry for the xlax window (NOT the xterms). This is a standard format X11 geometry, e.g. WIDTHxHEIGHT+XOFFSET+YOFFSET.  </dd> 
<dt><b>--</b></dt> 
<dd>Ends option processing (in case a sendString needs to start with a dash).  </dd>
</dl>
<p>If no options are given, the defaults are `-x 0 -y 0 -dx 20 -dy 50 -wrapy 750 -wrapdx 200'</p>
<p>It's possible to provide options that probably don't make any sense. The EXAMPLES section shows a few reasonable usages.</p>
 <h2>LAYOUT CONFIGURATION</h2>
<p>Custom layouts can be added by putting them in the configuration file <i>.mkxlax</i> in your home directory. The file contains lines with a layout name followed by a colon, and then command line options to set for that layout. For example:</p> <pre>  tile: -group tilexlax -dx 510 -wrapx 1000 -wrapdy 345 -geometry +740-2
</pre><p>This creates a layout called &quot;tile&quot;, with those options set. Once this is in your <i>.mkxlax</i> file, you can then run:</p><pre>  mkxlax -layout tile host1 host2 ...
</pre><p>And all of the options associated with &quot;tile&quot; will apply. Note that the config file will override any command-line options which are before the &quot;-layout&quot;; command-line options after the &quot;-layout&quot; will override those in the config file.</p><p>You can also list sendStrings after the options in the layout configuration, so a frequently used list of strings can be accessed with a simple layout. Any additional sendStrings provided on the command line will be added to those found in the layout.</p>

 <h2>EXAMPLES</h2>
<p>This starts up five xterms with the default cascade positioning.</p> <pre>example% mkxlax host1 host2 host3 host4 host5
</pre> <p>If you run more than one group of <i>mkxlax</i> windows, you need different group names, otherwise later xlaxes will find windows from earlier <i>mkxlax</i> commands.</p> <pre>example% mkxlax -group foo: host1 host2 host3
</pre> <p>To lay out tiled, by row:</p> <pre>example% mkxlax -dx 400 -wrapx 1000 -wrapdy 300 host1 host2 ...
</pre> <p>To lay out tiled, by column:</p> <pre>example% mkxlax -dy 300 -wrapy 700 -wrapdx 400 host1 host2 ...
</pre>  <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>To get default host and display number.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$HOME/.mkxlax</i></dt> 
<dd>Layout customization information</dd>
</dl> <h2>BUGS</h2>
<p>Probably something, but nothing that comes to mind.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xterm/">xterm</a>(1), xlax(1)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2007, Thomas A. Fine</p>
