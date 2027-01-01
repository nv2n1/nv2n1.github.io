---
title: "gt-fingerprint(1)"
name: "gt-fingerprint"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-fingerprint/"
description: "gt-fingerprint – Compute MD5 fingerprints for each sequence given in a set of sequence files."
---

<p>gt-fingerprint – Compute MD5 fingerprints for each sequence given in a set of sequence files.</p> <h2>SYNOPSIS</h2>
<pre><code>gt fingerprint [option ...] sequence_file [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>-check</b> [<i>filename</i>]</p>
<p>compare all fingerprints contained in the given checklist file with checksums in given sequence_files(s). The comparison is successful, if all fingerprints given in checkfile can be found in the sequence_file(s) in the exact same quantity and vice versa. (default: undefined)</p>
<p><b>-duplicates</b> [<i>yes|no</i>]</p>
<p>show duplicate fingerprints from given sequence_file(s). (default: no)</p>
<p><b>-extract</b> [<i>string</i>]</p>
<p>extract the sequence(s) with the given fingerprint from sequence file(s) and show them on stdout. (default: undefined)</p>
<p><b>-width</b> [<i>value</i>]</p>
<p>set output width for FASTA sequence printing (0 disables formatting) (default: 0)</p>
<p><b>-o</b> [<i>filename</i>]</p>
<p>redirect output to specified file (default: undefined)</p>
<p><b>-gzip</b> [<i>yes|no</i>]</p>
<p>write gzip compressed output file (default: no)</p>
<p><b>-bzip2</b> [<i>yes|no</i>]</p>
<p>write bzip2 compressed output file (default: no)</p>
<p><b>-force</b> [<i>yes|no</i>]</p>
<p>force writing to output file (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p>
<p>If neither option <i>-check</i> nor option <i>-duplicates</i> is used, the fingerprints for all sequences are shown on stdout.</p>
<p>Fingerprint of a sequence is case insensitive. Thus MD5 fingerprint of two identical sequences will be the same even if one is soft-masked.</p> <h2>EXAMPLES</h2>
<p>Compute (unified) list of fingerprints:</p>
 <pre>$ gt fingerprint U89959_ests.fas | sort | uniq &gt; U89959_ests.checklist_uniq</pre> <p>Compare fingerprints:</p>
 <pre>$ gt fingerprint -check U89959_ests.checklist_uniq U89959_ests.fas
950b7715ab6cc030a8c810a0dba2dd33 only in sequence_file(s)</pre> <p>Make sure a sequence file contains no duplicates (not the case here):</p>
 <pre>$ gt fingerprint -duplicates U89959_ests.fas
950b7715ab6cc030a8c810a0dba2dd33        2
gt fingerprint: error: duplicates found: 1 out of 200 (0.500%)</pre> <p>Extract sequence with given fingerprint:</p>
 <pre>$ gt fingerprint -extract 6d3b4b9db4531cda588528f2c69c0a57 U89959_ests.fas
&gt;SQ;8720010
TTTTTTTTTTTTTTTTTCCTGACAAAACCCCAAGACTCAATTTAATCAATCCTCAAATTTACATGATAC
CAACGTAATGGGAGCTTAAAAATA</pre> <h2>RETURN VALUES</h2>
<p>•0 everything went fine (<i>-check</i>: the comparison was successful; <i>-duplicates</i>: no duplicates found)</p>

<p>•1 an error occurred (<i>-check</i>: the comparison was not successful; <i>-duplicates</i>: duplicates found)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to https://github.com/genometools/genometools/issues.</p>
