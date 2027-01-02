---
title: "ALOS_fbd2ss(1)"
name: "alos_fbd2ss"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alos_fbd2ss/"
description: "ALOS_fbd2ss – ALOS_fbd2ss"
---

<p>ALOS_fbd2ss – ALOS_fbd2ss</p> <h2>DESCRIPTION</h2>
<p>This program is part of GMTSAR.</p>
<p>ALOS_fbd2ss FBD.PRM SW4.PRM ashift ntot a_stretch_a</p>
<dl> 
<dt>FBD.PRM</dt> 
<dd>PRM file for input image in fine beam dual polarization (FBD 14 MHz) (input)</dd> 
<dt>SW4.PRM</dt> 
<dd>PRM file with appropriate lines zeroed to match a WB1_SW4 file</dd> 
<dt>ashift</dt> 
<dd>azimuth shift needed to align the first row of the FBD to the SW4</dd> 
<dt>ntot</dt> 
<dd>total number of rows between bursts in the SW4 = num_valid_az/6</dd>
<dd>a_stretch_a either the parameter from matching or (SW4_PRF - FBD_PRF)/FBD_PRF</dd> 
 
<dd>EXAMPLE: ALOS_fbd2ss FBD.PRM SW4.PRM <b>-1046</b> 1684 0.010972</dd></dl>
<p>ALOS_fbd2ss FBD.PRM SW4.PRM ashift ntot a_stretch_a</p>
<dl> 
<dt>FBD.PRM</dt> 
<dd>PRM file for input image in fine beam dual polarization (FBD 14 MHz) (input)</dd> 
<dt>SW4.PRM</dt> 
<dd>PRM file with appropriate lines zeroed to match a WB1_SW4 file</dd> 
<dt>ashift</dt> 
<dd>azimuth shift needed to align the first row of the FBD to the SW4</dd> 
<dt>ntot</dt> 
<dd>total number of rows between bursts in the SW4 = num_valid_az/6</dd>
<dd>a_stretch_a either the parameter from matching or (SW4_PRF - FBD_PRF)/FBD_PRF</dd> 
 
<dd>EXAMPLE: ALOS_fbd2ss FBD.PRM SW4.PRM <b>-1046</b> 1684 0.010972</dd></dl>
