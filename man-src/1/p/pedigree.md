---

title: "pedigree(1)"
name: "pedigree"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pedigree/"
description: "pedigree – create a TeX file for pedigree from a csv file"
---

<p>pedigree – create a TeX file for pedigree from a csv file</p> <h2>SYNOPSIS</h2>
<p>pedigree [-c configuration_file] [-d] [-o output_file] [-s start_id] input_file</p><p>pedigree -v</p><h2>DESCRIPTION</h2>
<p>The program converts a comma separated <i>input_file</i> into a TeX file with pst-pdgr macros.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>configuration_file</i></dt> 
<dd>The configuration file to read along with the system-wide and user's configuration files</dd> 
<dt><b>-d</b></dt> 
<dd>Debug mode on</dd> 
<dt><b>-o</b> -<i>output_file</i></dt> 
<dd>The ouput file instead of <i>input_file.tex</i></dd> 
<dt><b>-s</b> -<i>start_id</i></dt> 
<dd>If this option is selected, the pedigree is constructed starting from the node with the Id i&lt;start_id&gt;. Otherwise it is started from the proband node. <p>This option allows to create pedigrees with multiple probands or absent probands, or show people who are not proband's relatives.</p> </dd> 
<dt><b>-v</b></dt> 
<dd>Print version information</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/pedigree.cfg</b></dt> 
<dd>Global configuration file</dd> 
<dt><b></b><b>$HOME</b><b>/.pedigreerc</b></dt> 
<dd>User configuration file</dd>
</dl> <h2>SEE ALSO</h2>
<p>The manual distributed with this program describes the format of the configuration file and the input file.</p>
<p>The library functions are described in <b>Pedigree::Language</b>(3), <b>Pedigree::Parser</b>(3), <b>Pedigree::Node</b>(3), <b>Pedigree::PersonNode</b>(3), <b>Pedigree::MarriageNode</b>(3), <b>Pedigree::Area</b>(3).</p> <h2>AUTHOR</h2>
<p>Boris Veytsman, Leila Akhmadeeva, 2006-2022</p>
