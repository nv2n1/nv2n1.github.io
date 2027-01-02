---
title: "Orthanc(8)"
name: "orthanc"
section: "8"
letter: "o"
url: "/docs/linux/man/8-orthanc/"
description: "Orthanc – Lightweight, RESTful DICOM server for healthcare and medical research"
---

<p>Orthanc – Lightweight, RESTful DICOM server for healthcare and medical research</p> <h2>SYNOPSIS</h2>
<pre><code>Orthanc [OPTION]... [CONFIGURATION]</code></pre><h2>DESCRIPTION</h2>
<p>Orthanc, lightweight, RESTful DICOM server for healthcare and medical research.</p>
<p>The &quot;CONFIGURATION&quot; argument can be a single file or a directory. In the case of a directory, all the JSON files it contains will be merged. If no configuration path is given on the command line, a set of default parameters is used. Please refer to the Orthanc Book for the full instructions about how to use Orthanc &lt;https://orthanc.uclouvain.be/book/&gt;.</p>
<p>Pay attention to the fact that the order of the options is important. Options are read left to right. In particular, options such as &quot;--verbose&quot; can reset the value of other log-related options that were read before.</p>
<p>The recommended set of options to debug DICOM communications is &quot;--verbose <b>--trace-dicom</b> <b>--logfile</b>=<i>dicom</i>.log&quot;</p> <h3>Command-line options:</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--logdir</b>=<i>[dir]</i></dt> 
<dd>directory where to store the log files (by default, the log is dumped to stderr)</dd> 
<dt><b>--logfile</b>=<i>[file]</i></dt> 
<dd>file where to store the log of Orthanc (by default, the log is dumped to stderr)</dd> 
<dt><b>--config</b>=<i>[file]</i></dt> 
<dd>create a sample configuration file and exit (if &quot;file&quot; is &quot;-&quot;, dumps to stdout)</dd> 
<dt><b>--errors</b></dt> 
<dd>print the supported error codes and exit</dd> 
<dt><b>--verbose</b></dt> 
<dd>be verbose in logs</dd> 
<dt><b>--trace</b></dt> 
<dd>highest verbosity in logs (for debug)</dd> 
<dt><b>--upgrade</b></dt> 
<dd>allow Orthanc to upgrade the version of the database (beware that the database will become incompatible with former versions of Orthanc)</dd> 
<dt><b>--no-jobs</b></dt> 
<dd>don't restart the jobs that were stored during the last execution of Orthanc</dd> 
<dt><b>--openapi</b>=<i>[file]</i></dt> 
<dd>write the OpenAPI documentation and exit (if &quot;file&quot; is &quot;-&quot;, dumps to stdout)</dd> 
<dt><b>--cheatsheet</b>=<i>[file]</i></dt> 
<dd>write the cheat sheet of REST API as CSV and exit (if &quot;file&quot; is &quot;-&quot;, dumps to stdout)</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>Fine-tuning of log categories:</h3>
<dl> 
<dt><b>--verbose-generic</b></dt> 
<dd>be verbose in logs of category &quot;generic&quot;</dd> 
<dt><b>--trace-generic</b></dt> 
<dd>use highest verbosity for logs of category &quot;generic&quot;</dd> 
<dt><b>--verbose-plugins</b></dt> 
<dd>be verbose in logs of category &quot;plugins&quot;</dd> 
<dt><b>--trace-plugins</b></dt> 
<dd>use highest verbosity for logs of category &quot;plugins&quot;</dd> 
<dt><b>--verbose-http</b></dt> 
<dd>be verbose in logs of category &quot;http&quot;</dd> 
<dt><b>--trace-http</b></dt> 
<dd>use highest verbosity for logs of category &quot;http&quot;</dd> 
<dt><b>--verbose-sqlite</b></dt> 
<dd>be verbose in logs of category &quot;sqlite&quot;</dd> 
<dt><b>--trace-sqlite</b></dt> 
<dd>use highest verbosity for logs of category &quot;sqlite&quot;</dd> 
<dt><b>--verbose-dicom</b></dt> 
<dd>be verbose in logs of category &quot;dicom&quot;</dd>
</dl>
<p><b>--trace-dicom</b> use highest verbosity for logs of category &quot;dicom&quot;</p>
<dl> 
<dt><b>--verbose-jobs</b></dt> 
<dd>be verbose in logs of category &quot;jobs&quot;</dd> 
<dt><b>--trace-jobs</b></dt> 
<dd>use highest verbosity for logs of category &quot;jobs&quot;</dd>
</dl>
<p><b>--verbose-lua</b> be verbose in logs of category &quot;lua&quot;</p>
<dl> 
<dt><b>--trace-lua</b></dt> 
<dd>use highest verbosity for logs of category &quot;lua&quot;</dd>
</dl> <h3>Exit status:</h3>
<dl> 
<dt>0</dt> 
<dd>if success,</dd> 
<dt><b>-1</b></dt> 
<dd>if error (have a look at the logs).</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Sebastien Jodogne &lt;s.jodogne@orthanc-labs.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2012-2016 Sebastien Jodogne, Medical Physics Department, University Hospital of Liege (Belgium) <br/> Copyright © 2017-2023 Osimis S.A. (Belgium) <br/> Copyright © 2024-2026 Orthanc Team SRL (Belgium) <br/> Copyright © 2021-2026 Sebastien Jodogne, ICTEAM UCLouvain (Belgium) Licensing GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p>
