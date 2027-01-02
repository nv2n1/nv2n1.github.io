---
title: "mcx(1)"
name: "mcx"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcx/"
description: "mcx – perform various computations on graphs and matrices"
---

<p>mcx – perform various computations on graphs and matrices</p> <h2>SYNOPSIS</h2>
<pre><code>   mcx &lt;mode&gt; [mode-options] [mode-files]
</code></pre><h2>DESCRIPTION</h2><p><b>mcx</b> implements a variety of computations on graphs and matrices. The first argument to <b>mcx</b> should be a <i>mode</i>, which is a string establishing the type of computation to invoke. Each mode <i>mode</i> is described in the mcx<i>mode</i> manual page. The currently available modes are <b>convert</b>, <b>diameter</b>, <b>clcf</b>, <b>q</b> and <b>ctty</b>. The <b>convert</b> mode is thus described in the <b>mcxconvert</b> manual page.</p>
<p>Invoking <b>mcx</b> without arguments causes it to print out a list of available modes with a short description of the type of command line expected by that mode.</p>
<p>Invoking <b>mcx</b> with just a mode will print out a longer listing of options available for that particular mode. Modes that are able to function normally without arguments can be invoked by adding the <i>--nop</i> argument.</p>
<p>Several options are shared between all <b>mcx</b> modes. Note that these options are specified after the <b>mode</b>. See <b>OPTIONS</b>.</p>
<p>The <b>--version</b> causes <b>mcx</b> to print out version and license information.</p>
<p>Issuing <i>mcx help mode</i> will cause <b>mcx</b> to look for a manual page describing <i>mode</i> and display it if found. This requires that the MANPATH environment variable contains the directory in which the MCL-edge manual pages were installed. This will usually be PREFIX/share<i>,</i> <i>where PREFIX</i> is the path with which the software was configured.</p> <h2>OPTIONS</h2><p>These are options that pertain to all modes. They should be specified <i>after</i> the mode argument.</p>
<p> <br/> <b>-h</b> (<i>synopsis</i>) <br/> <br/> <br/> <b>--help</b> (<i>synopsis</i>) <br/> <br/> <br/> List available options. <br/>
</p>
<p> <br/> <b>--nop</b> (<i>no-op</i>) <br/> Not an option. This option has no effect then to increment the argument count. This can be useful for <b>mcx</b> modes which are able to function without any options. Such a mode typically reads from STDIN, writes to STDOUT, and uses default settings. However, simply specifying a mode without options leads <b>mcx</b> to output a list of available options for that mode. This can be prevented by using the <b>--nop</b> option. <br/>
</p>
<p> <br/> <b>-set</b> (<i>key=val</i>) <br/> Sets the key <b>key</b> to value <b>val</b> in the environment. Some modes allow adjustment of settings in this manner. <br/>
</p>
<p> <br/> <b>-progress</b> &lt;num&gt; (<i>progress interval size</i>) <br/> Defines the interval that defines the progress frequency. <br/>
</p>
<p> <br/> <b>--debug</b> (<i>turn on debugging</i>) <br/> Turn debugging on. <br/>
</p>
<p> <br/> <b>--version</b> (<i>show version</i>) <br/> Show version. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
