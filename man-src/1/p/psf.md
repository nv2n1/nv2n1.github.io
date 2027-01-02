---
title: "psf(1)"
name: "psf"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psf/"
description: "psf – PostScript filter"
---

<p>psf – PostScript filter</p> <h2>SYNOPSIS</h2>
<pre><code>psf [-p] [-olist] [-#N] [-r] [-mmessage] [-land] [-upside] [-2] [-securityN[,message]] [-c] [-inputtrayN] [-outputtrayN] [-ips_ignore] [-ips_fit] [-ips_error] [-noreport] [-sort[N]] [-duplex] [-noduplex] [-tumble] [-selectstring] [-courierold] [-nondsc] [--] [file] ...</code></pre><h2>DESCRIPTION</h2>
<p><i>Psf</i> can be used to change the behavior of a PostScript program. It uses the Adobe structuring conventions to perform operations like page selection, changing the page order, rotate pages, print multiple copies, use the printers secondary paper input, and the printing of a message across each page. The concatenated input files are assumed to form one PostScript program conforming to the PS-Adobe-2.0 structuring conventions. The output conforms to the same conventions. The <b>-p</b> option can be used to convert input files from text to PostScript before any further processing takes place. <br/> In all options with a variable part expressed by italics, except the <b>-sort</b> option, that variable part need not be part of the option argument, but can be the next argument. For example: <i>`psf -#1'</i> and <i>`psf -# 1'</i> have the same effect.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b></dt> 
<dd>This option is an exception in that the input files are treated as printable text and sent to <i>psprint</i>(1) before any further processing takes place.</dd> 
<dt><b>-o</b><i>list</i></dt> 
<dd>Select the pages mentioned in the <i>list,</i> which has the same format as is used in <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1) utilities. <i>List</i> is a comma separated list of page numbers (<i>N</i>) and ranges (<i>N1-N2</i>). The initial or trailing number of a range can be left unspecified. Neither the pages in the PostScript input, nor in the <i>list</i> need to be ordered. <br/> Example: <b>-o-4,9,11-13,15-</b> will cause the pages 1, 2, 3, 4, 9, 11, 12, 13, 15 and 16 of a 16 page document to be present in the output.</dd> 
<dt><b>-#</b><i>N</i></dt> 
<dd>Causes <i>N</i> copies of each page to be printed.</dd> 
<dt><b>-r</b></dt> 
<dd>Reverse the page order.</dd> 
<dt><b>-m</b><i>message</i></dt> 
<dd>Print the <i>message</i> diagonally across each page in point size 54 outline helvetica bold.</dd> 
<dt><b>-land</b></dt> 
<dd>Print each page in landscape mode. I.e. rotated 90 degrees.</dd> 
<dt><b>-upside</b></dt> 
<dd>Print each page upside down. Assumes upright A4.</dd> 
<dt><b>-2</b></dt> 
<dd>Each page produced by the options and input files described above is reduced by a factor √½. Each pair of consecutive pages is then printed side by side on a single page.</dd> 
<dt><b>-security</b><i>N[,message]</i></dt> 
<dd>This option uses an Océ specific PostScript operator that can be used allow printing of a document only if the printer receives security code <i>N</i> at its console. If this code is not entered within 30 seconds the document will not be printed. <i>N</i> must be a number in the range 0 .. 99999999. The optional <i>message</i> will be displayed on the Océ console while it is waiting for the code to be entered. The default message is the user's login name.</dd> 
<dt><b>-c</b></dt> 
<dd>Use the secondary paperfeed mechanism. This means manualfeed on some machines and cassette on others.</dd> 
<dt><b>-inputtray</b><i>N</i></dt> 
<dd>Causes the input to be taken from inputtray <i>N.</i> The default input tray of most printers is set up by the system administrators. The <i>-m</i> may set the inputtray on some printers.</dd> 
<dt><b>-outputtray</b><i>N</i></dt> 
<dd>Causes the output to be placed in outputtray <i>N.</i> Most printers have output tray 0 as their default.</dd> 
<dt><b>-ips_ignore</b></dt> 
<dd>Causes the printer to ignore any request for unavailable page sizes. The printer or printer manager might warn when this feature is used. The results of using both this option and the <b>-inputtray</b> option are undefined. This option can only be used on printers with PostScript Level 2.</dd> 
<dt><b>-ips_fit</b></dt> 
<dd>Causes the printer to ignore any request for unavailable page sizes and scale the page images such that they fit on the printed pages. The page images from the input are centered on the printed pages. The printer or printer manager might warn when this feature is used. The results of using both this option and the <b>-inputtray</b> option are undefined. This option can only be used on printers with PostScript Level 2.</dd> 
<dt><b>-ips_error</b></dt> 
<dd>Causes the printer to produce an error for unavailable page sizes and stop processing the rest of the job. This option can only be used on printers with PostScript Level 2.</dd> 
<dt><b>-noreport</b></dt> 
<dd>Disables warning for unusual medium requests, like unavailable page sizes. Can be used in combination with the <b>ips</b> options above to avoid warning messages from the printer. This option can only be used on printers with PostScript Level 2.</dd> 
<dt><b>-sort</b><i>[N]</i></dt> 
<dd>This option is useful when multiple copies of one document are produced. On printers with this capability it places each copy in a separate output bin. The start output bin is the bin indicated by the <b>-outputtray</b> option. The default start output bin is 2. <i>N</i> indicates the maximum number of copies produced. The default is the number of copies indicated by the <b>-#</b> option. Blank space is not allowed between <b>-sort</b> and <i>N</i>.</dd> 
<dt><b>-duplex</b></dt> 
<dd>Causes the output to be printed in duplex mode. The default binding is as if the resultant pages are to be bound together with their leftmost edge. This is under the assumption that the input consist of PostScript in the default orientation. The <i>-tumble</i> option can be used for alternative binding.</dd> 
<dt><b>-noduplex</b></dt> 
<dd>Some printers have duplex mode as their default. This option makes these printers produce a single page on each sheet of paper.</dd> 
<dt><b>-tumble</b></dt> 
<dd>This option is only useful with the <i>-duplex</i> option. It causes the `backside` pages to be flipped relative to the front side pages.</dd> 
<dt><b>-select</b><i>string</i></dt> 
<dd>The <i>string</i> is placed in the PostScript input. If the <b>statusdict</b> dictionary exists in the PostScript interpreter, it will be present on top of the dictionary stack during the execution of <i>string</i>.</dd> 
<dt><b>-courierold</b></dt> 
<dd>A special feature that triggers use of Old Courier fonts on the Océ 9145. It has no effect on other printers.</dd> 
<dt><b>-nondsc</b></dt> 
<dd>Assume that the input does not obey the Structure Conventions and try to make the most of it. This is useful for output of packages like WordPerfect that do not produce proper PostScript.</dd> 
<dt><b>--</b></dt> 
<dd>Indicates end of options. All following arguments are considered to be input file names.</dd>
</dl> <h2>BUGS</h2>
<p>Some options do not cooperate well when given on one command line. In that case it might be wise to split the twp operations into two separate passes over the file. For example: &quot;psf -2 | psf -upside&quot; instead of &quot;psf -2 -upside&quot;.</p> <h2>FILES</h2>
<p>/usr/local/lib/ProcSets/pagemess.proc	the ProcSet for <b>-m</b> <br/> /usr/tmp/psf..N	temporary files used for page reversal.</p> <h2>SEE ALSO</h2>
<p>psprint(1), <a href="/docs/linux/man/1-lpr/">lpr</a>(1), devps(1)</p>
