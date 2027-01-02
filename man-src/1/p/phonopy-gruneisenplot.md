---
title: "phonopy-gruneisenplot(1)"
name: "phonopy-gruneisenplot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-gruneisenplot/"
description: "phonopy-gruneisenplot – manual page for phonopy-gruneisenplot 2.48.0"
---

<p>phonopy-gruneisenplot – manual page for phonopy-gruneisenplot 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-gruneisenplot [-h] [--gnuplot] [-o OUTPUT_FILENAME] [-s] [--fg]</p>
<dl> 
<dt>[-t TITLE] [--cutoff CUTOFF_FREQUENCY]</dt> 
<dd>[--fmax F_MAX] [--fmin F_MIN] [--gmax G_MAX] [--gmin G_MIN] [--hdf5] [filename ...]</dd>
</dl>
<p>Phonopy gruneisenplot command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>Filename of phonopy-gruneisen result (gruneisen.yaml)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--gnuplot</b></dt> 
<dd>Output in gnuplot data style</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT_FILENAME</dt> 
<dd>Output filename of PDF plot</dd> 
<dt><b>-s</b>, <b>--save</b></dt> 
<dd>Save plot data in pdf</dd> 
<dt><b>--fg</b></dt> 
<dd>Plot omega x gamma</dd> 
<dt><b>-t</b>, <b>--title</b> TITLE</dt> 
<dd>Title of plot</dd> 
<dt><b>--cutoff</b> CUTOFF_FREQUENCY</dt> 
<dd>Plot above this cutoff frequency for mesh sampling mode.</dd> 
<dt><b>--fmax</b> F_MAX</dt> 
<dd>Maximum frequency plotted</dd> 
<dt><b>--fmin</b> F_MIN</dt> 
<dd>Minimum frequency plotted</dd> 
<dt><b>--gmax</b> G_MAX</dt> 
<dd>Maximum Gruneisen params plotted</dd> 
<dt><b>--gmin</b> G_MIN</dt> 
<dd>Minimum Gruneisen params plotted</dd> 
<dt><b>--hdf5</b></dt> 
<dd>Use hdf5 to read results</dd>
</dl>
