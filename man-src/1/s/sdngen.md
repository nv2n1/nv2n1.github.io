---
title: "sdngen(1)"
name: "sdngen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sdngen/"
description: "sdngen – SDF Tuning File Generator"
---

<p>sdngen – SDF Tuning File Generator</p> <h2>PURPOSE</h2>
<p><i>sdngen</i> extracts SDF template information from a <i>FrameMaker</i> template.</p> <h2>USAGE</h2>
<pre> usage  : sdngen [-h[help]] [-o[out_ext]]
         [-l[log_ext]] [-O[out_dir]] [-p para_root]
         [-f font_root] [-t tbl_root]
         [-e existing_template] file ...
purpose: generate an SDF template from a Frame one
version: 2.000    (SDF 2.001)
</pre>
<p>The options are:</p>

<pre> Option       Description
 -h           display help on options
 -o           output file extension
 -l           log file extension
 -O           output to input file's (or explicit) directory
 -p           default parent for a paragraph format
 -f           default parent for a font format
 -t           default parent for a table format
 -e           existing template file
</pre> <h2>DESCRIPTION</h2>
<p>The -h option provides help. If it is specified without a parameter, a brief description of each option is displayed. To display the attributes for an option, specify the option letter as a parameter.</p>
<p>By default, generated output goes to standard output. To direct output to a file per input file, use the -o option to specify an extension for output files. If the -o option is specified without a parameter, an extension of <i>out</i> is assumed.</p>
<p>Likewise, error messages go to standard error by default. Use the -l option to create a log file per input file. If the -l option is specified without a parameter, an extension of <i>log</i> is assumed.</p>
<p>By default, generated output and log files are created in the current directory. Use the -O option to specify an explicit output directory. If the -O option is specified without a parameter, the input file's directory is used.</p>
<p>The -p option can be used to specify the root paragraph format from which others are derived. The default paragraph root is <i>Body</i>.</p>
<p>The -f option can be used to specify the root font (i.e. phrase) format from which others are derived. The default font root is <i>Emphasis</i>.</p>
<p>The -t option can be used to specify the root table format from which others are derived. The default table root is <i>Format A</i>.</p>
<p>As formats often appear in families (e.g. Heading1, Heading2, etc.), <i>sdngen</i> will use the (alphabetically) previous format as the parent if it makes a better parent (i.e. there are less differences) than the default one.</p>
<p>If a template already exists, it can be specified using the -e option. In this case, <i>sdngen</i> will get as much information as it can from that file including:</p>
<ul> <li>the root format for each type</li> <li>the order of formats within a type</li> <li>the parent for each format.</li>
</ul>
<p>Within each type, formats which are unknown in the existing template are output after those that are known.</p> <h2>EXAMPLES</h2>
<p>To generate an SDF tuning file file:</p>

<pre>     sdngen -osdn mytemplate.mif
</pre>
<p>This will create a template file called <i>mytemplate.sdn</i>.</p>
