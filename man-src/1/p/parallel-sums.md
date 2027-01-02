---
title: "parallel-sums(1)"
name: "parallel-sums"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parallel-sums/"
description: "parallel-sums – Calculate checksums in parallel using multiple algorithms"
---

<p>parallel-sums – Calculate checksums in parallel using multiple algorithms</p> <h2>SYNOPSIS</h2>
<p>parallel-sums --algo1 ALGO1FILE [--algo2 ALGO2FILE ... --algoN ALGONFILE] file1 [file2 ... fileN</p><p>parallel-sums --help</p><h2>DESCRIPTION</h2>
<p>parallel-sums is designed to make it faster and easier to create checksum files using multiple algorithms. It will only read the data from each input file once, spawning a new thread per checksum algorithm requested and running calculations in parallel.</p>
<p>Specify the list of desired checksum algorithms along with the output filename for each checksum type, then pass the list of files.</p>
<p>The output is intended to be 100% compatible with the file formats of existing tools like md5sum, sha256sum etc.</p>
<dl> 
<dt><b>--algo ALGOSUMS</b></dt> 
<dd>Checksum all input files using the algorithm &quot;algo&quot; and output the checksums in the file ALGOSUMS.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage information and list the checksum algorithms supported.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>parallel-sums --md5sum MD5SUMS --sha256sum SHA256SUMS *.iso</b></dt> 
<dd>Read all files matching the pattern *.iso. In parallel, checksum each file using the MD5 algorithm (writing to &quot;MD5SUMS&quot;) and checksum each file using the SHA256 algorithm (writing to &quot;SHA256SUMS&quot;).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-md5sum/">md5sum</a></b>(1), <b><a href="/docs/linux/man/1-sha1sum/">sha1sum</a></b>(1), <b><a href="/docs/linux/man/1-sha256sum/">sha256sum</a></b>(1) and <b><a href="/docs/linux/man/1-sha512sum/">sha512sum</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright 2017-2019 Steve McIntyre (steve@einval.com)</p>
<p>parallel-sums may be copied under the terms and conditions of version 2 of the GNU General Public License, as published by the Free Software Foundation (Cambridge, MA, USA).</p> <h2>AUTHOR</h2>
<p>Written by Steve McIntyre (steve@einval.com)</p>
