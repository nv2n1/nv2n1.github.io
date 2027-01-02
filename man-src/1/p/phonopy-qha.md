---
title: "phonopy-qha(1)"
name: "phonopy-qha"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-qha/"
description: "phonopy-qha – manual page for phonopy-qha 2.48.0"
---

<p>phonopy-qha – manual page for phonopy-qha 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-qha [-h] [-b] [--eos EOS] [--exclude_imaginary] [-p]</p>
<dl> 
 
<dd>[--pressure PRESSURE] [--efe EFE_FILE] [-s] [--sparse THIN_NUMBER] [--tmax TMAX] [filenames ...]</dd>
</dl>
<p>Phonopy-QHA command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>filenames</dt> 
<dd>Filenames of e-v.dat and thermal_properties.yaml's</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-b</b></dt> 
<dd>Just show Bulk modulus from v-e data</dd> 
<dt><b>--eos</b> EOS</dt> 
<dd>Choise of EOS among vinet, birch_murnaghan, and murnaghan</dd> 
<dt><b>--exclude_imaginary</b></dt> 
<dd>Exclude volumes that show imaginary modes</dd> 
<dt><b>-p</b>, <b>--plot</b></dt> 
<dd>Plot data</dd> 
<dt><b>--pressure</b> PRESSURE</dt> 
<dd>Pressure in GPa</dd> 
<dt><b>--efe</b>, <b>--electronic-free-energy</b> EFE_FILE</dt> 
<dd>Read electronic free energies at temperatures and volumes</dd> 
<dt><b>-s</b>, <b>--save</b></dt> 
<dd>Save plot data in pdf</dd> 
<dt><b>--sparse</b> THIN_NUMBER</dt> 
<dd>Thin out the F-V plots of temperature. The value is used as deviser of number of temperature points.</dd> 
<dt><b>--tmax</b> TMAX</dt> 
<dd>Maximum calculated temperature</dd>
</dl>
