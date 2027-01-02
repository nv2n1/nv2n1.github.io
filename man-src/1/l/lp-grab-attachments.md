---
title: "lp-grab-attachments(1)"
name: "lp-grab-attachments"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-grab-attachments/"
description: "grab-attachments – downloads attachments from a Launchpad bug"
---

<p>grab-attachments – downloads attachments from a Launchpad bug</p> <h2>SYNOPSIS</h2>
<pre><code>grab-attachments [options] bug-number...
grab-attachments -h</code></pre><h2>DESCRIPTION</h2>
<p><b>grab-attachments</b> is a script to download all attachments from a Launchpad bug report or bug reports with a source package or project task into a directory named after the bug e.g. bug-1.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for grab-attachments:</p>
<dl> 
<dt><i>bug-number</i></dt> 
<dd>Specifies the Launchpad bug number that the script should download attachments from.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a help message and exit.</dd> 
<dt><b>-l <i>INSTANCE</i>, <b>--lpinstance</b>=<i>INSTANCE</i></b></dt> 
<dd>Use the specified instance of Launchpad (e.g. &quot;staging&quot;), instead of the default of &quot;production&quot;.</dd> 
<dt><b>--no-conf</b></dt> 
<dd>Do not read any configuration files, or configuration from environment variables.</dd> 
<dt><b>-d</b>, <b>--duplicates</b></dt> 
<dd>Download attachments from duplicates too.</dd> 
<dt><b>-p <i>SRCPACKAGE</i>, <b>--package</b>=<i>SRCPACKAGE</i></b></dt> 
<dd>Download attachments from all bugs with an open task for this source package.</dd> 
<dt><b>-P <i>PROJECT</i>, <b>--project</b>=<i>PROJECT</i></b></dt> 
<dd>Download attachments from all bugs with an open task for this project.</dd> 
<dt><b>-D</b>, <b>--descriptions</b></dt> 
<dd>Also download bug descriptions as Description.txt.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>lp-grab-attachments</b> was written by Daniel Holbach and this manual page was written by Jonathan Patrick Davies.</p>
<p>Both are released under the GNU General Public License, version 3.</p>
