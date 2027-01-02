---
title: "getmlst(1)"
name: "getmlst"
section: "1"
letter: "g"
url: "/docs/linux/man/1-getmlst/"
description: "getmlst – Download MLST datasets by speciesfrom pubmlst.org."
---

<p>getmlst – Download MLST datasets by speciesfrom pubmlst.org.</p> <h2>SYNOPSIS</h2>
<pre><code>getmlst [-h] [--repository_url URL] --species NAME [--force_scheme_name]</code></pre><h2>DESCRIPTION</h2>
<p>Download MLST datasets from this site: http://pubmlst.org/data/ by parsing an xml file (http://pubmlst.org/data/dbases.xml).</p>
<p>Data is downloaded for a species determined by the user:</p>
<dl> 
 
<dd>- profiles (maps STs to allele numbers)</dd> 
 
<dd>- numbered sequences for each locus in the scheme</dd>
</dl>
<p>In addition, the alleles are concatenated together for use with SRST2.</p>
<p>A log file is also generated in the working directory, detailing the time, date and location of all files downloaded, as well as the &lt;retrieved&gt; tag which tells us when the XML entry was last updated.</p>
<p>If the species name input by the user matches multiple &lt;species&gt; in the xml file, the script simply reports the possible matches so the user can try again.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--repository_url</b> URL</dt> 
<dd>URL for MLST repository XML index</dd> 
<dt><b>--species</b> NAME</dt> 
<dd>The name of the species that you want to download (e.g. &quot;Escherichia coli&quot;)</dd> 
<dt><b>--force_scheme_name</b></dt> 
<dd>Flage to force downloading of specific scheme name (e.g. &quot;Clostridium difficile&quot;)</dd>
</dl> <h2>EXAMPLE</h2>
<p>getmlst --species &quot;Escherichia coli#1&quot;</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
