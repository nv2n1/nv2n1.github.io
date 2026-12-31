---
title: "accton(8)"
name: "accton"
section: "8"
letter: "a"
url: "/docs/linux/man/8-accton/"
description: "accton – turns process accounting on or off"
---

<p>accton – turns process accounting on or off</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>accton</b></dt> 
<dd>[<i>OPTION</i>] on<b>|</b>off<b>|</b>filename</dd> 
<dt><b>accton</b></dt> 
<dd>[ <b>-V</b> | <b>--version</b> ] [ <b>-h</b> | <b>--help</b> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p><b>accton</b> <i>filename</i> turns on process accounting.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Print the version number of <b>ac</b> to standard output and quit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Prints the usage string and default locations of system files to standard output and exits.</dd> 
<dt><b>on</b></dt> 
<dd>Turns on process accounting using the default accounting file name.</dd> 
<dt><b>off</b></dt> 
<dd>Turns off process accounting.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>acct</i></dt> 
<dd>The system wide process accounting file. See <b><a href="/docs/linux/man/5-acct/">acct</a></b>(5) (or <b>pacct</b>(5)) for further details.</dd>
</dl> <h2>AUTHOR</h2>
<p>The GNU accounting utilities were written by Noel Cragg &lt;noel@gnu.ai.mit.edu&gt;. The man page was adapted from the accounting texinfo page by Susan Kleinmann &lt;sgk@sgk.tiac.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-acct/">acct</a></b>(5), <b><a href="/docs/linux/man/1-ac/">ac</a></b>(1)</p>
