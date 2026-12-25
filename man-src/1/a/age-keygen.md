---
title: "age-keygen(1)"
name: "age-keygen"
section: "1"
letter: "a"
url: "/docs/linux/man/1-age-keygen/"
description: "age-keygen – generate age(1) key pairs"
---

<p><b>age-keygen</b> - generate age(1) key pairs</p> <h2>SYNOPSIS</h2>
<pre><code>age-keygen [-pq] [-o OUTPUT]
  
  age-keygen -y [-o OUTPUT] [INPUT]</code></pre><h2>DESCRIPTION</h2>
<p><b>age-keygen</b> generates a new native age(1) key pair, and outputs the identity to standard output or to the <i>OUTPUT</i> file. The output includes the public key and the current time as comments.</p>
<p>If the output is not going to a terminal, <b>age-keygen</b> prints the public key to standard error.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-pq</b></dt> 
<dd>Generate a post-quantum hybrid ML-KEM-768 + X25519 key pair.</dd>
<dd>In the future, this might become the default.</dd></dl>
<dl> 
<dt><b>-o</b>, <b>--output</b>=<i>OUTPUT</i></dt> 
<dd>Write the identity to <i>OUTPUT</i> instead of standard output.</dd>
<dd>If <i>OUTPUT</i> already exists, it is not overwritten.</dd></dl>
<dl> 
<dt><b>-y</b></dt> 
<dd>Read an identity file from <i>INPUT</i> or from standard input and output the corresponding recipient(s), one per line, with no comments.</dd> 
<dt><b>--version</b></dt> 
<dd>Print the version and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Generate a new post-quantum identity:</p>
<dl> 
 
<dd> <pre>$ age-keygen -pq
# created: 2025-11-17T13:39:06+01:00
# public key: age1pq167[... 1950 more characters ...]
AGE-SECRET-KEY-PQ-1K30MYPZAHAXHR22YHH27EGDVLU0QNSUH3DSV7J7NR3X6D9LHXNWSDLTV4T</pre> </dd> 
 

</dl>
<p>Generate a new traditional identity:</p>
<dl> 
 
<dd> <pre>$ age-keygen
# created: 2021-01-02T15:30:45+01:00
# public key: age1lvyvwawkr0mcnnnncaghunadrqkmuf9e6507x9y920xxpp866cnql7dp2z
AGE-SECRET-KEY-1N9JEPW6DWJ0ZQUDX63F5A03GX8QUW7PXDE39N8UYF82VZ9PC8UFS3M7XA9</pre> </dd> 
 

</dl>
<p>Write a new post-quantum identity to <b>key.txt</b>:</p>
<dl> 
 
<dd> <pre>$ age-keygen -o key.txt
Public key: age1pq1cd[... 1950 more characters ...]</pre> </dd> 
 

</dl>
<p>Convert an identity to a recipient:</p>
<dl> 
 
<dd> <pre>$ age-keygen -y key.txt
age1pq1cd[... 1950 more characters ...]</pre> </dd> 
 

</dl> <h2>SEE ALSO</h2>
<p>age(1), age-inspect(1)</p> <h2>AUTHORS</h2>
<p>Filippo Valsorda <i>age@filippo.io</i></p>
