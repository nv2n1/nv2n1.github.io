---
title: "clm(1)"
name: "clm"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clm/"
description: "clm – perform various computations on graphs and clusterings"
---

<p>clm – perform various computations on graphs and clusterings</p> <h2>SYNOPSIS</h2>
<pre><code>   clm &lt;mode&gt; [mode-options] [mode-files]
</code></pre><h2>DESCRIPTION</h2><p><b>clm</b> implements a variety of computations on graphs and clusterings. The first argument to <b>clm</b> should be a <i>mode</i>, which is a string establishing the type of computation to invoke. Each mode <i>mode</i> is described in the clm<i>mode</i> manual page. The currently available modes are <b>clm dist</b>, <b>clm info</b>, <b>clm meet</b>, <b>clm mate</b>, <b>clm close</b>, <b>clm order</b>, <b>clm imac</b>, <b>clm vol</b>, and <b>clm residue</b>. The <b>dist</b> mode is thus described in the <b>clmdist</b> manual page.</p>
<p>Invoking <b>clm</b> without arguments causes it to print out a list of available modes with a short description of the type of command line expected by that mode.</p>
<p>Invoking <b>clm</b> with just a mode will print out a longer listing of options available for that particular mode. Modes that are able to function normally without arguments can be invoked by adding the <i>--nop</i> argument.</p>
<p>Several options are shared between all <b>clm</b> modes. Note that these options are specified after the <b>mode</b>. See <b>OPTIONS</b>.</p>
<p>The <b>--version</b> option causes <b>clm</b> to print out version and license information.</p>
<p>Issuing <i>clm help mode</i> will cause <b>clm</b> to look for a manual page describing <i>mode</i> and display it if found. This requires that the MANPATH environment variable contains the directory in which the MCL-edge manual pages were installed. This will usually be PREFIX/share<i>,</i> <i>where PREFIX</i> is the path with which the software was configured.</p> <h2>OPTIONS</h2><p>These are options that pertain to all modes. They should be specified <i>after</i> the mode argument.</p>
<p> <br/> <b>-h</b> (<i>synopsis</i>) <br/> <br/> <br/> <b>--help</b> (<i>synopsis</i>) <br/> <br/> <br/> List available options. <br/>
</p>
<p> <br/> <b>--nop</b> (<i>no-op</i>) <br/> Not an option. This option has no effect then to increment the argument count. This can be useful for <b>clm</b> modes which are able to function without any options. Such a mode typically reads from STDIN, writes to STDOUT, and uses default settings. However, simply specifying a mode without options leads <b>clm</b> to output a list of available options for that mode. This can be averted by using the <b>--nop</b> option. <br/>
</p>
<p> <br/> <b>-set</b> key=val (<i>set key-value pair</i>) <br/> Sets the key <b>key</b> to value <b>val</b> in the environment. Some modes allow adjustment of settings in this manner. <br/>
</p>
<p> <br/> <b>-debug</b> &lt;int&gt; (<i>set debug level/flags</i>) <br/> <br/> <br/> <b>--debug</b> (<i>turn default debugging on</i>) <br/> <br/> <br/> <b>--test</b> (<i>turn default testing on</i>) <br/> <br/> <br/> The first two turn on debugging, the last is for testing. The effect of these options is otherwise undocumented. <br/>
</p>
<p> <br/> <b>--progress</b> (<i>enable progress reporting</i>) <br/> This will enable some kind of progress reporting, by writing to STDERR. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
