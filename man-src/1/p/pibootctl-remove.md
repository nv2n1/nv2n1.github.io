---
title: "pibootctl-remove(1)"
name: "pibootctl-remove"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-remove/"
description: "pibootctl-remove – pibootctl manual"
---

<p>pibootctl-remove – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl remove [-h] [-f] name</code></pre><h2>DESCRIPTION</h2>
<p>Remove a stored boot configuration.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>The name of the boot configuration to remove.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>-f, --force</b></dt> 
<dd>Ignore errors if the named configuration does not exist.</dd>
</dl><h2>USAGE</h2>
<p>The <b>remove</b> command is used to delete a stored boot configuration:</p> 
<pre>$ pibootctl list
+---------+--------+---------------------+
| Name    | Active | Timestamp           |
|---------+--------+---------------------|
| 720p    | x      | 2020-03-10 11:33:24 |
| default |        | 2020-03-10 11:32:12 |
| dpi     |        | 2020-02-01 15:46:48 |
| gpi     |        | 2020-02-01 16:13:02 |
+---------+--------+---------------------+
$ sudo pibootctl remove gpi
$ pibootctl list
+---------+--------+---------------------+
| Name    | Active | Timestamp           |
|---------+--------+---------------------|
| 720p    | x      | 2020-03-10 11:33:24 |
| default |        | 2020-03-10 11:32:12 |
| dpi     |        | 2020-02-01 15:46:48 |
+---------+--------+---------------------+
</pre>
<p>If, for scripting purposes, you wish to ignore the error in the case the specified stored configuration does not exist, use the <i>--force</i> option:</p> 
<pre>$ pibootctl rm foo
unknown configuration foo
$ pibootctl rm -f foo
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
