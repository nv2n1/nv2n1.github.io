---
title: "bp_process_wormbase.pl(1)"
name: "bp_process_wormbase-pl"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bp_process_wormbase-pl/"
description: "bp_process_wormbase.pl – Massage WormBase GFF files into a version suitable for the Generic Genome Browser"
---

<p>bp_process_wormbase.pl – Massage WormBase GFF files into a version suitable for the Generic Genome Browser</p> <h2>SYNOPSIS</h2>
<pre><code>  % bp_process_wormbase.pl ./WS61 &gt; wormbase.gff</code></pre><h2>DESCRIPTION</h2>
<p>This script massages the Wormbase GFF files located at ftp://www.wormbase.org/pub/wormbase/GENE_DUMPS into a version of the GFF format suitable for display by the generic genome browser. It mainly adds comments to the annotations and designates certain well-spaced genetic loci as framework landmarks.</p>
<p>This script requires the AcePerl distribution, which is available on CPAN (look for the &quot;Ace&quot; module).</p>
<p>To use this script, get the WormBase GFF files from the FTP site listed above and place them in a directory. It might be a good idea to name the directory after the current release, such as WS61. You do not need to uncompress the files.</p>
<p>Then give that directory as the argument to this script and capture the script's output to a file:</p>

<pre>  % bp_process_wormbase.pl ./WS61 &gt; wormbase.gff
</pre>
<p>It may take a while before you see output from this script, since it must first fetch gene and protein database from the remote AceDB running at www.wormbase.org. The wormbase.gff file can then be loaded into a Bio::DB::GFF database using the following command:</p>

<pre>  % bulk_load_gff.pl -d &lt;databasename&gt; wormbase.gff
</pre> <h2>SEE ALSO</h2>
<p>Bio::DB::GFF, bulk_load_gff.pl, load_gff.pl</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lstein@cshl.org&gt;</p>
<p>Copyright (c) 2002 Cold Spring Harbor Laboratory</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See DISCLAIMER.txt for disclaimers of warranty.</p>
