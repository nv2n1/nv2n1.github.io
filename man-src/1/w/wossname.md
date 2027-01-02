---
title: "wossname(1)"
name: "wossname"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wossname/"
description: "wossname – Finds programs by keywords in their short description"
---

<p>wossname – Finds programs by keywords in their short description</p> <h2>SYNOPSIS</h2>
<p>wossname -search string [-explode boolean] [-allmatch boolean] [-showkeywords boolean] -emboss boolean -embassy boolean -showembassy string -colon boolean -gui boolean [-outfile outfile] [-html toggle] [-groups boolean] [-alphabetic boolean]</p><p>wossname -help</p><h2>DESCRIPTION</h2>
<p><b>wossname</b> is a command line program from EMBOSS (“the European Molecular Biology Open Software Suite”). It is part of the &quot;Documentation&quot; command group(s).</p> <h2>OPTIONS</h2> <h3>Input section</h3>
<p><b>-search</b> <i>string</i></p>
<p>Enter a word or words here and a case-independent search for it will be made in the one-line documentation, group names and keywords of all of the EMBOSS programs. If no keyword is specified, all programs will be listed.</p> <h3>Additional section</h3>
<p><b>-explode</b> <i>boolean</i></p>
<p>The groups that EMBOSS applications belong to have two forms, exploded and not exploded. The exploded group names are more numerous and often vaguely phrased than the non-exploded ones. The exploded names are formed from definitions of the group names that start like NAME1:NAME2 and which are then expanded into many combinations of the names as: 'NAME1', 'NAME2', 'NAME1 NAME2', NAME2 NAME1'. The non-expanded names are simply like: 'NAME1 NAME2'. Default value: N</p>
<p><b>-allmatch</b> <i>boolean</i></p>
<p>By default, all words in the search string must match. This option searches for a match to any word in a list of possibilities Default value: Y</p>
<p><b>-showkeywords</b> <i>boolean</i></p>
<p>Default value: N</p> <h3>Advanced section</h3>
<p><b>-emboss</b> <i>boolean</i></p>
<p>If you use this option then EMBOSS program documentation will be searched. If this option is set to be false, then only the EMBASSY programs will be searched (if the -embassy option is true). EMBASSY programs are not strictly part of EMBOSS, but use the same code libraries and share the same look and feel, but are generally developed by people who wish the programs to be outside of the GNU General Public License scheme Default value: Y</p>
<p><b>-embassy</b> <i>boolean</i></p>
<p>If you use this option then EMBASSY program documentation will be searched. If this option is set to be false, then only the EMBOSS programs will be searched (if the -emboss option is true). EMBASSY programs are not strictly part of EMBOSS, but use the same code libraries and share the same look and feel, but are generally developed by people who wish the programs to be outside of the GNU General Public License scheme Default value: Y</p>
<p><b>-showembassy</b> <i>string</i></p>
<p>If you use this option then this EMBASSY package program documentation will be searched. EMBASSY programs are not strictly part of EMBOSS, but use the same code libraries and share the same look and feel, but are generally developed by people who wish the programs to be outside of the GNU General Public License scheme</p>
<p><b>-colon</b> <i>boolean</i></p>
<p>The groups that EMBOSS applications belong to up to two levels, for example the primary group 'ALIGNMENT' has several sub-groups, or second-level groups, e.g.: CONSENSUS, DIFFERENCES, DOT PLOTS, GLOBAL, LOCAL, MULTIPLE. To aid programs that parse the output of wossname that require the names of these subgroups, a colon ':' will be placed between the first and second level of the group name if this option is true. Note: This does not apply if the group names have been exploded with the 'explode' option. Default value: N</p>
<p><b>-gui</b> <i>boolean</i></p>
<p>This option is intended to help those who are designing Graphical User Interfaces to the EMBOSS applications. Some EMBOSS programs are inappropriate for running in a GUI, these include other menu programs and interactive editors. This option allows you to only report those programs that can be run from a GUI Default value: N</p> <h3>Output section</h3>
<p><b>-outfile</b> <i>outfile</i></p>
<p>Default value: stdout</p> <h3>Html section</h3>
<p><b>-html</b> <i>toggle</i></p>
<p>If you are sending the output to a file, this will format it for displaying as a table in a WWW document. Default value: N</p>
<p><b>-groups</b> <i>boolean</i></p>
<p>If you use this option, then only the group names will be output to the file Default value: N</p>
<p><b>-alphabetic</b> <i>boolean</i></p>
<p>If you use this option, then you will get a single list of the program names and descriptions instead of the programs being listed in their functional groups. Default value: N</p> <h2>BUGS</h2>
<p>Bugs can be reported to the Debian Bug Tracking system (http://bugs.debian.org/emboss), or directly to the EMBOSS developers (http://sourceforge.net/tracker/?group_id=93650&amp;atid=605031).</p> <h2>SEE ALSO</h2>
<p>wossname is fully documented via the <b>tfm</b>(1) system.</p> <h2>AUTHOR</h2>
<p><b>Debian Med Packaging Team</b> &lt;debian-med-packaging@lists.alioth.debian.org&gt;</p>
<p>Wrote the script used to autogenerate this manual page.</p> <h2>COPYRIGHT</h2>
<p>This manual page was autogenerated from an Ajax Control Definition of the EMBOSS package. It can be redistributed under the same terms as EMBOSS itself.</p>
