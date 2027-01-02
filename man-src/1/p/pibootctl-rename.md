---
title: "pibootctl-rename(1)"
name: "pibootctl-rename"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pibootctl-rename/"
description: "pibootctl-rename – pibootctl manual"
---

<p>pibootctl-rename – pibootctl manual</p> <h2>SYNOPSIS</h2>
<pre><code>pibootctl rename [-h] [-f] name to</code></pre><h2>DESCRIPTION</h2>
<p>Rename a stored boot configuration.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>name</b></dt> 
<dd>The name of the boot configuration to rename.</dd>
</dl><dl> 
<dt><b>to</b></dt> 
<dd>The new name of the boot configuration.</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief help page for the command.</dd>
</dl><dl> 
<dt><b>-f, --force</b></dt> 
<dd>Overwrite the target configuration, if it exists.</dd>
</dl><h2>USAGE</h2>
<p>The <b>rename</b> command can be used to change the name of a stored boot configuration:</p> 
<pre>$ pibootctl ls
+---------+--------+---------------------+
| Name    | Active | Timestamp           |
|---------+--------+---------------------|
| 720p    | x      | 2020-03-10 11:33:24 |
| default |        | 2020-03-10 11:32:12 |
| dpi     |        | 2020-02-01 15:46:48 |
+---------+--------+---------------------+
$ sudo pibootctl rename default foo
$ pibootctl ls
+------+--------+---------------------+
| Name | Active | Timestamp           |
|------+--------+---------------------|
| 720p | x      | 2020-03-10 11:33:24 |
| dpi  |        | 2020-02-01 15:46:48 |
| foo  |        | 2020-03-10 11:32:12 |
+------+--------+---------------------+
</pre>
<p>As with save, any characters permitted in a filename are permitted in the new destination name.</p>
<p>If you wish to rename a configuration such that it overwrites an existing configuration you will need to use the <i>--force</i> option:</p> 
<pre>$ sudo pibootctl load default
$ sudo pibootctl save foo
$ pibootctl ls
+---------+--------+---------------------+
| Name    | Active | Timestamp           |
|---------+--------+---------------------|
| 720p    |        | 2020-03-10 11:33:24 |
| default | x      | 2020-03-10 11:32:12 |
| dpi     |        | 2020-02-01 15:46:48 |
| foo     | x      | 2020-03-10 11:32:12 |
+---------+--------+---------------------+
$ sudo pibootctl mv foo default
[Errno 17] File exists: 'default.zip'
$ sudo pibootctl mv -f foo default
</pre>
<h2>AUTHOR</h2>
<p>Dave Jones</p> <h2>COPYRIGHT</h2>
<p>2019-2020 Dave Jones</p>
