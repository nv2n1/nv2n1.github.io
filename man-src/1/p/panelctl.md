---

title: "panelctl(1)"
name: "panelctl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-panelctl/"
description: "panelctl – remote control for set-top boxes"
---

<p>panelctl – remote control for set-top boxes</p> <h2>SYNOPSIS</h2>
<pre><code>panelctl [OPTION...] &lt;channel|command&gt;</code></pre><h2>DESCRIPTION</h2>
<p>AV/C panelctl - change channels on, or issue commands to, a firewire AV device</p>
<dl> 
<dt><b>-c</b>, <b>--commands</b></dt> 
<dd>Print command list (requires a dummy argument)</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Debug mode</dd> 
<dt><b>-g</b>, <b>--guid</b>=<i>GUID</i></dt> 
<dd>Specify GUID for the STB to control</dd>
</dl>
<p><b>-n</b>, <b>--swversion</b>=<i>SW_VERSION</i> Specify sofware version of STB</p>
<dl> 
<dt><b>-s</b>, <b>--specid</b>=<i>SPEC_ID</i></dt> 
<dd>Specify spec_id of STB to control</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Produce verbose output</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
<p>This program is mostly useful for a firewire tuner or set-top box with an AV interface. Use it to issue a command (panelctl &lt;command&gt;) or to change channels on the tuner (panelctl &lt;channel&gt;). To get a list of legal commands, use the <b>--commands</b> switch.</p>
<p>By default, panelctl will control the first Motorola STB on the firewire chain. This will only work with some Motorola STBs. To control any other STB, or to control multiple STBs, specify the GUID or both the spec_id and software version for the desired STB. This can be found out by running &quot;panelctl <b>-v</b> <b>-g</b> 1 1&quot;. Because there won't be a STV with GUID of 1, it will run through all possible devices and print the info for each one. Once the GUID, or the spec_id and sw_version of the desired device has been learned, it can be used in following commands, e.g. &quot;panelctl <b>-g</b> 0x123456 666&quot;. Generally, it will be a better approach to use guid, since this will be unique to each STB.</p>
<p>By: Stacey D. Son, John Woodell, Dan Dennedy, and Jerry Fiddler Copyright (C) 2004-2009</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>panelctl</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>panelctl</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info panelctl</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
