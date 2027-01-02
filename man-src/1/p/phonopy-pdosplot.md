---
title: "phonopy-pdosplot(1)"
name: "phonopy-pdosplot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-pdosplot/"
description: "phonopy-pdosplot – manual page for phonopy-pdosplot 2.48.0"
---

<p>phonopy-pdosplot – manual page for phonopy-pdosplot 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-pdosplot [-h] [--factor FACTOR] [-l]</p>
<dl> 
<dt>[--legend_labels LEGEND_LABELS] [--xlabel XLABEL]</dt> 
<dd>[--ylabel YLABEL] [-i PDOS_INDICES] [-o OUTPUT_FILENAME] [-t TITLE] [--ymax YMAX] [--ymin YMIN] [--fmax F_MAX] [--fmin F_MIN] [filename ...]</dd>
</dl>
<p>Phonopy pdosplot command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>Filename of phonon DOS result (partial_dos.dat)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--factor</b> FACTOR</dt> 
<dd>Factor is multiplied with DOS.</dd> 
<dt><b>-l</b>, <b>--legend</b></dt> 
<dd>Show legend</dd> 
<dt><b>--legend_labels</b> LEGEND_LABELS</dt> 
<dd>Set legend labels</dd> 
<dt><b>--xlabel</b> XLABEL</dt> 
<dd>Set x label</dd> 
<dt><b>--ylabel</b> YLABEL</dt> 
<dd>Set y label</dd> 
<dt><b>-i</b>, <b>--indices</b> PDOS_INDICES</dt> 
<dd>Indices like 1 2, 3 4 5 6...</dd> 
<dt><b>-o</b>, <b>--output</b> OUTPUT_FILENAME</dt> 
<dd>Output filename</dd> 
<dt><b>-t</b>, <b>--title</b> TITLE</dt> 
<dd>Title of plot</dd> 
<dt><b>--ymax</b> YMAX</dt> 
<dd>Maximum value of y axis</dd> 
<dt><b>--ymin</b> YMIN</dt> 
<dd>Minimum value of y axis</dd> 
<dt><b>--fmax</b> F_MAX</dt> 
<dd>Maximum frequency plotted</dd> 
<dt><b>--fmin</b> F_MIN</dt> 
<dd>Minimum frequency plotted</dd>
</dl>
