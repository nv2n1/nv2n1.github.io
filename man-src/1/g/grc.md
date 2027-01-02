---
title: "grc(1)"
name: "grc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grc/"
description: "grc – frontend for generic colouriser grcat(1)"
---

<p>grc – frontend for generic colouriser <b>grcat</b>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>grc [options] command [args]</code></pre><h2>DESCRIPTION</h2>
<p><b>grc</b> will execute command <i>command</i> with optional parameters <i>[args]</i> piping its stdout or stderr into <b>grcat</b>, with appropriate configuration file.</p>
<p>Configuration file for <b>grc</b> is determined by /etc/grc.conf file.</p>
<p>Format of /etc/grc.conf: each entry consists of 2 lines, between entries there can be any number of empty lines or lines beginning with # (comments)</p>
<p>First line is regular expression, second line the name of configuration file for <b>grcat</b>.</p>
<p>Configuration file after the first regular expression matching <i>command [args]</i> will be passed to <b>grcat</b> as its configuration file</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version.</dd> 
<dt><b>-e --stderr</b></dt> 
<dd>Redirect error output. Unless <b>-s</b> is selected as well, this cancels redirection of standard output via <b>grcat</b></dd> 
<dt><b>-s --stdout</b></dt> 
<dd>Redirect standard output. Used to redirect standard output together with <b>--stderr</b> option.</dd> 
<dt><b>--colour=x</b></dt> 
<dd>x is one of <i>on</i> <i>off</i> <i>auto</i> <p><b>--colour=on</b> will colourise (default)</p> <p><b>--colour=off</b> will just execute <i>command</i> without colourising.</p> <p><b>--colour=auto</b> will test if standard output is a tty, and colourise only when it is.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>grcat</b>(1)</p> <h2>AUTHOR</h2>
<p>Written by Radovan Garabík &lt;garabik @ kassiopeia.juls.savba.sk&gt;</p>
