---

title: "ccze-cssdump(1)"
name: "ccze-cssdump"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ccze-cssdump/"
description: "ccze-cssdump – Dump CCZE color setup into CSS format"
---

<p>ccze-cssdump – Dump CCZE color setup into CSS format</p> <h2>SYNOPSIS</h2>
<pre><code>ccze-cssdump [options]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ccze-cssdump</b> utility, which is a simple tool to dump the color setup of CCZE into Cascading Style Sheet format, to be used later by <b>ccze -h -o</b> <b>cssfile</b>.</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-F, --rcfile <i>rcfile</i><b></b></b></dt> 
<dd>Read <i>rcfile</i> as a configuration file upon startup.</dd> 
<dt><b>-l, --load</b></dt> 
<dd>Load the default configuration files upon startup.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options and exit.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/colorizerc</i>, <i>$HOME/.colorizerc</i></dt> 

</dl>
<p>These files are the default configuration files for <b>colorize</b>, and are parsed by <b>ccze</b> for the sake of full compatibility.</p>
<p><i>/etc/cczerc</i>, <i>$HOME/.cczerc</i></p>
<p>This two are the main configuration files, in which one can change the colors used by the program to his liking. See the comments in the beginning of <i>/etc/cczerc</i> for a description on the files' structure.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ccze/">ccze</a></b>(1)</p> <h2>AUTHOR</h2>
<p>ccze was written by Gergely Nagy &lt;algernon@bonehunter.rulez.org&gt;, based on colorize by Istvan Karaszi &lt;colorize@spam.raszi.hu&gt;.</p>
