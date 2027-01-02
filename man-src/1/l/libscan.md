---
title: "libscan(1)"
name: "libscan"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libscan/"
description: "libscan – Diagnostic searches for protein families."
---

<p>libscan – Diagnostic searches for protein families.</p> <h2>SYNOPSIS</h2>
<p>libscan -mode list -grib boolean -henik boolean -hmm boolean -sam boolean -pssm boolean -sig boolean -hmmpath string -hmmextn string -hmmoutpath string -hmmoutextn string -sampath string -samextn string -samoutpath string -samoutextn string -pssmpath string -pssmextn string -niter integer -thresh float -maxhit integer -pssmoutpath string -pssmoutextn string -gbvpath string -gbvextn string -gbvgapo float -gbvgape float -gbvoutpath string -gbvoutextn string -hnfpath string -hnfextn string -hnfgapo float -hnfgape float -hnfoutpath string -hnfoutextn string -sigpath string -sigextn string -nterm list -sub matrixf -siggapo float -siggape float -sigoutpath string -sigoutextn string -db seqset -scopf infile</p><p>libscan -help</p><h2>DESCRIPTION</h2>
<p><b>libscan</b> is a command line program from EMBOSS (“the European Molecular Biology Open Software Suite”). It is part of the &quot;Protein:3D Structure&quot; command group(s).</p> <h2>OPTIONS</h2>
<p><b>-mode</b> <i>list</i></p>
<p>libscan runs in one of two modes either (i) database search mode or (ii) library screen mode. In database search mode libscan reads one or more directories each containing a single type of discriminating element, the permitted types are sparse sequence signature, Gribskov profile, Henikoff profile or hidden Markov model. In library screen mode, libscan reads a sequence set, screens each sequence against the library (directories of discriminating elements) and writes a library scan file (of top-scoring families) for each one. Default value: 2</p>
<p><b>-grib</b> <i>boolean</i></p>
<p>Default value: N</p>
<p><b>-henik</b> <i>boolean</i></p>
<p>Default value: N</p>
<p><b>-hmm</b> <i>boolean</i></p>
<p>Default value: N</p>
<p><b>-sam</b> <i>boolean</i></p>
<p>Default value: N</p>
<p><b>-pssm</b> <i>boolean</i></p>
<p>Default value: Y</p>
<p><b>-sig</b> <i>boolean</i></p>
<p>Default value: N</p>
<p><b>-hmmpath</b> <i>string</i></p>
<p>Default value: ./lib/</p>
<p><b>-hmmextn</b> <i>string</i></p>
<p>Default value: .hmm</p>
<p><b>-hmmoutpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-hmmoutextn</b> <i>string</i></p>
<p>Default value: .hmmout</p>
<p><b>-sampath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-samextn</b> <i>string</i></p>
<p>Default value: .mod</p>
<p><b>-samoutpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-samoutextn</b> <i>string</i></p>
<p>Default value: .samout</p>
<p><b>-pssmpath</b> <i>string</i></p>
<p>Default value: /data/structure/lib/pssm/</p>
<p><b>-pssmextn</b> <i>string</i></p>
<p>Default value: .chk</p>
<p><b>-niter</b> <i>integer</i></p>
<p>Default value: 1</p>
<p><b>-thresh</b> <i>float</i></p>
<p>Default value: 100</p>
<p><b>-maxhit</b> <i>integer</i></p>
<p>Default value: 1000</p>
<p><b>-pssmoutpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-pssmoutextn</b> <i>string</i></p>
<p>Default value: .pssmout</p>
<p><b>-gbvpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-gbvextn</b> <i>string</i></p>
<p>Default value: .grib</p>
<p><b>-gbvgapo</b> <i>float</i></p>
<p>Default value: 10.0</p>
<p><b>-gbvgape</b> <i>float</i></p>
<p>Default value: 0.5</p>
<p><b>-gbvoutpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-gbvoutextn</b> <i>string</i></p>
<p>Default value: .gribout</p>
<p><b>-hnfpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-hnfextn</b> <i>string</i></p>
<p>Default value: .henik</p>
<p><b>-hnfgapo</b> <i>float</i></p>
<p>Default value: 10.0</p>
<p><b>-hnfgape</b> <i>float</i></p>
<p>Default value: 0.5</p>
<p><b>-hnfoutpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-hnfoutextn</b> <i>string</i></p>
<p>Default value: .henikout</p>
<p><b>-sigpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-sigextn</b> <i>string</i></p>
<p>Default value: .sig</p>
<p><b>-nterm</b> <i>list</i></p>
<p>Default value: 1</p>
<p><b>-sub</b> <i>matrixf</i></p>
<p>Default value: EBLOSUM62</p>
<p><b>-siggapo</b> <i>float</i></p>
<p>Default value: 10.0</p>
<p><b>-siggape</b> <i>float</i></p>
<p>Default value: 0.5</p>
<p><b>-sigoutpath</b> <i>string</i></p>
<p>Default value: ./</p>
<p><b>-sigoutextn</b> <i>string</i></p>
<p>Default value: .sigout</p>
<p><b>-db</b> <i>seqset</i></p>
<p>In database search mode libscan scans each discriminating element against a sequence set. In library screen mode, libscan reads a sequence set and screens each sequence against the library (directories of disciminating elements) Default value: 49142.vdhf</p>
<p><b>-scopf</b> <i>infile</i></p>
<p>In either mode, a 'scop classification file' is required as a source of family classification data. A scop classification file contains classification and other data for domains from the scop database. The file is in embl-like format and is generated by scopparse. Domain sequence information can be added to the file by using scopseqs. Default value: /data/structure/dcf/scop_raw.dcf</p> <h2>BUGS</h2>
<p>Bugs can be reported to the Debian Bug Tracking system (http://bugs.debian.org/emboss), or directly to the EMBOSS developers (http://sourceforge.net/tracker/?group_id=93650&amp;atid=605031).</p> <h2>SEE ALSO</h2>
<p>libscan is fully documented via the <b>tfm</b>(1) system.</p> <h2>AUTHOR</h2>
<p><b>Debian Med Packaging Team</b> &lt;debian-med-packaging@lists.alioth.debian.org&gt;</p>
<p>Wrote the script used to autogenerate this manual page.</p> <h2>COPYRIGHT</h2>
<p>This manual page was autogenerated from an Ajax Control Definition of the EMBOSS package. It can be redistributed under the same terms as EMBOSS itself.</p>
