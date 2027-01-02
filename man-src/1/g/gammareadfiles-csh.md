---
title: "gammaReadfiles.csh(1)"
name: "gammareadfiles-csh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gammareadfiles-csh/"
description: "gammaReadfiles.csh – import form Gamma format"
---

<p>gammaReadfiles.csh – import form Gamma format</p> <h2>DESCRIPTION</h2>
<dl> 
 
<dd>USAGE:gammaReadfiles.csh processParameterFile sensorParameterFile slcFile</dd> 
 
<dd>where processParameterFile is the gamma SLC processing par file (pXXX.slc.par, or XXX.pslcpar) sensorParameterFile is the gamma sensor par file (ERS1_ESA.par, or System.par) slcfile is the complex SAR image file in 2 bytes integer format (CI2).</dd> 
 
<dd>EXAMPLE:</dd> 
 
<dd>gammaReadfiles.csh p20070105.slc.par System.par 20070105.slc</dd> 
 
<dd>where processParameterFile is the gamma SLC processing par file (pXXX.slc.par, or XXX.pslcpar) sensorParameterFile is the gamma sensor par file (ERS1_ESA.par, or System.par) slcfile is the complex SAR image file in 2 bytes integer format (CI2).</dd> 
 
<dd>EXAMPLE:</dd> 
 
<dd>gammaReadfiles.csh p20070105.slc.par System.par 20070105.slc</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gammaReadfiles.csh</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>gammaReadfiles.csh</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gammaReadfiles.csh</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
