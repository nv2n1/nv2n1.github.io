---
title: "asc_weaponguide(6)"
name: "asc_weaponguide"
section: "6"
letter: "a"
url: "/docs/linux/man/6-asc_weaponguide/"
description: "asc – Advanced Strategic Command weaponguide generator"
---

<p>asc – Advanced Strategic Command weaponguide generator</p> <h2>SYNTAX</h2>
<p><b>asc_weaponguide [<i>options</i>]</b></p> <h2>DESCRIPTION</h2>
<p>This program generates html files that document ASCs units. It is a part of Advanced Strategic Command game.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-c --configfile &lt;string&gt;</b></dt> 
<dd>Use given configuration file</dd> 
<dt><b>-r --verbose &lt;value&gt; (0...10 default=0)</b></dt> 
<dd>Set verbosity level to &lt;value&gt;</dd> 
<dt><b>-d --directory &lt;string&gt;</b></dt> 
<dd>Place all output files in different directory</dd> 
<dt><b>-l --linkdir &lt;string&gt;</b></dt> 
<dd>Relative directory for the menu links</dd> 
<dt><b>-s --set &lt;value&gt; (0... default=0)</b></dt> 
<dd>Only use unitset with given ID</dd> 
<dt><b>-i --image</b></dt> 
<dd>Generate images for units (Linux only)</dd> 
<dt><b>-z --imgsize &lt;value&gt; (0... default=48)</b></dt> 
<dd>Size of unit images</dd> 
<dt><b>-f --framename &lt;string&gt; (default=main)</b></dt> 
<dd>Name of the main frame</dd> 
<dt><b>-t --style &lt;string&gt; (default=../../ug.css)</b></dt> 
<dd>Name of the main pages' stylesheet</dd> 
<dt><b>-m --menustyle &lt;string&gt; (default=asc.css)</b></dt> 
<dd>Name of the menu stylesheet</dd> 
<dt><b>-h --help</b></dt> 
<dd>Display help information</dd> 
<dt><b>-v --version</b></dt> 
<dd>Output version</dd>
</dl> <h2>SEE ALSO</h2>
<p>asc (6) asc_demount (6), asc_makegfx (6), asc_mapedit (6), asc_mount (6),</p> <h2>AUTHORS</h2>
<p>The ASC game is developed by Martin Bickel &lt;bickel@asc-hq.org&gt;. <br/> This man page was written by Bartosz Fenski &lt;fenio@o2.pl&gt; (some parts were grabbed from Michael Moerz's work) for the Debian GNU/Linux distribution (but it may be used by others).</p>
