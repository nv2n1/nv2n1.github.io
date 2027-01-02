---
title: "pfsout(1)"
name: "pfsout"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsout/"
description: "pfsout – Read pfs frames from stdin and write them in the format determined by the extension of the file name"
---

<p>pfsout – Read pfs frames from stdin and write them in the format determined by the extension of the file name</p> <h2>SYNOPSIS</h2>
<pre><code>pfsout pfsout &lt;file&gt; [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>This command can be used to write pfs frames piped to standard input in one of the several recognized formats. The proper format is determined by the extension of the give file name. To get a list of recognized formats and extensions, execute:</p>
<p> <br/> pfsin --help</p>
<p>This command is a front-end for pfsout* programs for writing images: pfsoutrgbe, pfsoutexr, etc. Based on the file extension, appropriate program is executed. If two different file format are given as parameters, two different program for writing images are executed. Additional options starting with dash '-' can be passed to pfsout* programs. The following rules apply for passing the options: the options given before any image file name (or %d pattern) are passed to all pfsout* programs. Options given after image file name are only passed to the program executed for that file(s). Note also that all option that take an argument (except <b>--frames</b>) must given in the form <i>--option=value</i>, that is without a space between an option and its argument.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt> <br/> pfsin memorial.tiff | pfsout memorial.hdr</dt> 
<dd> <p>Converts from one HDR format to another</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1)</p> <h2>BUGS</h2>
<p>This command currently does not handle multiple frames given with a %d pattern in case of LDR formats: JPEG, PNG, PNM.</p>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
