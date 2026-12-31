---

title: "irsimsend(1)"
name: "irsimsend"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irsimsend/"
description: "irsimsend – Send simulated IR data."
---

<p><b>irsimsend</b> - Send simulated IR data.</p> <h2>SYNOPSIS</h2>
<p>irsimsend [-k keysym |-l listfile ] [other options] &lt;file&gt;</p><p>irsimsend [-v |-h]</p><p>irsimsend &lt;configfile&gt;</p><h2>DESCRIPTION</h2>
<p><b>irsimsend</b> is a simple test tool which given a lircd configuration file will send all keys defined in that file, the keys listed in another file or a symbol defined on the command line.</p>
<p>The program uses the file driver to log all sent data (pulses/spaces durations) into a file 'simsend.out'. The symbols sent are printed on stdout.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c, --count</b> &lt;<i>count</i>&gt;</dt> 
<dd>Repeat each sent signal &lt;count&gt; times.  </dd> 
<dt><b>-U, --plugindir</b><b> &lt;</b><i>path</i>&gt;</dt> 
<dd>Load drivers from <i>path</i>, a ':' separated search path similar to $PATH.  </dd> 
<dt><b>-l,--listfile</b> &lt;<i>path</i>&gt;</dt> 
<dd>Send symbols listed in file instead of just the symbols in the config file. The file could either be listing a single key symbol per line, or have a complete code string like <i>000000000000a123 01 KEY_POWER brand</i> on each line.  </dd> 
<dt><b>-k</b>, <b>--keysym</b></dt> 
<dd>Send a single key symbol defined in <i>file</i>.  </dd> 
<dt><b>-s</b>, <b>--start-space</b> &lt;<i>useconds</i>&gt;</dt> 
<dd>Send an initial space before sending data.   </dd> 
<dt><b>-v</b> , <b>--version</b></dt> 
<dd>Print version and exit.  </dd> 
<dt><b>-h</b> , <b>--help</b></dt> 
<dd>Print help message.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.cache/irsimsend.log</b></dt> 
<dd>Debug log. Setting the XDG_CACHE_HOME environment variable relocates this file to $XDG_CACHE_HOME/irsimsend.log. The amount of logging respects the LIRC_LOGLEVEL environment variable, defaulting to the debug value in the[lircd] section of lirc_options.conf.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation for <b>lirc</b> is maintained as html pages. They are located under html/ in the documentation directory.</p>
