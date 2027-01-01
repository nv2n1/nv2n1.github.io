---
title: "surfraw-update-path(1)"
name: "surfraw-update-path"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surfraw-update-path/"
description: "surfraw-update-path – updates PATH in shell config files"
---

<p>surfraw-update-path – updates PATH in shell config files</p> <h2>SYNOPSIS</h2>
<pre><code>surfraw-update-path [-add] [-remove] [-check] [-sys] [-all] [-help] [-shell=SHELL]</code></pre><h2>DESCRIPTION</h2>
<p>surfraw-update-path adds the surfraw elvi directory (/usr/lib/surfraw) to your PATH in your shell's config file.</p>
<p>Currently it supports <b>bash</b>, <b>sh</b>, <b>csh</b>, <b>tcsh</b>, <b>ash</b>, <b>dash</b>, <b>ksh</b>, <b>pdksh</b>, <b>zsh</b>, <b>rc</b>, and <b>es</b></p>
<p>Don't forget to login again or source your login files for it to take effect.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-check</b></dt> 
<dd>Checks to see if the surfraw config code is present. This is the default.</dd> 
<dt><b>-add</b></dt> 
<dd>Adds the surfraw config code.</dd> 
<dt><b>-remove</b></dt> 
<dd>Removes the surfraw config code</dd> 
<dt><b>-sys</b></dt> 
<dd>Updates the system-wide shell config instead of the user. Must be done as root.</dd> 
<dt><b>-shell</b>=<i>SHELL</i></dt> 
<dd>Selects the shell to configure. Defaults to the value of the $SHELL environment variable. <p>Currently supported shells are:</p> <p><b>sh</b>, <b>ash</b>, <b>bash</b>, <b>dash</b>, <b>csh</b>, <b>tcsh</b>, <b>ksh</b>, <b>pdksh</b>, <b>zsh</b>, <b>rc</b>, and <b>es</b>.</p> </dd> 
<dt><b>-all</b></dt> 
<dd>Attempts to configure the startup files for all known shells</dd> 
<dt><b>-help</b></dt> 
<dd>Gives a usage message</dd>
</dl> <h2>RETURN VALUE</h2>
<p>-check returns 0 if the surfraw code is present in the file, 1 if it is not found, or 2 on error.</p>
<p>All other options return 0 on success, or 2 on error.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>SHELL</dt> 
<dd>Used to determine which shell to configure, if <b>-shell</b> is not given.</dd> 
<dt>HOME</dt> 
<dd>Used to find users config files.</dd> 
<dt>ENV</dt> 
<dd>Used by posix-compliant shells to specify a startup rc file.</dd> 
<dt>ZDOTDIR</dt> 
<dd>Used to find user config files for zsh. If not set, defaults to HOME.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>surfraw</b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b>ash</b>(1), <b><a href="/docs/linux/man/1-bash/">bash</a></b>(1), <b><a href="/docs/linux/man/1-dash/">dash</a></b>(1), <b><a href="/docs/linux/man/1-csh/">csh</a></b>(1), <b><a href="/docs/linux/man/1-tcsh/">tcsh</a></b>(1), <b><a href="/docs/linux/man/1-ksh/">ksh</a></b>(1), <b>pdksh</b>(1), <b><a href="/docs/linux/man/1-zsh/">zsh</a></b>(1), <b><a href="/docs/linux/man/1-rc/">rc</a></b>(1), <b>es</b>(1)</p> <h2>AUTHOR</h2>
<p>Ian Beckwith &lt;ianb@erislabs.net&gt;</p>
