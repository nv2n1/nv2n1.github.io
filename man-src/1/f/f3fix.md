---
title: "f3fix(1)"
name: "f3fix"
section: "1"
letter: "f"
url: "/docs/linux/man/1-f3fix/"
description: "f3fix – edit the partition table of a fake flash drive"
---

<p><b>f3fix </b>- edit the partition table of a fake flash drive</p> <h2>SYNOPSIS</h2>
<pre><code> f3fix [-bnks?V] [-a SEC-NUM] [-d TYPE] [-f TYPE] [-l SEC-NUM]
          [--first-sec=SEC-NUM] [--boot] [--disk-type=TYPE] [--fs-type=TYPE]
          [--last-sec=SEC-NUM] [--no-boot] [--list-disk-types]
          [--list-fs-types] [--help] [--usage] [--version] &lt;DISK_DEV&gt;</code></pre><h2>DESCRIPTION</h2>
<p>F3 stands for Fight Flash Fraud, or Fight Fake Flash.</p>
<p><b>f3fix</b> is useful to edit the partition table of a fake flash drive to have a single partition that fully covers the real capacity of the drive.</p>
<p>Warning: THIS COMMAND IS EXPERIMENTAL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-a</b>, <b>--first-sec</b>=<i>SEC-NUM</i></b></dt> 
<dd>Sector where the partition starts.</dd> 
<dt><b><b>-b</b>, <b>--boot</b></b></dt> 
<dd>Mark the partition for boot.</dd> 
<dt><b><b>-d</b>, <b>--disk-type</b>=<i>TYPE</i></b></dt> 
<dd>Disk type of the partition table.</dd> 
<dt><b><b>-f</b>, <b>--fs-type</b>=<i>TYPE</i></b></dt> 
<dd>Type of the file system of the partition.</dd> 
<dt><b><b>-l</b>, <b>--last-sec</b>=<i>SEC-NUM</i></b></dt> 
<dd>Sector where the partition ends.</dd> 
<dt><b><b>-n</b>, <b>--no-boot</b></b></dt> 
<dd>Do not mark the partition for boot.</dd> 
<dt><b><b>-k</b>, <b>--list-disk-types</b></b></dt> 
<dd>List all supported disk types.</dd> 
<dt><b><b>-s</b>, <b>--list-fs-types</b></b></dt> 
<dd>List all supported types of file systems.</dd> 
<dt><b>-?, <b>--help</b></b></dt> 
<dd>Give this help list.</dd> 
<dt><b><b>--usage</b></b></dt> 
<dd>Give a short usage message.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print program version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>f3brew</b>(1), <b>f3probe</b>(1), <b>f3read</b>(1), <b>f3write</b>(1)</p> <h2>AUTHOR</h2>
<p>The F3 was written by Michel Machado &lt;michel@digirati.com.br&gt;.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
