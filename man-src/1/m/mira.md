---
title: "mira(1)"
name: "mira"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mira/"
description: "mira – The Genome and EST Sequence Assembly System"
---

<p>mira – The Genome and EST Sequence Assembly System</p> <h2>DESCRIPTION</h2>
<p>The mira genome and RNA assembler is a specialised assembler for sequencing projects classified as 'hard' due to high number of similar repeats.</p>
<p>The assembler is routinely used for such various tasks as mutation detection in different cell types, similarity analysis of transcripts between organisms, and pristine assembly of sequences from various sources for oligo design in clinical microarray experiments.</p>
<p>The purpose of the <b>mira</b> executable is to assemble sequencing data.</p> <h2>SYNOPSIS</h2>
<pre><code>mira [OPTION] manifest_file [manifest_file] ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> / <b>--cwd=</b>directory</dt> 
<dd>Change working directory</dd> 
<dt><b>-h</b> / <b>--help</b></dt> 
<dd>Print short help and exit</dd> 
<dt><b>-m</b> / <b>--mcheck</b></dt> 
<dd>Only check the manifest file, then exit.</dd> 
<dt><b>-M</b> / <b>--mdcheck</b></dt> 
<dd>Only check the manifest file and presence of data files, then exit.</dd> 
<dt><b>-r</b> / <b>--resume</b></dt> 
<dd>Resume an interrupted assembly</dd> 
<dt><b>-t</b> / <b>--thread</b></dt> 
<dd>Force number of threads (overrides equivalent -GE:not manifest entry).</dd> 
<dt><b>-v</b> / <b>--version</b></dt> 
<dd>Print version and exit</dd>
</dl> <h2>SEE ALSO</h2>
<p>miraconvert(1), mirabait(1)</p>
<p>A more extensive documentation is provided in the MIRA manual available online at</p>
<dl> 
 
<dd>http://mira-assembler.sourceforge.net/docs/DefinitiveGuideToMIRA.html</dd>
</dl>
<p>On Debian, this can be installed with the mira-doc package and can then be found at /usr/share/doc/mira-assembler/DefinitiveGuideToMIRA.html. On other systems, you may want to check in /usr/local/share/mira/doc or run &quot;locate DefinitiveGuideToMIRA&quot; to find it locally.</p>
<p>You can also subscribe one of the MIRA mailing lists at</p>
<dl> 
 
<dd>http://www.chevreux.org/mira_mailinglists.html</dd>
</dl>
<p>After subscribing, mail general questions to the MIRA talk mailing list:</p>
<dl> 
 
<dd>mira_talk@freelists.org</dd>
</dl> <h2>BUGS</h2>
<p>To report bugs or ask for features, please use the ticketing system at:</p>
<dl> 
 
<dd>http://sourceforge.net/projects/mira-assembler/</dd>
</dl> <h2>AUTHOR</h2>
<p>The author of the mira code is Bastien Chevreux &lt;bach@chevreux.org&gt;</p>
<p>This manual page was written by Andreas Tille &lt;tille@debian.org&gt; and Bastien Chevreux &lt;bach@chevreux.org&gt; but can be freely used for any other distribution.</p>
