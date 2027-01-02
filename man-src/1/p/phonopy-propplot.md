---
title: "phonopy-propplot(1)"
name: "phonopy-propplot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-propplot/"
description: "phonopy-propplot – manual page for phonopy-propplot 2.48.0"
---

<p>phonopy-propplot – manual page for phonopy-propplot 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-propplot [-h] [--factor FACTOR] [--ymax YMAX] [--ymin YMIN]</p>
<dl> 
<dt>[--tmax TMAX] [--tmin TMIN] [--cv] [-s] [--fe]</dt> 
<dd>[-o OUTPUT_FILENAME] [-d] [--gnuplot] [filename ...]</dd>
</dl>
<p>Phonopy propplot command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>Filename of phonon thermal properties result (thermal_properties.yaml)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--factor</b> FACTOR</dt> 
<dd>Conversion factor of energy unit to internal electronic energy</dd> 
<dt><b>--ymax</b> YMAX</dt> 
<dd>Maximum value of y axis</dd> 
<dt><b>--ymin</b> YMIN</dt> 
<dd>Minimum value of y axis</dd> 
<dt><b>--tmax</b> TMAX</dt> 
<dd>Maximum value of temperature</dd> 
<dt><b>--tmin</b> TMIN</dt> 
<dd>Minimum value of temperature</dd> 
<dt><b>--cv</b>, <b>--heat_capacity</b></dt> 
<dd>Plot heat capacity</dd> 
<dt><b>-s</b>, <b>--entropy</b></dt> 
<dd>Plot entropy</dd> 
<dt><b>--fe</b>, <b>--free_energy</b></dt> 
<dd>Plot free energy</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT_FILENAME</dt> 
<dd>Output filename</dd> 
<dt><b>-d</b>, <b>--diff</b></dt> 
<dd>Calculate difference</dd> 
<dt><b>--gnuplot</b></dt> 
<dd>Damp thermal properties in gnuplot data style</dd>
</dl>
