---
title: "cups-genppdupdate(8)"
name: "cups-genppdupdate"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cups-genppdupdate/"
description: "cups-genppdupdate – update CUPS+Gutenprint PPD files"
---

<p>cups-genppdupdate – update CUPS+Gutenprint PPD files</p> <h2>SYNOPSIS</h2>
<pre><code>cups-genppdupdate [-h] [-n] [-N] [-q | -v] [-s ppd-directory] [-s output-directory] [PPD-FILES or QUEUES...]</code></pre><h2>DESCRIPTION</h2>
<p><b>cups-genppdupdate</b> regenerates the <i>Gutenprint</i> PPD files in use by CUPS, using the PPD files under <i>/usr/share/cups/model/gutenprint</i> as templates. The new PPD file replaces the old PPD file under <i>/etc/cups/ppd</i>, but all the options set in the old PPD will be merged into the new PPD, provided that they are still valid in the new file.</p>
<p>If no files or queue names are specified, <b>cups-genppdupdate</b> updates all Gutenprint PPD files in <i>/etc/cups/ppd</i>. Otherwise, <b>cups-genppdupdate</b> updates all files or queues listed on the command line.</p>
<p><b>cups-genppdupdate</b> does not update PPD files from Gimp-Print 4.2 or earlier.</p>
<p><b>cups-genppdupdate</b> does <b>not</b> restart cupsd. cupsd will need manually reloading (or send SIGHUP) once <b>cups-genppdupdate</b> has completed.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show a help message.</dd> 
<dt><b>-n</b></dt> 
<dd>No action. The program will run, but the old PPD files will not be replaced.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet mode. No messages will be issued, apart from errors.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose mode. More informative messages will be issued. Note that extremely verbose output may be turned on by setting $debug=1 in the source, but this output will not be of use to the average user.</dd> 
<dt><b>-s <i>ppd-directory</i></b></dt> 
<dd>Use <i>ppd-directory</i> as the base directory to read PPD files from. By default, the base directory is <i>/usr/share/cups/model/gutenprint</i>. Under this directory, the PPD files are located in subdirectories according to language code and territory.</dd> 
<dt><b>-o <i>output-directory</i></b></dt> 
<dd>Place updated PPD files in <i>output-directory</i>. By default, this is the same as the input directory.</dd> 
<dt><b>-N</b></dt> 
<dd>Reset all options to their defaults (do not merge options from the current PPD file)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-cups-genppd/">cups-genppd</a></b>(8), <b>cups-genppdconfig</b>(8), CUPS Software Administrators Manual, http://localhost:631/documentation.html</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2002-2006 Roger Leigh (rleigh@debian.org) and Robert Krawitz (rlk@alum.mit.edu)</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License, version 2, as published by the Free Software Foundation.</p>
<p>This manual page was written by Roger Leigh (rleigh@debian.org).</p>
