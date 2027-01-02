---
title: "Genome::Env::GENOME_SW(3)"
name: "genome-env-genome_sw"
section: "3"
letter: "g"
url: "/docs/linux/man/3-genome-env-genome_sw/"
description: "GENOME_SW – Database root directory"
---

<p>GENOME_SW – Database root directory</p> <h2>DESCRIPTION</h2>
<p>The GENOME_SW environment variable is the root directory for data base storage.</p> <h2>DEFAULT VALUE</h2>
<p>The Genome::Sys module typically leans on OS package management where advanced package management exists (Debian/Ubuntu, RedHat, etc.)</p>
<p>This path is a fallback for systems with locally produced software which is not packaged:</p>

<pre> /var/lib/genome/sw
</pre>
