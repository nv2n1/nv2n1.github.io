---
title: "profphd_net(1)"
name: "profphd_net"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profphd_net/"
description: "profnet_* – neural network implementations in Fortran"
---

<p>profnet_* – neural network implementations in Fortran</p> <h2>SYNOPSIS</h2>
<pre><code>profnet_* [OPTION|filePar]</code></pre><h2>DESCRIPTION</h2>
<p>profnet_* binaries are neural network implementations in Fortran. Due to the original design of the code, a specific binary is compiled for each particular network architecture, changing certain constants in the source code. Therefore, there is a binary for every network architecture used. Note: certain array structures are intentionally indexed out of bounds in some of the binaries.</p>
<p>Note:</p>
<p>This binary should only be used to run with pre-made training data, do not try to use it to train your network as it will produce undesired results. It was made to be used <i>only</i> as part of wrapping (dependent) packages and not as a standalone neural network program.</p> <h2>OPTIONS</h2>
<p>This list is not exhaustive.</p>
<dl> 
<dt>filePar</dt> 
<dd>file with input parameters (also gives fileIn, fileOut)</dd> 
<dt>1</dt> 
<dd>&quot;switch&quot;</dd> 
<dt>2</dt> 
<dd>number of input units</dd> 
<dt>3</dt> 
<dd>number of hidden units</dd> 
<dt>4</dt> 
<dd>number of output units</dd> 
<dt>5</dt> 
<dd>number of samples</dd> 
<dt>6</dt> 
<dd>bitacc (typically 100)</dd> 
<dt>7</dt> 
<dd>file with input vectors</dd> 
<dt>8</dt> 
<dd>file with junctions</dd> 
<dt>9</dt> 
<dd>file with output of NN (&quot;none&quot; -&gt; no file written)</dd> 
<dt>10</dt> 
<dd>optional=dbg</dd> 
<dt>[inter]</dt> 
<dd>will bring up dialog</dd>
</dl> <h2>NOTES</h2>
<p>1st MUST be &quot;switch&quot;!</p>
<p>tested only with 2 layers!</p> <h2>AUTHOR</h2>
<p>Burkhard Rost &lt;rost@rostlab.org&gt;</p>
<p>Bug fixes and enhancements by Laszlo Kajan &lt;lkajan@rostlab.org&gt; and Guy Yachdav &lt;gyachdav@rostlab.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 1998-2011 by Burkhard Rost &lt;rost@rostlab.org&gt; EMBL, CUBIC (Columbia University, NY, USA) and LION Biosciences (Heidelberg, DE)</p>
<p>Copyright 2009-2011 by Laszlo Kajan &lt;lkajan@rostlab.org&gt; Technical University Munich (Munich, DE)</p>
<p>Copyright 2009-2011 by Guy Yachdav &lt;gyachdav@rostlab.org&gt; CUBIC (Columbia University, NY, USA) and Technical University Munich (Munich, DE)</p>
