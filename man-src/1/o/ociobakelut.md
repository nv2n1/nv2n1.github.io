---
title: "ociobakelut(1)"
name: "ociobakelut"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ociobakelut/"
description: "ociobakelut – create a new LUT or ICC profile from an OCIO config or LUT file(s)"
---

<p>ociobakelut – create a new LUT or ICC profile from an OCIO config or LUT file(s)</p>
<p>usage: ociobakelut [options] &lt;OUTPUTFILE.LUT&gt;</p>
<p>example: ociobakelut <b>--inputspace</b> lg10 <b>--outputspace</b> srgb8 <b>--format</b> flame lg_to_srgb.3dl example: ociobakelut <b>--lut</b> filmlut.3dl <b>--lut</b> calibration.3dl <b>--format</b> flame display.3dl example: ociobakelut <b>--cccid</b> 0 <b>--lut</b> cdlgrade.ccc <b>--lut</b> calibration.3dl <b>--format</b> flame graded_display.3dl example: ociobakelut <b>--lut</b> look.3dl <b>--offset</b> 0.01 <b>-0</b>.02 0.03 <b>--lut</b> display.3dl <b>--format</b> flame display_with_look.3dl example: ociobakelut <b>--inputspace</b> lg10 <b>--outputspace</b> srgb8 <b>--format</b> icc <i>~/Library/ColorSync/Profiles/test.icc</i> example: ociobakelut <b>--lut</b> filmlut.3dl <b>--lut</b> calibration.3dl <b>--format</b> icc <i>~/Library/ColorSync/Profiles/test.icc</i></p>
<p>Using Existing OCIO Configurations</p>
<dl> 
<dt><b>--inputspace</b> %s</dt> 
<dd>Input OCIO ColorSpace (or Role)</dd> 
<dt><b>--outputspace</b> %s</dt> 
<dd>Output OCIO ColorSpace (or Role)</dd> 
<dt><b>--shaperspace</b> %s</dt> 
<dd>the OCIO ColorSpace or Role, for the shaper</dd> 
<dt><b>--looks</b> %s</dt> 
<dd>the OCIO looks to apply</dd> 
<dt><b>--iconfig</b> %s</dt> 
<dd>Input .ocio configuration file (default: $OCIO)</dd>
</dl>
<p>Config-Free LUT Baking</p>
<dl> 
 
<dd>(all options can be specified multiple times, each is applied in order) <b>--cccid</b> %s Specify a CCCId for any following LUTs <b>--lut</b> %s Specify a LUT (forward direction) <b>--invlut</b> %s Specify a LUT (inverse direction) <b>--slope</b> %f %f %f slope <b>--offset</b> %f %f %f offset (float) <b>--offset10</b> %f %f %f offset (10-bit) <b>--power</b> %f %f %f power <b>--sat</b> %f saturation (ASC-CDL luma coefficients)</dd>
</dl>
<p>Baking Options</p>
<dl> 
<dt><b>--format</b> %s</dt> 
<dd>the LUT format to bake: flame (.3dl), lustre (.3dl), Academy/ASC Common LUT Format (.clf), Color Transform Format (.ctf), cinespace (.csp), houdini (.lut), iridas_cube (.cube), iridas_itx (.itx), resolve_cube (.cube), truelight (.cub), icc (.icc)</dd> 
<dt><b>--shapersize</b> %d</dt> 
<dd>size of the shaper (default: format specific)</dd> 
<dt><b>--cubesize</b> %d</dt> 
<dd>size of the cube (default: format specific)</dd> 
<dt><b>--stdout</b></dt> 
<dd>Write to stdout (rather than file)</dd> 
<dt><b>--v</b></dt> 
<dd>Verbose</dd> 
<dt><b>--help</b></dt> 
<dd>Print help message</dd>
</dl>
<p>ICC Options</p>
<dl> 
<dt><b>--whitepoint</b> %d</dt> 
<dd>whitepoint for the profile (default: 6505)</dd> 
<dt><b>--displayicc</b> %s</dt> 
<dd>an ICC profile which matches the OCIO profiles target display</dd> 
<dt><b>--description</b> %s</dt> 
<dd>a meaningful description, this will show up in UI like photoshop (defaults to &quot;filename.icc&quot;)</dd> 
<dt><b>--copyright</b> %s</dt> 
<dd>a copyright field added in the file (default: &quot;No copyright. Use freely.&quot;)</dd>
</dl>
