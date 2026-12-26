---

title: "alsatplg(1)"
name: "alsatplg"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alsatplg/"
description: "alsatplg – ALSA Topology Compiler"
---

<p>alsatplg - ALSA Topology Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>alsatplg &lt;options&gt; [command]</code></pre><h2>DESCRIPTION</h2>
<p>alsatplg (ALSA Topology compiler) is a program to compile topology configuration file to the binary file for the kernel drivers.</p>
<p>Current audio drivers typically hard code topology information in the driver sources: This tightly couples the audio driver to the development board making it time consuming to modify a driver to work on a different devices. The driver is also tightly coupled to the DSP firmware version meaning extra care is needed to keep the driver and firmware version in sync. New firmware features also mean driver updates.</p>
<p>The ALSA topology project removes the need for re-writing or porting audio drivers to different devices or different firmwares: Drivers have no hard coded topology data meaning a single driver can be used on different devices by updating the topology data from the file system. Firmware updates can be pushed without having to update the drivers. The new firmware just needs to include an updated topology file describing the update.</p> <h2>OPTIONS</h2>
<p>Available options:</p> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>this help</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>show the utility version and versions of used libraries</dd> 
<dt><b><b>-c</b>, <b>--compile</b> <i>FILE</i></b></dt> 
<dd>source configuration file for the compilation</dd> 
<dt><b><b>-d</b>, <b>--decode</b> <i>FILE</i></b></dt> 
<dd>source binary topology file for the decode</dd> 
<dt><b><b>-n</b>, <b>--normalize</b> <i>FILE</i></b></dt> 
<dd>parse and save the configuration file in the normalized format</dd> 
<dt><b><b>-u</b>, <b>--dump</b> <i>FILE</i></b></dt> 
<dd>parse and save the configuration file in the specified format</dd> 
<dt><b><b>-o</b>, <b>--output</b> <i>FILE</i></b></dt> 
<dd>output file</dd> 
<dt><b><b>-v</b>, <b>--verbose</b> <i>LEVEL</i></b></dt> 
<dd>set verbose level</dd> 
<dt><b><b>-s</b>, <b>--sort</b></b></dt> 
<dd>sort the configuration identifiers (set for normalization)</dd> 
<dt><b><b>-x</b>, <b>--nocheck</b></b></dt> 
<dd>save the configuration without additional integrity check</dd> 
<dt><b><b>-z</b>, <b>--dapm-nosort</b></b></dt> 
<dd>do not sort DAPM graph items (like in version 1.2.1-)</dd>
</dl>
<h2>FILES</h2>
<p>The master topology files for each supported sound card are in <b>/usr/share/alsa/topology</b>.</p>
<p>For example, the master use case file for the <i>broadwell</i> card is in <b>/usr/share/alsa/topology/broadwell/broadwell.conf</b>, this file describes the audio hardware for the driver.</p>
<p>For more details on the syntax of UCM files, see the alsa-lib source code: &lt;http://git.alsa-project.org/?p=alsa-lib.git;a=blob;f=src/topology/parser.c&gt;</p> <h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd>Topology Interface: &lt;http://www.alsa-project.org/alsa-doc/alsa-lib/group__topology.html&gt;</dd>
</dl><h2>BUGS</h2>
<p>None known.</p> <h2>Author</h2>
<p>Jaroslav Kysela &lt;perex@perex.cz&gt;</p> <h2>Copyright</h2>
<p>GPLv2+</p>
