---
title: "dvdcpy(1)"
name: "dvdcpy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvdcpy/"
description: "dvdcpy – copy selected data from dvd"
---

<p>dvdcpy – copy selected data from dvd</p> <h2>SYNOPSIS</h2>
<pre><code>dvdcpy [-hm] [-o output] [-t title] device</code></pre><h2>DESCRIPTION</h2>
<p><b>dvdcpy</b> copies the selected titles and/or menu structure of a DVD inserted into <i>device</i>. The DVD does not have to be mounted. The options are as follows:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage and quit.</dd> 
<dt><b>-m, --menu</b></dt> 
<dd>Selects menu structure for copy.</dd> 
<dt><b>-o, --output </b><i>output</i></dt> 
<dd>Saves result into directory <i>output</i>. If not specified, default name is backup. The directory is created as needed.</dd> 
<dt><b>-t, --title </b><i>title</i></dt> 
<dd>Selects title number <i>title</i> for copy.</dd>
</dl> <h2>AUTHORS</h2>
<p>Manual page by Marc Espie, Olivier Rolland</p>
