---
title: "ociochecklut(1)"
name: "ociochecklut"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ociochecklut/"
description: "ociochecklut – check any LUT file and optionally convert a pixel"
---

<p>ociochecklut – check any LUT file and optionally convert a pixel</p>
<p>usage: ociochecklut &lt;INPUTFILE&gt; &lt;R G B&gt; or &lt;R G B A&gt;</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b></dt> 
<dd>Test a set a predefined RGB values</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose</dd> 
<dt><b>--help</b></dt> 
<dd>Print help message</dd> 
<dt><b>--inv</b></dt> 
<dd>Apply LUT in inverse direction</dd> 
<dt><b>--gpu</b></dt> 
<dd>Use GPU instead of CPU</dd> 
<dt><b>--gpulegacy</b></dt> 
<dd>Use the legacy (i.e. baked) GPU color processing instead of the CPU one (<b>--gpu</b> is ignored)</dd> 
<dt><b>--gpuinfo</b></dt> 
<dd>Output the OCIO shader program</dd>
</dl>
<p>OCIOCHECKLUT loads any LUT type supported by OCIO and prints any errors encountered. Provide a normalized RGB or RGBA value to send that through the LUT. Alternatively use the <b>-t</b> option to evaluate a set of test values. Otherwise, if no RGB value is provided, a list of the operators in the LUT is printed. Use <b>-v</b> to print warnings while parsing the LUT.</p>
<p>Formats supported: flame (.3dl) lustre (.3dl) ColorCorrection (.cc) ColorCorrectionCollection (.ccc) ColorDecisionList (.cdl) Academy/ASC Common LUT Format (.clf) Color Transform Format (.ctf) cinespace (.csp) Discreet 1D LUT (.lut) houdini (.lut) International Color Consortium profile (.icc) Image Color Matching profile (.icm) ICC profile (.pf) iridas_cube (.cube) iridas_itx (.itx) iridas_look (.look) pandora_mga (.mga) pandora_m3d (.m3d) resolve_cube (.cube) spi1d (.spi1d) spi3d (.spi3d) spimtx (.spimtx) truelight (.cub) nukevf (.vf)</p>
