---
title: "jittersamples(1)"
name: "jittersamples"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jittersamples/"
description: "jittersamples – decodes collected samples by jitterdebugger"
---

<p>jittersamples – decodes collected samples by jitterdebugger</p> <h2>SYNOPSIS</h2>
<pre><code>jittersamples hist [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>jittersamples</b> prints all samples stored by jitterdebugger to standard output.</p>
<p>The input file is expected to be in raw format. The default output is in CSV (Comma Separated Values) format.</p>
<p>The fields are:</p>
<dl> 
<dt>•</dt> 
<dd>CPUID</dd> 
<dt>•</dt> 
<dd>Timestamp in seconds</dd> 
<dt>•</dt> 
<dd>Wake up latency in micro seconds</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help text and exit.</dd> 
<dt><b>-f, --format</b><i>FMT</i></dt> 
<dd>Set output format. Supported formats are CSV and HDF5. For HDF5 an output file has to be provided via --output command line.</dd> 
<dt><b>-o, --output</b><i>FILE</i></dt> 
<dd>Write data to FILE instead to STDOUT.</dd> 
<dt><b>-l, --listen</b><i>PORT</i></dt> 
<dd>Listen on PORT for incoming samples and store the data into FILE in raw format.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>  # jitterdebugger -o samples.raw
  ^C
  # jittersamples samples.raw | head
  0;1114.936950838;9
  0;1114.937204763;3
  0;1114.937458457;3
  0;1114.937711970;3
  0;1114.937965595;3
  0;1114.938218986;3
  0;1114.938472416;3
  0;1114.938725788;3
  0;1114.938979191;3
  0;1114.939232594;3
</pre> <h2>SEE ALSO</h2>
<p><b>jitterdebugger</b>(1) <b>jitterplot</b>(1)</p>
