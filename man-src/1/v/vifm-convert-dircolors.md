---
title: "vifm-convert-dircolors(1)"
name: "vifm-convert-dircolors"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vifm-convert-dircolors/"
description: "vifm-convert-dircolors – converts ls colorscheme to vifm colorscheme"
---

<p>vifm-convert-dircolors – converts ls colorscheme to vifm colorscheme</p> <h2>SYNOPSIS</h2>
<pre><code>vifm-convert-dircolors [-h|--help] [-e|--environment] [-r|--human-readable] [dircolors_file]</code></pre><h2>DESCRIPTION</h2>
<p>Converts ls file highlighting configuration (dircolors) into set of vifm highlight commands. Outputs results to standard output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Displays brief help message.</dd> 
<dt><b>-e, --environment</b></dt> 
<dd>Instructs the script to use <b>$LS_COLORS</b> environment variable instead of data from file or standard input stream.</dd> 
<dt><b>-r, --human-readable</b></dt> 
<dd>Output patterns on separate lines.</dd> 
<dt><b>dircolors_file</b></dt> 
<dd>Converting of colorscheme file only.</dd>
</dl>
<p>When both <b>--environment</b> option and <b>dircolors_file</b> are absent, standard input stream is read.</p> <h2>EXAMPLES</h2>
<p>Parse <b>$LS_COLORS</b> and append results of conversion to <i>~/.config/vifm/colors/Default.vifm</i>:</p>

<pre><b>
    vifm-convert-dircolors -e &gt;&gt; ~/.config/vifm/colors/Default.vifm</b>
</pre>
<p>Parse <i>/etc/DIR_COLORS</i> and store results of conversion to <i>~/.config/vifm/colors/ls-based.vifm</i>:</p>

<pre><b>
    vifm-convert-dircolors /etc/DIR_COLORS &gt; ~/.config/vifm/colors/ls-based.vifm</b>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dircolors/">dircolors</a></b>(1), <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1), <b>vifm</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by xaizek &lt;xaizek@posteo.net&gt;.</p>
