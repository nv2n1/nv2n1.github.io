---
title: "bi2cf(6)"
name: "bi2cf"
section: "6"
letter: "b"
url: "/docs/linux/man/6-bi2cf/"
description: "NAME bi2cf – a map conversion tool for Crimson Fields"
---

<p> <br/> <br/> <b>NAME</b> <br/> bi2cf - a map conversion tool for Crimson Fields</p>
<p> <br/> <br/> <b>SYNOPSIS</b> <br/>
</p>
<p><b>bi2cf</b> <i>mapname</i> [-p 1|2] [-f b|1|2|h] [-l] [-t <i>mapname</i>] [-i <i>mapinfo</i>] [-o <i>outfile</i>] [-d <i>mapdir</i>] [-O <i>destdir</i>] [-q]</p>
<p><b>bi2cf</b> {-h | -v}</p>
<p> <br/> <br/> <b>DESCRIPTION</b> <br/>
</p>
<p><b>bi2cf</b> is a map conversion tool for Crimson Fields. It takes the data files of maps from Battle Isle, Battle Isle Data Disk 1 or 2, or History Line 1914-1918 and converts them into map sources usable with the <b>cfed</b>(6) map compiler for Crimson Fields. <b>bi2cf</b> can handle both uncompressed maps and levels crunched with TPWM.</p>
<p>For some units and tiles there are no corresponding counterparts in Crimson Fields. These cases are mapped to similar ones if available. As a result some maps will not be as balanced as the originals, others may be unwinnable, and still others may even fail to compile. If this happens the map in question needs to be adjusted manually.</p>
<p> <br/> <br/> <b>OPTIONS</b> <br/>
</p>
<p><b>-d</b> <i>mapdir</i></p>
<p>Set the location of the Battle Isle map files.</p>
<p><b>-f</b> b|1|2|h</p>
<p>Force map type to Battle Isle / BI Data Disk 1 / BI Data Disk 2 / History Line, respectively. Use this option when map format autodetection does not work correctly. Maps from BI Data Disk 1 will always be detected as standard Battle Isle maps, so you have to use <b>-f 1</b> in that case.</p>
<p><b>-h</b></p>
<p>Print a usage message on standard output and exit.</p>
<p><b>-i</b> <i>mapinfo</i></p>
<p>Set map info message.</p>
<p><b>-l</b></p>
<p>Skip last row and column of the map. This is necessary for maps from the PC version of Battle Isle.</p>
<p><b>-o</b> <i>outfile</i></p>
<p>Write map to file <i>outfile</i>. Default file name is mapname.src.</p>
<p><b>-O</b> <i>destdir</i></p>
<p>Set target directory for the converted map. This setting is ignored if a map name was given using the <b>-t</b> option.</p>
<p><b>-p</b> 1|2</p>
<p>Set default number of players for this map.</p>
<p><b>-q</b></p>
<p>Run quietly. Don´t print processing information on standard output.</p>
<p><b>-t</b> <i>mapname</i></p>
<p>Set title and file name for the converted map. Default is maptype-mapname.</p>
<p><b>-v</b></p>
<p>Print version information on standard output and exit.</p>
<p> <br/> <br/> <b>SEE ALSO</b> <br/>
</p>
<p><b>cfed</b>(6), <b>crimson</b>(6)</p>
<p> <br/> <br/> <b>COPYRIGHT</b> <br/>
</p>
<p>Copyright © 2002 Florian Dietrich</p>
<p>This software is distributed under the terms of the <b>GNU General Public License</b>[1] (GPL).</p>
<p> <br/> <br/> <b>AUTHOR</b> <br/>
</p>
<p><b>Florian Dietrich</b> &lt;n8flo@yahoo.de&gt;</p>
<p>Author.</p>
<p> <br/> <br/> <b>NOTES</b> <br/>
</p>
<dl> 
<dt> 1.</dt> 
<dd>GNU General Public License</dd>
</dl>
<p>http://www.gnu.org/copyleft/gpl.html</p>
