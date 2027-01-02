---
title: "phasefilt(1)"
name: "phasefilt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phasefilt/"
description: "phasefilt – phasefilt"
---

<p>phasefilt – phasefilt</p> <h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<dl> 
 
<dd>phasefilt [GMTSAR] - Apply adaptive non-linear phase filter</dd> 
 
<dd>USAGE:</dd>
</dl>
<p>phasefilt <b>-imag</b> imag.grd <b>-real</b> real.grd [-alpha alpha][-psize size][-amp1 amp1.grd <b>-amp2</b> amp2.grd][-diff][-v]</p>
<dl> 
 
<dd>applies Goldstein adaptive filter to phase [output: filtphase.grd] or applies modified Goldstein adaptive filter to phase [output: filtphase.grd, corrfilt.grd]</dd>
</dl>
<p><b>-imag</b> [required] GMT format file of imaginary component <b>-real</b> [required] GMT format file of real component <b>-alpha</b> exponent for filter - usually between 0.0 and 1.5 (0.0 should not filter).</p>
<dl> 
<dt>default: 0.5</dt> 
<dd>[Goldstein filter] (anything above 1.0 may be excessive)</dd>
<dd>alpha &lt; 0 will set alpha = (1 - coherence) [modified Goldstein]</dd></dl>
<p><b>-psize</b> patch size for filtering. Must be power of two.</p>
<dl> 
 
<dd>default: 32</dd>
</dl>
<p><b>-amp1</b> GMT format file of amplitude image of image 1. Needed (and applies) modified filter. <b>-amp2</b> GMT format file of amplitude image of image 2. Needed (and applies) modified filter. <b>-diff</b> Calculate difference between input phase and output phase. <b>-complex_out</b> Write out filtered real and imaginary (filtphase_real.grd and filtphase_imag.grd) <b>-v</b> Verbose. <b>-debug</b> Debug.</p>
<p>example: phasefilt <b>-imag</b> imag.grd <b>-real</b> real.grd <b>-alpha</b> 0.5</p>
<dl> 
 
<dd>USAGE:</dd>
</dl>
<p>phasefilt <b>-imag</b> imag.grd <b>-real</b> real.grd [-alpha alpha][-psize size][-amp1 amp1.grd <b>-amp2</b> amp2.grd][-diff][-v]</p>
<dl> 
 
<dd>applies Goldstein adaptive filter to phase [output: filtphase.grd] or applies modified Goldstein adaptive filter to phase [output: filtphase.grd, corrfilt.grd]</dd>
</dl>
<p><b>-imag</b> [required] GMT format file of imaginary component <b>-real</b> [required] GMT format file of real component <b>-alpha</b> exponent for filter - usually between 0.0 and 1.5 (0.0 should not filter).</p>
<dl> 
<dt>default: 0.5</dt> 
<dd>[Goldstein filter] (anything above 1.0 may be excessive)</dd>
<dd>alpha &lt; 0 will set alpha = (1 - coherence) [modified Goldstein]</dd></dl>
<p><b>-psize</b> patch size for filtering. Must be power of two.</p>
<dl> 
 
<dd>default: 32</dd>
</dl>
<p><b>-amp1</b> GMT format file of amplitude image of image 1. Needed (and applies) modified filter. <b>-amp2</b> GMT format file of amplitude image of image 2. Needed (and applies) modified filter. <b>-diff</b> Calculate difference between input phase and output phase. <b>-complex_out</b> Write out filtered real and imaginary (filtphase_real.grd and filtphase_imag.grd) <b>-v</b> Verbose. <b>-debug</b> Debug.</p>
<p>example: phasefilt <b>-imag</b> imag.grd <b>-real</b> real.grd <b>-alpha</b> 0.5</p>
