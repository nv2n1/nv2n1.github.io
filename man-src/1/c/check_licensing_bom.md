---
title: "check_licensing_bom(1)"
name: "check_licensing_bom"
section: "1"
letter: "c"
url: "/docs/linux/man/1-check_licensing_bom/"
description: "check_licensing_bom – Check license BOM"
---

<p>check_licensing_bom – Check license BOM</p> <h2>DESCRIPTION</h2>
<p>usage: check_licensing_bom [-h] [-e ERROR_LEVEL] [-w WHITELISTED_PACKAGES]</p>
<dl> 
<dt>[-v VERBOSE]</dt> 
<dd>bom_file</dd>
</dl> <h3>positional arguments:</h3>
<dl> 
<dt>bom_file</dt> 
<dd>BOM file to check</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-e</b>, <b>--error-level</b> ERROR_LEVEL</dt> 
<dd>type of error that triggers a return code unsuccessful 0: none , 1: error, 2: warning</dd> 
<dt><b>-w</b>, <b>--whitelisted-packages</b> WHITELISTED_PACKAGES</dt> 
<dd>file containing a list of whitelisted packages</dd> 
<dt><b>-v</b>, <b>--verbose</b> VERBOSE</dt> 
<dd>verbose use in output 0: image, 1: package, 2: binary, 3: source</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>check_licensing_bom</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>check_licensing_bom</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info check_licensing_bom</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
