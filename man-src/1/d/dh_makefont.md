---
title: "dh_makefont(1)"
name: "dh_makefont"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_makefont/"
description: "dh_makefont – Debian Font packaging helper"
---

<p>dh_makefont – Debian Font packaging helper</p>
 <h2>SYNOPSIS</h2>
<pre><code>dh_makefont [-h, --help] [-c,--copyright &lt;type&gt;] [-p,--package &lt;name[_version]&gt;] [--maint MAINT] [-u,--upstream UPSTREAMURL] font_folder</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_makefont</b> is a wrapper for the <b>dh_make</b> command to convert regular font source packages into one formatted according to the requirements of the Debian Policy.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the name, version, available options and authors, and exit successfully.</dd> 
<dt><b>-c</b>, <b>--copyright </b><i>license</i></dt> 
<dd>Use <i>license</i> in copyright file for the package. <i>license</i> can be one of apache|artistic|bsd|gpl|gpl2|gpl3|lgpl|lgpl2|lgpl3|x11.</dd> 
<dt><b>-p</b>, <b>--package </b><i>name[_version]</i></dt> 
<dd>Force package name to be <i>name</i>. If <i>name_version</i> is given this will set version number of package bypassing the directory checking.</dd> 
<dt><b>--maint </b>maintainer</dt> 
<dd>Override the default name of the maintainer from &quot;<b>Debian Fonts Task Force</b>&quot; to <i>maintainer</i>. to *Debian Fonts Task Force*. <i>maintainer</i> should be in the form <i>Maintainer Name &lt;maint.email&gt;</i></dd> 
<dt><b>-u</b>, <b>--upstream </b><i>url</i></dt> 
<dd>Set the url from where the fonts were downloaded from to <i>url</i>. This url will be used in the following fields: <i>Homepage:</i> field of the control file and <i>Source:</i> field of the copyright file</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the version number of program and exit.</dd> 
<dt><i>font_folder</i></dt> 
<dd>This is the name of the folder in which you have extracted the fonts. Rules for folder name are same as <b>dh_make</b>. If you didn't give proper name <b>dh_make</b> will fail.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment settings are used by <b>dh_makefont</b>:</p>
<dl> 
<dt><b>DEBEMAIL</b></dt> 
<dd>Email address to use in control and changelog entries.</dd> 
<dt><b>DEBFULLNAME</b></dt> 
<dd>You full name, eg &quot;John Doe&quot; which will appear in the control and changelog entries.  </dd>
</dl> <h2>BUGS</h2>
<p>If the package name has a hyphen '-' in it then <b>dh_makefont</b> will mess up the package naming.</p> <h2>SEE ALSO</h2>
<p><b>dh_make</b>(1),<b><a href="/docs/linux/man/1-dh/">dh</a></b>(1)</p>
