---
title: "Genome::Sys(3)"
name: "genome-sys"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-sys/"
description: "Genome::Sys – System layer"
---

<p>Genome::Sys – System layer</p> <h2>VERSION</h2>
<p>This document describes Genome::Sys version 0.05.</p> <h2>SYNOPSIS</h2>
<pre><code>use Genome;
my $dir = Genome::Sys-&gt;dbpath('cosmic', 'latest');</code></pre><h2>DESCRIPTION</h2>
<p>Genome::Sys is a simple layer on top of OS-level concerns, including those automatically handled by the analysis system, like database cache locations.</p> <h2>METHODS</h2> <h3>swpath($name,$version)</h3>
<p>Return the path to a given executable, library, or package.</p>
<p>This is a wrapper for the OS-specific strategy for managing multiple versions of software packages, (i.e. /etc/alternatives for Debian/Ubuntu)</p>
<p>The GENOME_SW environment variable contains a colon-separated lists of paths which this falls back to. The default value is /var/lib/genome/sw/.</p> <h3>dbpath($name,$version)</h3>
<p>Return the path to the preprocessed copy of the specified database. (This is in lieu of a consistent API for the database in question.)</p>
<p>The GENOME_DB environment variable contains a colon-separated lists of paths which this falls back to. The default value is /var/lib/genome/db/.</p>
