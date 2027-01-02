---
title: "dirvish-locate(1)"
name: "dirvish-locate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dirvish-locate/"
description: "dirvish-locate – locate file versions in dirvish images"
---

<p>dirvish-locate – locate file versions in dirvish images</p> <h2>SYNOPSIS</h2>
<pre><code>dirvish-locate vault[:branch] pattern</code></pre><h2>DESCRIPTION</h2>
<p>Locate versions of files in a dirvish vault</p>
<p>The index of each image specified <i>vault</i> is searched for paths matching <i>pattern</i>. Each path found matching the <i>pattern</i> will be reported followed by a modification time of each version of the file and all images having a link to it.</p>
<p>The optional <i>branch</i> specification will restrict searching to the specified branch.</p>
<p>Images with an error status will be skipped as will any without index files. The index file may be compressed by gzip or bzip2. See <b>tree</b> and <b>index</b> in <b>dirvish.conf(5)</b> for details.</p>
<p>The <i>pattern</i> is a <b>perl</b> regular expression to match the final component of the path. Append <b>.*</b> to the end of the pattern if you wish to match any substring of the whole path or <b>$</b> if you wish to anchor the pattern to the end of the path. See <b><a href="/docs/linux/man/1-perlre/">perlre</a>(1)</b> for details.</p>
<p>Directories are excluded from matching as they would wind up matching every file within them anyway. Symlinks are also excluded from matching.</p>
<p>If the <i>pattern</i> matches too many paths <b>dirvish-locate</b> will only report the paths matched and not versions. As a sanity check if the number of matches is really excessive <b>dirvish-locate</b> will limit the number of images searched. Excessive matches is an indication of an insufficiently specific <i>pattern</i>. Use the resulting path list to compose a more specific one.</p> <h2>EXIT CODES</h2>
<p>To facilitate further automation and integration of <b>dirvish-locate</b> with other tools <b>dirvish-locate provides rationalised exit codes.</b> The exit codes are range based. While the code for a specific error may change from one version to another it will remain within the specified range. So don't test for specific exit codes but instead test for a range of values. To the degree possible higher value ranges indicate more severe errors.</p>
<dl> 
<dt>0</dt> 
<dd>success 200-219 An error was encountered in loading a configuration file.</dd> 
<dt>220-254</dt> 
<dd>An error was detected in the configuration.</dd> 
<dt>255</dt> 
<dd>Incorrect usage.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/dirvish/master.conf</b></dt> 
<dd>alternate master configuration file.</dd> 
<dt><b>/etc/dirvish.conf</b></dt> 
<dd>master configuration file.</dd> 
<dt><i>bank/vault/image/</i><b>summary</b></dt> 
<dd>image creation summary.</dd> 
<dt><i>bank/vault/image/</i><b>index</b></dt> 
 
<dt><i>bank/vault/image/</i><b>index.gz</b></dt> 
 
<dt><i>bank/vault/image/</i><b>index.bz2</b></dt> 
<dd>dirvish index file.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>dirvish.conf(5)</pre>
