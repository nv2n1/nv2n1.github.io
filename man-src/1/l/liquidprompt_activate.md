---
title: "liquidprompt_activate(1)"
name: "liquidprompt_activate"
section: "1"
letter: "l"
url: "/docs/linux/man/1-liquidprompt_activate/"
description: "liquidprompt – A full-featured & carefully designed adaptive prompt for bash & zsh"
---

<p>liquidprompt – A full-featured &amp; carefully designed adaptive prompt for bash &amp; zsh</p> <h2>DESCRIPTION</h2>
<p>Liquid Prompt gives you a nicely displayed prompt with useful information when you need it. It shows you what you need when you need it. You will notice what changes when it changes, saving time and frustration. <br/> You can even use it with your favorite shell – <b><a href="/docs/linux/man/1-bash/">bash</a>(1)</b> or <b><a href="/docs/linux/man/1-zsh/">zsh</a>(1)</b>.</p> <h2>ACTIVATION</h2>
<p>The liquidprompt package has no way to know which users do you want this prompt to be active for. A small script, <b>liquidprompt_activate</b> is included to ease activation of the prompt.</p>
<p>This will set the required environment:</p>

<pre>	* The files <b>~/.bashrc</b> and/or <b>~/.zshrc</b> are modified to load liquidprompt at startup.
	* If no previous <b>~/.config/liquidpromptrc</b> file exists, it will be created.</pre>
<p>So, to get liquidprompt working simply run:</p>

<pre>	user@debian:~$ liquidprompt_activate
	user@debian:~$ source ~/.bashrc</pre>
<p>Be aware that multiple invocations of the <b>liquidprompt_activate</b> command may pollute <b>~/.bashrc</b> and/or <b>~/.zshrc</b> files.</p>
 <h2>FUNCTIONS</h2>
<p>Once liquidprompt has been loaded, you will have 4 new commands available (which are shell functions actually).</p>
<dl> 
<dt><b>liquidprompt_tag tag</b></dt> 
<dd>tag current shell liquidprompt with <i>tag</i>.</dd> 
<dt><b>liquidprompt_OFF</b></dt> 
<dd>use an empty prompt, just the $ mark.</dd> 
<dt><b>liquidprompt_off</b></dt> 
<dd>turn off liquidprompt for this shell.</dd> 
<dt><b>liquidprompt_on</b></dt> 
<dd>turn on liquidprompt for this shell.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>liquidprompt is highly configurable. There are plenty of options regarding style, performance, VCS, et all. <br/> Please take a look at the included README file at <b>/usr/share/doc/liquidprompt/</b> and the file <b>~/.config/liquidpromptrc</b> as well.</p>
 <h2>SEE ALSO</h2>
<p><b>https://liquidprompt.readthedocs.io/</b>, <b><a href="/docs/linux/man/1-bash/">bash</a>(1)</b>, <b><a href="/docs/linux/man/1-zsh/">zsh</a>(1)</b></p>
 <h2>ABOUT</h2>
<p>liquidprompt was originally developed by <b>nojhan &lt;nojhan@nojhan.net&gt;</b>. Visit the source code at <b>https://github.com/nojhan/liquidprompt</b>. <br/> This manpage was written by Arturo Borrero Gonzalez &lt;arturo@debian.org&gt; for the Debian GNU/Linux distribution (but it may be used by others).</p>
