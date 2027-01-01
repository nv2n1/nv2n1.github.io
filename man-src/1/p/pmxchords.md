---

title: "pmxchords(1)"
name: "pmxchords"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pmxchords/"
description: "pmxchords – This script processes pmx files with chord symbols, allowing for key transpositions"
---

<p>pmxchords – This script processes pmx files with chord symbols, allowing for key transpositions</p> <h2>SYNOPSIS</h2>
<p>[ texlua ] pmxchords { option | jobname [ .pmx ] } ...</p><dl> 
<dt>The default effect is to preprocess each pmx file so that chords are transposed as necessary, generating a temporary pmx file which is then processed by pmxab. Finally the resulting tex file is renamed to have the original jobname. The default filename for the temporary file is &lt;jobname&gt;_chtr.pmx.</dt> 

</dl><h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>output program name and version number, and quit</dd> 
<dt><b>-h</b></dt> 
<dd>output usage summary and quit</dd> 
<dt><b>-s</b></dt> 
<dd>stop after first step (of producing a temporary pmx file with transposed chord symbols).   </dd>
</dl> <h2>SEE ALSO</h2>
<p>pmx(1), <a href="/docs/linux/man/1-musixtex/">musixtex</a>(1)</p> <h2>AUTHORS</h2>
<p>pmxchords was written by Ondrej Fafejta &lt;fafejtao@gmail.com&gt;. This manual page was written by Bob Tennent &lt;rdt@cs.queensu.ca&gt;.</p>
