---

title: "chkdvifont(1)"
name: "chkdvifont"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chkdvifont/"
description: "chkdvifont – CHecK DVI/tfm/font file and report information of FONTs"
---

<p>chkdvifont – CHecK DVI/tfm/font file and report information of FONTs</p> <h2>SYNOPSIS</h2>
<p>chkdvifont [-s] [-c] [-{f|F}&lt;font_data_file&gt;] [-d] dvi_file_name</p><p>chkdvifont [-s] [-c] [-{f|F}&lt;font_data_file&gt;] [-t] tfm_file_name</p><p>chkdvifont [-s] [-c] [-{f|F}&lt;font_data_file&gt;] [-p] font_file_name</p><h2>DESCRIPTION</h2>
<p><b>Chkdvifont</b> is a utility to check DVI and other TeX font-related formats (such as TFM, VF, GF and PK) and print information of those fonts. There are 3 modes;</p>
<p>Option <b>-d</b>: force DVI mode</p>
<p>Option <b>-t</b>: force TFM/OFM mode</p>
<p>Option <b>-p</b>: force other FONT mode</p>
<p>By default, the mode is guessed from the file extension.</p> <h2>EXAMPLE</h2>
<dl> 
<dt>(1) If you want to know what font is used in sample.dvi,</dt> 
<dd> <p> <br/> $ chkdvifont sample.dvi <br/> dvi file name = sample.dvi <br/> comment = TeX output 2007.11.24:0632 <br/> factor converting to 10^{-5}m = 25400000/473628672 <br/> magnification = 1000 <br/> maximum width = 26083328 scaled points = 398 points <br/> maximum height+depth = 11099063 scaled points = 169 points <br/> maximum stack depth = 4 <br/> number of pages = 13 <br/> page size = 14.0 cm x 6.0 cm <br/> page size magnificated = 14.0 cm x 6.0 cm</p> <p> <br/> Font 14 <br/> checksum = 44D3ED74 <br/> design size = 1132462 scaled points = 17 points <br/> space size = 1630536 scaled points = 24 points <br/> magnification = +magstep2 <br/> font name = cmr17</p> <p> <br/> Font 7 <br/> checksum = 4BF16079 <br/> design size = 655360 scaled points = 10 points <br/> space size = 655360 scaled points = 10 points <br/> font name = cmr10</p>  </dd> 
<dt>(2) If you want to know the brief summary of jis.tfm,</dt> 
<dd> <p> <br/> $ chkdvifont jis.tfm <br/> &quot;jis&quot; is a jfm file : 0 -&gt; 5 <br/> checksum = 00000000 <br/> design size = 10485760 2^{-20} points = 10 points</p>  </dd> 
<dt>(3) If you want to know what font is referred to by jis.vf,</dt> 
<dd> <p> <br/> $ chkdvifont jis.vf <br/> &quot;jis.vf&quot; is in VF format <br/> checksum = 00000000 <br/> design size = 10485760 2^{-20} points = 10 points</p> <p> <br/> Mapped Font 1 <br/> font dsize = 10485760 2^{-20} points = 10 points <br/> font at = 0.962216 <br/> font name = rml</p>  </dd>
</dl>
<p>Listing the fonts used in a DVI file (as shown in the first example) is almost equivalent to <b>dvifontlist</b> in TeX-Guy package &lt;http://www-masu.ist.osaka-u.ac.jp/%7Ekakugawa/TeX-Guy/&gt; and a script <b>dviinfox</b> &lt;https://ctan.org/pkg/dviinfox&gt;. I don't know any alternatives for obtaining information about TFM, OFM, VF and other font formats.</p> <h2>SEE ALSO</h2>
<p>pltotf(1), <a href="/docs/linux/man/1-tftopl/">tftopl</a>(1), <a href="/docs/linux/man/1-vptovf/">vptovf</a>(1), <a href="/docs/linux/man/1-vftovp/">vftovp</a>(1)</p> <h2>AUTHOR</h2>
<p>The program <b>chkdvifont</b> (original name &quot;chkfont&quot;) is derived from the DVIOUT package (DVI previewer for Windows) by Toshio OSHIMA (&quot;SHIMA&quot;), Yoshiki OTOBE, and Kazunori ASAYAMA. Current version is maintained by Japanese TeX Development Community &lt;https://texjp.org&gt;. <br/> For more information, please refer to chkdvifont-ja.txt (in Japanese) on our GitHub repository, &lt;https://github.com/texjporg/tex-jp-build&gt; (under source/texk/dviout-util directory).</p>
