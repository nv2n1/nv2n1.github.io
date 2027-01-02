---
title: "cdist-type__staged_file(7)"
name: "cdist-type__staged_file"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__staged_file/"
description: "cdist-type__staged_file – Manage staged files"
---

<p>cdist-type__staged_file – Manage staged files</p> <h2>DESCRIPTION</h2>
<p>Manages a staged file that is downloaded on the server (the machine running cdist) and then deployed to the target host using the __file type.</p> <h2>REQUIRED PARAMETERS</h2> <dl> 
<dt><b>source</b></dt> 
<dd>the URL from which to retrieve the source file. e.g.</dd>
</dl> <ul> <li>&lt;https://dl.bintray.com/mitchellh/consul/0.4.1_linux_amd64.zip&gt;</li> <li>&lt;file:///path/to/local/file&gt;</li>
</ul>
<dl> 
<dt><b>cksum</b></dt> 
<dd>the output of running the command: <i>cksum $source-file</i> e.g.:</dd>
</dl> 
<pre>$ echo foobar &gt; /tmp/foobar
$ cksum /tmp/foobar
857691210 7 /tmp/foobar
</pre>
<p>If either checksum or file size has changed the file will be (re)fetched from the --source. The file name can be omitted and is ignored if given.</p><h2>OPTIONAL PARAMETERS</h2> <dl> 
<dt><b>fetch-command</b></dt> 
<dd>the command used to fetch the staged file using printf formatting. Where a single %s will be replaced with the value of the given --source parameter. The --fetch-command is expected to output the fetched file to stdout. Defaults to 'curl -s -L &quot;%s&quot;'.</dd> 
<dt><b>group</b></dt> 
<dd>see cdist-type__file</dd> 
<dt><b>owner</b></dt> 
<dd>see cdist-type__file</dd> 
<dt><b>mode</b></dt> 
<dd>see cdist-type__file</dd> 
<dt><b>prepare-command</b></dt> 
<dd>the optional command used to prepare or preprocess the staged file for later use by the file type. If given, it must be a string in printf formatting where a single %s will be replaced with the last segment (filename) of the value of the given --source parameter. It is executed in the same directory into which the fetched file has been saved. The --prepare-command is expected to output the final file to stdout. <p>So for example given a --source of &lt;https://example.com/my-zip.zip&gt;, and a --prepare-command of 'unzip -p &quot;%s&quot;', the code <i>unzip -p &quot;my-zip.zip&quot;</i> will be executed in the folder containing the downloaded file my-zip.zip. A more complex example might be --prepare-command 'tar -xz &quot;%s&quot;; cat path/from/archive'</p> </dd> 
<dt><b>stage-dir</b></dt> 
<dd>the directory in which to store downloaded and prepared files. Defaults to '/var/tmp/cdist/__staged_file'</dd> 
<dt><b>state</b></dt> 
<dd>see cdist-type__file</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__staged_file /usr/local/bin/consul \
   --source file:///path/to/local/copy/consul \
   --cksum '428915666 15738724' \
   --state present \
   --group root \
   --owner root \
   --mode 755
__staged_file /usr/local/bin/consul \
   --source https://dl.bintray.com/mitchellh/consul/0.4.1_linux_amd64.zip \
   --cksum '428915666 15738724' \
   --fetch-command 'curl -s -L &quot;%s&quot;' \
   --prepare-command 'unzip -p &quot;%s&quot;' \
   --state present \
   --group root \
   --owner root \
   --mode 755
</pre>
<h2>SEE ALSO</h2>
<p><b>cdist-type__file</b>(7)</p> <h2>AUTHORS</h2>
<p>Steven Armstrong &lt;&lt;steven-cdist--@--armstrong.cc&gt;&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2015 Steven Armstrong. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
