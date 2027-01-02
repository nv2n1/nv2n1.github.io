---
title: "xclbinutil(1)"
name: "xclbinutil"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xclbinutil/"
description: "xclbinutil – inspect, modify, and validate XCLBIN files"
---

<p>xclbinutil – inspect, modify, and validate XCLBIN files</p> <h2>DESCRIPTION</h2>
<p>This utility operates on a xclbin produced by v++.</p> <h3>For example:</h3>
<dl> 
<dt>1) Reporting xclbin information</dt> 
<dd>: xclbinutil <b>--info</b> <b>--input</b> binary_container_1.xclbin</dd>
<dd>2) Extracting the bitstream image: xclbinutil <b>--dump-section</b> BITSTREAM:RAW:bitstream.bit <b>--input</b> binary_container_1.xclbin 3) Extracting the build metadata : xclbinutil <b>--dump-section</b> BUILD_METADATA:HTML:buildMetadata.json <b>--input</b> binary_container_1.xclbin 4) Removing a section : xclbinutil <b>--remove-section</b> BITSTREAM <b>--input</b> binary_container_1.xclbin <b>--output</b> binary_container_modified.xclbin 5) Signing xclbin : xclbinutil <b>--private-key</b> key.priv <b>--certificate</b> cert.pem <b>--input</b> binary_container_1.xclbin <b>--output</b> signed.xclbin</dd></dl>
<p>Command Line Options Options:</p>
<dl> 
<dt><b>--add-merge-section</b> arg</dt> 
<dd>Section name to add or merge. Format: &lt;section&gt;:&lt;format&gt;:&lt;file&gt;</dd> 
<dt><b>--add-pskernel</b> arg</dt> 
<dd>Helper option to add PS kernels. Format: [&lt;mem_banks&gt;]:[&lt;symbol_name&gt;]:[&lt;instances&gt;]:&lt;path_t o_shared_library&gt;</dd> 
<dt><b>--add-replace-section</b> arg Section name to add or replace.</dt> 
<dd>Format: &lt;section&gt;:&lt;format&gt;:&lt;file&gt;</dd> 
<dt><b>--add-section</b> arg</dt> 
<dd>Section name to add. Format: &lt;section&gt;:&lt;format&gt;:&lt;file&gt;</dd> 
<dt><b>--add-signature</b> arg</dt> 
<dd>Adds a user defined signature to the given xclbin image.</dd> 
<dt><b>--certificate</b> arg</dt> 
<dd>Certificate used in signing and validating the xclbin image.</dd> 
<dt><b>--digest-algorithm</b> arg</dt> 
<dd>Digest algorithm. Default: sha512</dd> 
<dt><b>--dump-section</b> arg</dt> 
<dd>Section to dump. Format: &lt;section&gt;:&lt;format&gt;:&lt;file&gt;</dd> 
<dt><b>--force</b></dt> 
<dd>Forces a file overwrite.</dd> 
<dt><b>--get-signature</b></dt> 
<dd>Returns the user defined signature (if set) of the xclbin image.</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>Print help messages</dd> 
<dt><b>--info</b> [=arg(=&lt;console&gt;)] Report accelerator binary content.</dt> 
<dd>Including: generation and packaging data, kernel signatures, connectivity, clocks, sections, etc. Note: Optionally an output file can be specified. If none is specified, then the output will go to the console.</dd> 
<dt><b>-i</b> [ <b>--input</b> ] arg</dt> 
<dd>Input file name. Reads xclbin into memory.</dd> 
<dt><b>--key-value</b> arg</dt> 
<dd>Key value pairs. Format: [USER|SYS]:&lt;key&gt;:&lt;value&gt;</dd> 
<dt><b>--list-sections</b></dt> 
<dd>List all possible section names (Stand Alone Option)</dd> 
<dt><b>--migrate-forward</b></dt> 
<dd>Migrate the xclbin archive forward to the new binary format.</dd> 
<dt><b>-o</b> [ <b>--output</b> ] arg</dt> 
<dd>Output file name. Writes in memory xclbin image to a file.</dd> 
<dt><b>--private-key</b> arg</dt> 
<dd>Private key used in signing the xclbin image.</dd> 
<dt><b>-q</b> [ <b>--quiet</b> ]</dt> 
<dd>Minimize reporting information.</dd> 
<dt><b>--remove-key</b> arg</dt> 
<dd>Removes the given user key from the xclbin archive.</dd> 
<dt><b>--remove-section</b> arg</dt> 
<dd>Section name to remove.</dd> 
<dt><b>--remove-signature</b></dt> 
<dd>Removes the signature from the xclbin image.</dd> 
<dt><b>--replace-section</b> arg</dt> 
<dd>Section to replace.</dd> 
<dt><b>--target</b> arg</dt> 
<dd>Target flow for this image. Valid values: hw, hw_emu, and sw_emu.</dd> 
<dt><b>--validate-signature</b></dt> 
<dd>Validates the signature for the given xclbin archive.</dd> 
<dt><b>-v</b> [ <b>--verbose</b> ]</dt> 
<dd>Display verbose/debug information.</dd> 
<dt><b>--version</b></dt> 
<dd>Version of this executable.</dd> 
<dt><b>--file-check</b></dt> 
<dd>Check for Linux file command utility compliance</dd>
</dl>
<p>Addition Syntax Information <b>---------------------------</b> Syntax: &lt;section&gt;:&lt;format&gt;:&lt;file&gt;</p>
<dl> 
 
<dd>&lt;section&gt; - The section to add or dump (e.g., BUILD_METADATA, BITSTREAM, etc.)</dd>
</dl>
<dl> 
<dt>Note: If a JSON format is being used, this value can be empty.</dt> 
<dd>If so, then</dd> 
<dt>the JSON metadata will determine the section it is associated with.</dt> 
<dd>In addition, only sections that are found in the JSON file will be reported.</dd> 
<dt>&lt;format&gt;</dt> 
<dd>- The format to be used. Currently, there are three formats available:</dd>
<dd>RAW: Binary Image; JSON: JSON file format; and HTML: Browser visible.</dd> 
 
<dd>Note: Only selected operations and sections supports these file types.</dd></dl>
<dl> 
<dt>&lt;file&gt;</dt> 
<dd>- The name of the input/output file to use.</dd>
<dd>Used By: <b>--add_section</b> and <b>--dump_section</b> Example: xclbinutil <b>--add-section</b> BITSTREAM:RAW:mybitstream.bit</dd> 
 
<dd>Build Version Branch:</dd> 
 
<dd>Build Version Hash:</dd> 
 
<dd>Build Version Hash Date:</dd> 
 
<dd>Build Version Date: Wed, 29 Oct 2025 15:29:42 <b>-0500</b></dd></dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>xclbinutil</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>xclbinutil</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info xclbinutil</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
