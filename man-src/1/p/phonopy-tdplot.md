---
title: "phonopy-tdplot(1)"
name: "phonopy-tdplot"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phonopy-tdplot/"
description: "phonopy-tdplot – manual page for phonopy-tdplot 2.48.0"
---

<p>phonopy-tdplot – manual page for phonopy-tdplot 2.48.0</p> <h2>DESCRIPTION</h2>
<p>usage: phonopy-tdplot [-h] [-i TD_INDICES] [--factor FACTOR] [--ymax YMAX]</p>
<dl> 
<dt>[--ymin YMIN] [--tmax TMAX] [--tmin TMIN]</dt> 
<dd>[-o OUTPUT_FILENAME] [-l] [--distance] [filename ...]</dd>
</dl>
<p>Phonopy tdplot command-line-tool</p> <h3>positional arguments:</h3>
<dl> 
<dt>filename</dt> 
<dd>Filename of phonon thermal displacement result (thermal_displacements.yaml)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--indices</b> TD_INDICES</dt> 
<dd>Indices like 1 2, 3 4 5 6...</dd> 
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
<dt><b>-o</b>, <b>--output</b> OUTPUT_FILENAME</dt> 
<dd>Output filename</dd> 
<dt><b>-l</b>, <b>--legend</b></dt> 
<dd>Show legend</dd> 
<dt><b>--distance</b></dt> 
<dd>Plot thermal distance</dd>
</dl>
