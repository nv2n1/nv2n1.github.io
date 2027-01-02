---
title: "restrict(1)"
name: "restrict"
section: "1"
letter: "r"
url: "/docs/linux/man/1-restrict/"
description: "restrict – Report restriction enzyme cleavage sites in a nucleotide sequence"
---

<p>restrict – Report restriction enzyme cleavage sites in a nucleotide sequence</p> <h2>SYNOPSIS</h2>
<p>restrict -sequence seqall -datafile datafile -mfile datafile -sitelen integer -enzymes string -min integer -max integer -solofragment boolean -single boolean -blunt boolean -sticky boolean -ambiguity boolean -plasmid boolean -methylation boolean -commercial boolean -limit boolean -alphabetic boolean -fragments boolean -name boolean -outfile report</p><p>restrict -help</p><h2>DESCRIPTION</h2>
<p><b>restrict</b> is a command line program from EMBOSS (“the European Molecular Biology Open Software Suite”). It is part of the &quot;Nucleic:Restriction&quot; command group(s).</p> <h2>OPTIONS</h2> <h3>Input section</h3>
<p><b>-sequence</b> <i>seqall</i></p>

<p><b>-datafile</b> <i>datafile</i></p>

<p><b>-mfile</b> <i>datafile</i></p>
<p>Default value: Emethylsites.dat</p> <h3>Required section</h3>
<p><b>-sitelen</b> <i>integer</i></p>
<p>This sets the minimum length of the restriction enzyme recognition site. Any enzymes with sites shorter than this will be ignored. Default value: 4</p>
<p><b>-enzymes</b> <i>string</i></p>
<p>The name 'all' reads in all enzyme names from the REBASE database. You can specify enzymes by giving their names with commas between then, such as: 'HincII,hinfI,ppiI,hindiii'. The case of the names is not important. You can specify a file of enzyme names to read in by giving the name of the file holding the enzyme names with a '@' character in front of it, for example, '@enz.list'. Blank lines and lines starting with a hash character or '!' are ignored and all other lines are concatenated together with a comma character ',' and then treated as the list of enzymes to search for. An example of a file of enzyme names is: ! my enzymes HincII, ppiII ! other enzymes hindiii HinfI PpiI Default value: all</p> <h3>Advanced section</h3>
<p><b>-min</b> <i>integer</i></p>
<p>This sets the minimum number of cuts for any restriction enzyme that will be considered. Any enzymes that cut fewer times than this will be ignored. Default value: 1</p>
<p><b>-max</b> <i>integer</i></p>
<p>This sets the maximum number of cuts for any restriction enzyme that will be considered. Any enzymes that cut more times than this will be ignored. Default value: 2000000000</p>
<p><b>-solofragment</b> <i>boolean</i></p>
<p>This gives the fragment lengths of the forward sense strand produced by complete restriction by each restriction enzyme on its own. Results are added to the tail section of the report. Default value: N</p>
<p><b>-single</b> <i>boolean</i></p>
<p>If this is set then this forces the values of the mincuts and maxcuts qualifiers to both be 1. Any other value you may have set them to will be ignored. Default value: N</p>
<p><b>-blunt</b> <i>boolean</i></p>
<p>This allows those enzymes which cut at the same position on the forward and reverse strands to be considered. Default value: Y</p>
<p><b>-sticky</b> <i>boolean</i></p>
<p>This allows those enzymes which cut at different positions on the forward and reverse strands, leaving an overhang, to be considered. Default value: Y</p>
<p><b>-ambiguity</b> <i>boolean</i></p>
<p>This allows those enzymes which have one or more 'N' ambiguity codes in their pattern to be considered Default value: Y</p>
<p><b>-plasmid</b> <i>boolean</i></p>
<p>If this is set then this allows searches for restriction enzyme recognition site and cut positions that span the end of the sequence to be considered. Default value: N</p>
<p><b>-methylation</b> <i>boolean</i></p>
<p>If this is set then RE recognition sites will not match methylated bases. Default value: N</p>
<p><b>-commercial</b> <i>boolean</i></p>
<p>If this is set, then only those enzymes with a commercial supplier will be searched for. This qualifier is ignored if you have specified an explicit list of enzymes to search for, rather than searching through 'all' the enzymes in the REBASE database. It is assumed that, if you are asking for an explicit enzyme, then you probably know where to get it from and so all enzymes names that you have asked to be searched for, and which cut, will be reported whether or not they have a commercial supplier. Default value: Y</p> <h3>Output section</h3>
<p><b>-limit</b> <i>boolean</i></p>
<p>This limits the reporting of enzymes to just one enzyme from each group of isoschizomers. The enzyme chosen to represent an isoschizomer group is the prototype indicated in the data file 'embossre.equ', which is created by the program 'rebaseextract'. If you prefer different prototypes to be used, make a copy of embossre.equ in your home directory and edit it. If this value is set to be false then all of the input enzymes will be reported. You might like to set this to false if you are supplying an explicit set of enzymes rather than searching 'all' of them. Default value: Y</p>
<p><b>-alphabetic</b> <i>boolean</i></p>
<p>Default value: N</p>
<p><b>-fragments</b> <i>boolean</i></p>
<p>This gives the fragment lengths of the forward sense strand produced by complete restriction using all of the input enzymes together. Results are added to the tail section of the report. Default value: N</p>
<p><b>-name</b> <i>boolean</i></p>
<p>Default value: N</p>
<p><b>-outfile</b> <i>report</i></p>
 <h2>BUGS</h2>
<p>Bugs can be reported to the Debian Bug Tracking system (http://bugs.debian.org/emboss), or directly to the EMBOSS developers (http://sourceforge.net/tracker/?group_id=93650&amp;atid=605031).</p> <h2>SEE ALSO</h2>
<p>restrict is fully documented via the <b>tfm</b>(1) system.</p> <h2>AUTHOR</h2>
<p><b>Debian Med Packaging Team</b> &lt;debian-med-packaging@lists.alioth.debian.org&gt;</p>
<p>Wrote the script used to autogenerate this manual page.</p> <h2>COPYRIGHT</h2>
<p>This manual page was autogenerated from an Ajax Control Definition of the EMBOSS package. It can be redistributed under the same terms as EMBOSS itself.</p>
