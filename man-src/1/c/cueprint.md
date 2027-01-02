---
title: "cueprint(1)"
name: "cueprint"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cueprint/"
description: "cueprint – report disc and track information from a CUE or TOC file"
---

<p>cueprint – report disc and track information from a CUE or TOC file</p> <h2>SYNOPSIS</h2>
<pre><code>cueprint [ { -i format | --input-format=format } { -n number | --track-number=number } { -d template | --disc-template=template } { -t template | --track-template=template } ] [ file ... ]
cueprint -h | --help
cueprint -V | --version</code></pre><h2>DESCRIPTION</h2>
<p><b>cueprint</b> reports disc and track information from CUE and TOC files, which are typically created by compact disc ripping software.</p>
<p>By default, <b>cueprint</b> reports a default set of disc information, and a default set of information for each track on the disc. With options, the report can be restricted to a specific track, and the presentation of the disc and track information can be extensively customized using <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3)-style format strings (referred to here as ‘templates’ to avoid confusion with the concept of file format). All characters in a template are reproduced as-is in the output except for conversions (which begin with ‘<b>%</b>’) and escapes (which begin with ‘<b>\</b>’).</p>
<p>If no filenames are specified, <b>cueprint</b> reads from standard input, and an input format option <i>must</i> be specified. If one or more filenames is provided, but the input format option is not specified, the input format will be guessed based on each file's suffix (e.g., <i>.cue</i> or <i>.toc</i>). This heuristic is case-insensitive.</p> <h3>Conversions</h3>
<p>A conversion has the form ‘<b>%</b>[<b><i>flags</i></b>][<b><i>width</i></b>][<b>.<i>precision</i></b>]<b><i>type</i></b>’.</p>
<p><i>flags</i> may be zero or more of the following:</p>
<table> <tr style="border-bottom-style: solid;"> <td>Character</td> <td>Meaning</td> </tr> <tr> <td>-</td> <td>left-justify expansion</td> </tr> <tr> <td>+</td> <td>place sign before numbers</td> </tr> <tr> <td>‘ ’ (space)</td> <td>place a blank space before a positive number</td> </tr> <tr> <td>0</td> <td>pad numbers with zeroes</td> </tr>
</table>
<p><i>width</i> is the minimum field width. <i>precision</i> is the maximum width for strings. <i>type</i> is a single character which specifies the conversion type — apart from <b>%</b>, it is the only mandatory part of the conversion.</p>
<p>The available conversion types are presented in the table below; disc conversion types are presented in the left half of the table, and track conversion types in the right half. Disc template expansion characters are valid for both disc and track templates.</p>
<table> <tr style="border-bottom-style: solid;"> <td>Character</td> <td>Conversion</td> <td>Character</td> <td>Conversion</td> </tr> <tr> <td>A</td> <td>album arranger</td> <td>a</td> <td>track arranger</td> </tr> <tr> <td>C</td> <td>album composer</td> <td>c</td> <td>track composer</td> </tr> <tr> <td>G</td> <td>album genre</td> <td>g</td> <td>track genre</td> </tr> <tr> <td></td> <td></td> <td>i</td> <td>track ISRC</td> </tr> <tr> <td>M</td> <td>album message</td> <td>m</td> <td>track message</td> </tr> <tr> <td>N</td> <td>number of tracks</td> <td>n</td> <td>track number</td> </tr> <tr> <td>P</td> <td>album performer</td> <td>p</td> <td>track performer</td> </tr> <tr> <td>S</td> <td>album songwriter</td> </tr> <tr> <td>T</td> <td>album title</td> <td>t</td> <td>track title</td> </tr> <tr> <td>U</td> <td>album UPC/EAN</td> <td>u</td> <td>track ISRC (CD-TEXT)</td> </tr>
</table>
<p>Any other character used as a conversion type expands to itself. This is how a literal percent sign is placed in the template; i.e., ‘<b>%%</b>’ expands to ‘<b>%</b>’.</p> <h3>Escapes</h3>
<p>The recognized escapes are all single characters, and listed in the table below.</p>
<table> <tr style="border-bottom-style: solid;"> <td>Escape Sequence</td> <td>Expansion</td> </tr> <tr> <td>\a</td> <td>alert (bell)</td> </tr> <tr> <td>\b</td> <td>backspace</td> </tr> <tr> <td>\f</td> <td>formfeed</td> </tr> <tr> <td>\n</td> <td>newline</td> </tr> <tr> <td>\r</td> <td>carriage return</td> </tr> <tr> <td>\t</td> <td>horizontal tab</td> </tr> <tr> <td>\v</td> <td>vertical tab</td> </tr> <tr> <td>\0</td> <td>null</td> </tr>
</table>
<p>Any other character used after the ‘<b>\</b>’ in an escape sequence expands to itself. This is how a literal escape character is placed in the template; i.e., ‘<b>\\</b>’ expands to ‘<b>\</b>’.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b> <i>template</i>, <b>--disc-template=<i>template</i></b></dt> 
<dd>set disc template (see <b>Conversions</b> )</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>displays a usage message and exits.</dd> 
<dt><b>-i</b> <i>format</i>, <b>--input-format=<i>format</i></b></dt> 
<dd>sets the expected format of the input file(s) to <i>format</i>, which must be either <b>cue</b> or <b>toc</b>.</dd> 
<dt><b>-n</b> <i>number</i>, <b>--track-number=<i>number</i></b></dt> 
<dd>only print track information for a single track. The default is to print information for all tracks.</dd> 
<dt><b>-t</b> <i>template</i>, <b>--track-template=<i>template</i></b></dt> 
<dd>set track template (see <b>Conversions</b> )</dd> 
<dt><b>-V , --version</b></dt> 
<dd>displays version information and exits.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>cueprint</b> exits with status zero if it successfully reports information from each input file, and nonzero if there were problems.</p> <h2>EXAMPLES</h2>
<p>To display disc and track information (using the default template for both):</p>
<p>% <b>cueprint album.cue</b></p>
<p>To print the number of tracks in a CUE file:</p>
<p>% <b>cueprint -d '%N\n' album.cue</b></p> <h2>AUTHOR</h2>
<p>Cuetools was written by Svend Sorensen. Branden Robinson contributed fixes and enhancements to the utilities and documentation.</p> <h2>SEE ALSO</h2>
<p><b>cuebreakpoints</b>(1), <b>cueconvert</b>(1), <b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b></p>
