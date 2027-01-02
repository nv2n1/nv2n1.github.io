---
title: "glassgui(1)"
name: "glassgui"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glassgui/"
description: "glassgui – Single-stream GUI front-end for the glasscoder(1) audio encoder"
---

<p>glassgui – Single-stream GUI front-end for the <b>glasscoder</b>(1) audio encoder</p>

 <h2>SYNOPSIS</h2>
<pre><code>glassgui [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>glassgui</b>(1) is a GUI front end for a single instance of the <b>glasscoder</b>(1) audio encoder. It provides a convenient and discoverable means for creating and saving <b>glasscoder</b>(1) invocations as well as an instance management system for saving multiple sets of configurations on the local system.</p>

<p>For a GUI front-end that is capable of managing dozens of <b>glasscoder</b>(1) instances simultaneously, see <b>glasscommander</b>(1).</p>

 <h2>OPTIONS</h2>
<p><b>--autostart</b></p> 

<p>Start encoding immediately upon startup.</p>

 
<p><b>--delete-instance=</b><i>name</i></p> 

<p>Delete the <i>name</i> instance from storage and then exit.</p>

 
<p><b>--instance-directory=</b><i>dir</i></p> 

<p>Use <i>dir</i> as the location for storing instance data. Default value is <b>$HOME/.glassgui</b>.</p>

 
<p><b>--instance-name=</b><i>name</i></p> 

<p>Load and save settings from/to the <i>name</i> instance.</p>

 
<p><b>--list-instances</b></p> 

<p>Print the list of saved instances to standard output and then exit.</p>

 

 <h2>AUTHOR</h2>
<p>Fred Gleason &lt;fredg@paravelsystems.com&gt;</p>

 <h2>SEE ALSO</h2>
<p><b>glasscoder</b>(1), <b>glasscommander</b>(1)</p>

 <h2>AUTHOR</h2>
<p><b>Fred Gleason</b> &lt;fredg@paravelsystems.com&gt;</p>
<p>Application Author</p>
