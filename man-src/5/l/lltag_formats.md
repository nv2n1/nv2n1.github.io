---
title: "lltag_formats(5)"
name: "lltag_formats"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lltag_formats/"
description: "formats – Internal formats database file for lltag"
---

<p>formats – Internal formats database file for lltag</p>

 <h2>DESCRIPTION</h2>
<p>The internal format database is usually stored in <i>/etc/lltag/formats</i>. The user may override this file by defining a <i>$HOME/.lltag/formats</i>. If this file exists, the system-wide one is ignored.</p>

<p>These files contain entries starting with a line such as:</p>
<p><i>[%n - %a - %t]</i></p>
<p>A title between bracket that will be displayed at runtime.</p>

<p>Then, the following 3 lines must be given to explain how the format is actually used to parse filenames:</p>
<p><i>type = basename</i></p>
<p>The type is either <i>basename</i> (to parse the last part of the path to a file) or <i>path</i> (to parse the directory part of the path to a file). When actually parsing the path to target files, <i>basename</i> and <i>path</i> parsers will be assembled. All possible combination will be tried.</p>

<p><i>regexp = %L%N%S-%S%A%S-%S%A%L</i></p>
<p>A string composed of any characters, with the following special fields:</p><p><i>%L</i> for delimiter (empty by default, multiple spaces if <i>--spaces</i> was given)</p>
<p><i>%S</i> for a space (or multiple spaces if <i>--spaces</i> was given)</p>
<p><i>%N</i> for numbers</p>
<p><i>%A</i> for an alphanumeric string without /</p>
<p><i>%P</i> for any path (alphanumeric string with /)</p>
<p><i>%%</i> for %</p> 

<p><i>indices = NUMBER,ARTIST,TITLE</i></p>
<p>A list of fields to match (either given by their full name or associated letter) corresponding to each %N or %A field in the previous format. It may be <b>AUTHOR</b> (or <b>a</b>), <b>ALBUM</b> (<b>A</b>), <b>GENRE</b> (<b>g</b>), <b>NUMBER</b> (<b>n</b>), <b>TITLE</b> (<b>t</b>), <b>DATE</b> (<b>d</b>), <b>COMMENT</b> (<b>c</b>) or <b>IGNORE</b> (<b>i</b>). See also <b>FORMAT</b> in the manpage of <i>lltag</i> for details about these fields.</p>

 <h2>SEE ALSO</h2>
<p><b>lltag</b>(1)</p>

 <h2>AUTHOR</h2>
<p>Brice Goglin</p>
