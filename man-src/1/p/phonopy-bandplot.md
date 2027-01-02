---
title: "phonopy-bandplot(1)"
name: "phonopy-bandplot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-bandplot/"
description: "phonopy-bandplot – manual page for phonopy-bandplot 2.48.0"
---

<p>phonopy-bandplot – manual page for phonopy-bandplot 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-bandplot [-h] [--hdf5] [--dmax DOS_MAX] [--dos DOS_FILENAME]</p>
<dl> 
<dt>[--dos-factor DOS_FACTOR] [--dos-xlabel DOS_XLABEL]</dt> 
<dd>[--factor FACTOR] [--fmax F_MAX] [--fmin F_MIN] [--gnuplot] [-i PDOS_INDICES] [--legend] [-o OUTPUT_FILENAME] [--ylabel YLABEL] [--mev] [-t TITLE] [filenames ...]</dd>
</dl>
<p>Phonopy bandplot command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>filenames</dt> 
<dd>Filenames of phonon band structure result: band.yaml or band.hdf5(with <b>--hdf5</b>)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--hdf5</b></dt> 
<dd>Read HDF5 format</dd> 
<dt><b>--dmax</b> DOS_MAX</dt> 
<dd>Maximum DOS plotted</dd> 
<dt><b>--dos</b> DOS_FILENAME</dt> 
<dd>Filename of dos.dat file to plot alongside the band structure</dd> 
<dt><b>--dos-factor</b> DOS_FACTOR</dt> 
<dd>Factor to be multiplied with DOS</dd> 
<dt><b>--dos-xlabel</b> DOS_XLABEL</dt> 
<dd>Specify x-label of DOS</dd> 
<dt><b>--factor</b> FACTOR</dt> 
<dd>Conversion factor to favorite frequency unit</dd> 
<dt><b>--fmax</b> F_MAX</dt> 
<dd>Maximum frequency plotted</dd> 
<dt><b>--fmin</b> F_MIN</dt> 
<dd>Minimum frequency plotted</dd> 
<dt><b>--gnuplot</b></dt> 
<dd>Output in gnuplot data style</dd> 
<dt><b>-i</b>, <b>--indices</b> PDOS_INDICES</dt> 
<dd>Indices like 1 2, 3 4 5 6...</dd> 
<dt><b>--legend</b></dt> 
<dd>Show legend</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT_FILENAME</dt> 
<dd>Output filename of PDF plot</dd> 
<dt><b>--ylabel</b> YLABEL</dt> 
<dd>Specify y-label of band structure</dd> 
<dt><b>--mev</b></dt> 
<dd>Convert unit to meV assuming THz as input</dd> 
<dt><b>-t</b>, <b>--title</b> TITLE</dt> 
<dd>Title of plot</dd>
</dl>
