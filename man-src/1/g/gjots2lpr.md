---
title: "gjots2lpr(1)"
name: "gjots2lpr"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gjots2lpr/"
description: "gjots2lpr – export gjots2 or other txt files to PDF or PS"
---

<p>gjots2lpr – export gjots2 or other txt files to PDF or PS</p> <h2>SYNOPSIS</h2>
<pre><code>gjots2lpr [ -124fhmptv ] [ filename ... ]</code></pre><h2>DESCRIPTION</h2>
<p>Prints a text file - if possible using postscript or PDF and available pre-viewers and printer dialog. It looks for and uses whatever utilities it can find on the system.</p>
<p>If 'filename' is not given then STDIN is printed.</p>
<p><b>-1</b>: 1 page per sheet <br/> <b>-2</b>: 2 page per sheet <br/> <b>-4</b>: 4 page per sheet <br/> <b>-f</b> FORMATTER: use FORMATTER (a2ps, enscript or mpage) <br/> <b>-m</b> MEDIA: paper size (default A4) <br/> <b>-p</b>: convert to PDF rather than PS <br/> <b>-t</b>: stick to ASCII text - don't convert to postscript <br/> <b>-v</b>: verbose operation</p>
<p>The following environment parameters are recognised and have default values:</p>
<p>GJOTS_LPR: &quot;xpp&quot;, &quot;gtklp&quot;, &quot;kprinter&quot; or &quot;lpr&quot; <br/> GJOTS_TXT2PS: &quot;a2ps <b>--medium</b>=<i>A4</i> <b>--margin</b>=<i>1</i> <b>--header</b> <b>--center-title=</b>'' <b>-2</b> <b>--output</b>=<i>-</i>&quot;, &quot;enscript <b>--borders</b> <b>--output</b>=<i>-</i> <b>--media</b>=<i>A4</i> <b>-2</b> <b>--header=</b>'%D %T||Page $% of $='&quot; or &quot;mpage <b>-bA4</b> <b>-X</b>'' <b>-f</b> <b>-2</b>&quot; <br/> GJOTS_PS2PDF: ps2pdf <br/> GJOTS_PSVIEWER: &quot;evince&quot;, &quot;kghostview&quot;, &quot;kpdf&quot;, &quot;ggv&quot; or &quot;gv&quot; <br/> GJOTS_PDFVIEWER: &quot;evince&quot;, &quot;acroread&quot;, &quot;kpdf&quot; or &quot;xpdf <b>-z</b> page&quot; <br/> GJOTS_PRETTY: &quot;pr <b>-o</b> 1 <b>-T</b>&quot; or &quot;cat&quot; <br/> GJOTS_TXTVIEWER: &quot;Xdialog <b>--ok-label</b> Print <b>--textbox</b> - 80 120&quot; or &quot;xmessage <b>-buttons</b> Cancel:1,Print:0 <b>-file</b> -&quot;</p>
