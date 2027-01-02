---
title: "ojph_expand(1)"
name: "ojph_expand"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ojph_expand/"
description: "ojph_expand – This program reads in a ht2jk (JPH) image and converts it to another image type. It is part of the OpenJPH library."
---

<p>ojph_expand – This program reads in a ht2jk (JPH) image and converts it to another image type. It is part of the OpenJPH library.</p> <h2>DESCRIPTION</h2> <h3>The following arguments are necessary:</h3>
<p><b>-i</b> &lt;input file name&gt;</p>
<p><b>-o</b> &lt;output file name&gt; (either pgm, ppm, tif(f), or raw(yuv))</p> <h3>The following arguments are optional:</h3>
<dl> 
<dt><b>-skip_res</b></dt> 
<dd>x,y a comma-separated list of two elements containing the number of resolutions to skip. You can specify 1 or 2 parameters; the first specifies the number of resolution for which data reading is skipped. The second is the number of skipped resolution for reconstruction, which is either equal to the first or smaller. If the second is not specified, it is made to equal to the first.</dd>
</dl>
<p><b>-resilient</b> &lt;true | false&gt; if 'true', the decoder will not exit when</p>
<dl> 
 
<dd>running into recoverable errors in the codestream. Default: 'false'.</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Mathieu Malaterre &lt;malat@debian.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
