---
title: "search_overview(1)"
name: "search_overview"
section: "1"
letter: "s"
url: "/docs/linux/man/1-search_overview/"
description: "search_overview – Render a SearchIO parser report into a simple overview graphic"
---

<p>search_overview -- Render a SearchIO parser report into a simple overview graphic</p> <h2>SYNOPSIS</h2>
<pre><code>search_overview -i filename [-f format] [-o outputfilename] [--labels]</code></pre><h2>DESCRIPTION</h2>
<p>This script will take any Bio::SearchIO parseable report and turn it into a simple overview graphic of the report. For our purposes we are assuming BLAST and the BLAST scores when assigning colors. Output is a PNG format file.</p>
<p>This is not intended to be an overly customized script, rather it should probably just be either a quick and dirty look at a report or a starting point for more complicated implementations.</p>
<p>The color is determined by the hit score which is currently pegged to the NCBI scheme which looks like this</p>

<pre> RED     E&lt;gt&gt;= 200 
 PURPLE  80-200
 GREEN   50-80
 BLUE    40-50
 BLACK   E&lt;lt&gt;40
</pre>
<p>Options: <br/> -i/--input The input filename, otherwise input is assumed from STDIN <br/> -o/--output The output filename, this is optional, if you do not <br/> provide the output filename the script will create a file <br/> using the name of the query sequence and will process <br/> all the sequences in the file. If an output filename <br/> IS provided the script will only display an image for the <br/> first one. <br/> -f/--format The SearchIO format parser to use, if not provided <br/> SearchIO will guess based on the file extension. <br/> -l/--labels Display the hit sequence name as a label in the overview. <br/> For lots of sequences this will make the image very long <br/> so by default it is turned off.</p> <h2>AUTHOR Jason Stajich</h2>
<p>Jason Stajich, jason[-at-]open-bio[-dot-]org.</p>
