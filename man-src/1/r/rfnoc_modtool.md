---
title: "rfnoc_modtool(1)"
name: "rfnoc_modtool"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rfnoc_modtool/"
description: "rfnoc_modtool – RFNoC OOT module management tool"
---

<p>rfnoc_modtool – RFNoC OOT module management tool</p>
 <h2>DESCRIPTION</h2>
<p>Create and manage RFNoC OOT modules.</p>

 <h2>SYNOPSIS</h2>
<pre><code>rfnoc_modtool [COMMAND] [OPTIONS]</code></pre><h2>COMMANDS</h2>
<p>Run rfnoc_modtool COMMAND --help for more information on a specific command.</p>

<dl> 
<dt>create</dt> 
<dd>Create a new RFNoC OOT module.</dd> 
<dt>add</dt> 
<dd>Add a new block to an existing RFNoC OOT module.</dd> 
<dt>add-gr-oot</dt> 
<dd>Add GNU Radio OOT Module.</dd> 
<dt>add-gr-block</dt> 
<dd>Add GNU Radio block to an existing GNU Radio OOT module.</dd> 
<dt>add-grc</dt> 
<dd>Add GNU Radio GRC bindings for an existing block in this RFNoC OOT module.</dd> 
<dt>make-yaml</dt> 
<dd>YAML Creation Wizard -- Generate an RFNoC block YAML descriptor file based on user input.  </dd>
</dl> <h2>CREATING NEW MODULES</h2>
<p>When running rfnoc_modtool create, a new directory will be created that contains the necessary files for a new RFNoC OOT module. This directory will only contain boilerplate code, and the user will need to add their own blocks to the module.</p>
<p>By calling 'rfnoc_modtool add-gr-oot', the user can add a GNU Radio OOT module inside the RFNoC OOT module.</p>
 <h2>ADDING BLOCKS</h2>
<p>When running rfnoc_modtool add, a new block will be added to an existing RFNoC OOT module. This requires previously having run rfnoc_modtool create to create the module.</p>
<p>Note that in order for 'rfnoc_modtool add' to succeed, the user must provide a block descriptor file in YAML format. This file describes the block and its parameters. The user can create this file manually, or use the YAML Creation Wizard by running rfnoc_modtool make-yaml. The wizard will prompt the user for the necessary information to create a valid YAML file.</p>
<p>Once blocks have been created, the user can add native GNU Radio blocks to enable more precise control over RFNoC blocks from GNU Radio by running 'rfnoc_modtool add-gr-block'.</p>
<p>To add GNU Radio GRC bindings for the blocks, call 'rfnoc_modtool add-grc'.</p>

 <h2>EXAMPLES</h2> <h3>Create a new RFNoC OOT module called filter</h3>
<pre>rfnoc_modtool create filter
cd rfnoc-filter
</pre>
 <h3>Use the YAML Creation Wizard to create a block descriptor file</h3>
<pre>rfnoc_modtool make-yaml
</pre>
 <h3>After editing the fir.yml file to describe the FIR filter block, add a block called fir to the filter module</h3>
<pre>rfnoc_modtool add fir
</pre>
 <h3>Now add a GNU Radio OOT module</h3>
<pre>rfnoc_modtool add-gr-oot
</pre>
 <h3>Add a GNU Radio block to the filter module to control the FIR RFNoC block (e.g., for better integration into the GNU Radio filter design tool)</h3>
<pre>rfnoc_modtool add-gr-block --gr-blockname rfnoc_fir fir
</pre>
 <h3>Expose this new block into GRC</h3>
<pre>rfnoc_modtool add-grc --binding-type native fir
</pre>

 <h2>SEE ALSO</h2>
<p>UHD documentation: <b>http://files.ettus.com/manual/</b></p>
<p>GR-UHD documentation: <b>http://gnuradio.org/doc/doxygen/page_uhd.html</b></p>
<p>Other UHD programs:</p>
<p>rfnoc_image_builder(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Martin Braun.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2015-2022 Ettus Research, A National Instruments Brand</p>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
