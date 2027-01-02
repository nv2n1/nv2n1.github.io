---
title: "cif_split(1)"
name: "cif_split"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_split/"
description: "cif_split – split CIF files into separate files with one data_ section each. This script parses given CIF files to separate the data blocks, so is capable of splitting non-correctly formatted and nested CIF files."
---

<p>cif_split – split CIF files into separate files with one data_ section each. This script parses given CIF files to separate the data blocks, so is capable of splitting non-correctly formatted and nested CIF files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_split --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Split CIF files into separate files with one data_ section each.</p>
<p>This script parses given CIF files to separate the data blocks, so is capable of splitting non-correctly formatted and nested CIF files.</p>
 <h2>OPTIONS</h2>
<p>-o, --output-dir out/ <br/> Put all split files into the directory out/.</p>

<p>-p, --prefixed, --output-prefixed <br/> Print split data blocks to the STDOUT, each line <br/> prefixed by the data block name. Do not create any files.</p>

<p>--output-tar <br/> Produce TAR archive with split files to the STDOUT.</p>

<p>-h, --add-cif-header header_file.cif <br/> Prepend each of the output files with the comments <br/> from the beginning of the specified file.</p>

<p>--split-global-data-block <br/> Put the 'data_global' data block (if any) to each <br/> split file (default).</p>
<p>--do-not-split-global-data-block,</p>
<p>--dont-split-global-data-block,</p>
<p>--no-split-global-data-block <br/> Do not treat 'data_global' data block (if any) as <br/> special.</p>

<p>--uniquify-file-names <br/> Postfix duplicated data block names with numbers to <br/> create unique file names.</p>
<p>--no-uniquify-file-names <br/> Put data blocks with the same name to the same file, <br/> i.e., append (default).</p>

<p>-v, --verbose <br/> Print names of the generated files to STDERR.</p>
<p>-q, --quiet <br/> Do not print file names to STDERR.</p>

<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing.</p>

<p>--cif-input <br/> Use CIF format for input (default).</p>
<p>--json-input <br/> Use JSON format for input.</p>
<p>--cif-output <br/> Use CIF format for output (default).</p>
<p>--json-output <br/> Use JSON format for output.</p>
<p>--cif <br/> Use CIF format for both input and output (default).</p>
<p>--json <br/> Use JSON format for both input and output.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_split bugs using e-mail: cod-bugs@ibt.lt</p>
