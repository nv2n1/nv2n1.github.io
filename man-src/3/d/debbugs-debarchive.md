---
title: "Debbugs::DebArchive(3)"
name: "debbugs-debarchive"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debbugs-debarchive/"
description: "Debbugs::DebArchive – Routines for reading files from Debian archives"
---

<p>Debbugs::DebArchive -- Routines for reading files from Debian archives</p> <h2>SYNOPSIS</h2>
<pre><code>use Debbugs::DebArchive;
   read_packages('/srv/mirrors/ftp.debian.org/ftp/dist',
                 sub { print map {qq($_\n)} @_ },
                 Term::ProgressBar-&gt;new(),
                );</code></pre><h2>DESCRIPTION</h2>
<p>This module implements a set of routines for reading Packages.gz, Sources.gz and Release files from the dists directory of a Debian archive.</p> <h2>BUGS</h2>
<p>None known.</p>
<dl> 
<dt>read_release_file</dt> 
<dd> <pre>     read_release_file('stable/Release')
    </pre> <p>Reads a Debian release file and returns a hashref of information about the release file, including the Packages and Sources files for that distribution</p> </dd> 
<dt>read_packages</dt> 
<dd> <pre>     read_packages($dist_dir,$callback,$progress)
    </pre> </dd>
</dl> <dl> 
<dt>dist_dir</dt> 
<dd>Path to dists directory</dd> 
<dt>callback</dt> 
<dd>Function which is called with key, value pairs of suite, arch, component, Package, Source, Version, and Maintainer information for each package in the Packages file.</dd> 
<dt>progress</dt> 
<dd>Optional Term::ProgressBar object to output progress while reading packages.</dd>
</dl>
