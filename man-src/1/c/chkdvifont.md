---

title: "chkdvifont(1)"
name: "chkdvifont"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chkdvifont/"
description: "chkdvifont – CHecK DVI/tfm/font file and tell informations of FONTs"
---

<p> chkdvifont &#8211; CHecK DVI/tfm/font file and tell informations of FONTs </p>
<h2>SYNOPSIS</h2>
<p> <code>chkdvifont</code> [<code>-s</code>] [<code>-c</code>] [<code>-{f|F}</code><i>&lt;font_data_file&gt;</i>] [<code>-d</code>] <i>dvi_file_name</i> </p>
<p> <code>chkdvifont</code> [<code>-s</code>] [<code>-c</code>] [<code>-{f|F}</code><i>&lt;font_data_file&gt;</i>] [<code>-t</code>] <i>tfm_file_name</i> </p>
<p> <code>chkdvifont</code> [<code>-s</code>] [<code>-c</code>] [<code>-{f|F}</code><i>&lt;font_data_file&gt;</i>] [<code>-p</code>] <i>font_file_name</i></p>
<h2>DESCRIPTION</h2>
<p> <code>Chkdvifont</code> is a utility to check DVI and other TeX font-related formats (such as TFM, VF, GF and PK) and print information of those fonts. There are 3 modes; </p>
<p> Option <code>-d</code>: force DVI mode </p>
<p> Option <code>-t</code>: force TFM/OFM mode </p>
<p> Option <code>-p</code>: force other FONT mode </p>
<p> By default, the mode is guessed from the file extension.</p>
<h2>EXAMPLE</h2>
<dl>
<dt>(1) If you want to know what font is used in sample.dvi,</dt>
<dd>
<p>&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;chkdvifont sample.dvi<br/>
&nbsp;&nbsp;&nbsp;&nbsp;dvi file name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;sample.dvi<br/>
&nbsp;&nbsp;&nbsp;&nbsp;comment&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;TeX output 2007.11.24:0632<br/>
&nbsp;&nbsp;&nbsp;&nbsp;factor converting to 10^{-5}m&nbsp;&nbsp;&nbsp;=&nbsp;25400000/473628672<br/>
&nbsp;&nbsp;&nbsp;&nbsp;magnification&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;1000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;maximum width&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;26083328 scaled points&nbsp;=&nbsp;398 points<br/>
&nbsp;&nbsp;&nbsp;&nbsp;maximum height+depth&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;11099063 scaled points&nbsp;=&nbsp;169 points<br/>
&nbsp;&nbsp;&nbsp;&nbsp;maximum stack depth&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;4<br/>
&nbsp;&nbsp;&nbsp;&nbsp;number of pages&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;13<br/>
&nbsp;&nbsp;&nbsp;&nbsp;page size&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;14.0 cm x&nbsp;&nbsp;6.0 cm<br/>
&nbsp;&nbsp;&nbsp;&nbsp;page size magnificated&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;14.0 cm x&nbsp;&nbsp;6.0 cm </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;Font 14<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;checksum&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;44D3ED74<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;design size&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;&nbsp;1132462 scaled points&nbsp;=&nbsp;17 points<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;space size&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;&nbsp;1630536 scaled points&nbsp;=&nbsp;24 points<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;magnification&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;+magstep2<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;cmr17 </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;Font 7<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;checksum&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;4BF16079<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;design size&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;&nbsp;&nbsp;655360 scaled points&nbsp;=&nbsp;10 points<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;space size&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;&nbsp;&nbsp;655360 scaled points&nbsp;=&nbsp;10 points<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;cmr10 </p>
</dd><dt>(2) If you want to know the brief summary of jis.tfm,</dt>
<dd>
<p>&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;chkdvifont jis.tfm<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&quot;jis&quot;&nbsp;is a jfm file :&nbsp;&nbsp;0&nbsp;&nbsp;-&gt;&nbsp;&nbsp;&nbsp;5<br/>
&nbsp;&nbsp;&nbsp;&nbsp;checksum&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;00000000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;design size&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;10485760 2^{-20}&nbsp;points&nbsp;=&nbsp;10 points </p>
</dd><dt>(3) If you want to know what font is referred to by jis.vf,</dt>
<dd>
<p>&nbsp;&nbsp;&nbsp;&nbsp;$&nbsp;chkdvifont jis.vf<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&quot;jis.vf&quot;&nbsp;is in VF format<br/>
&nbsp;&nbsp;&nbsp;&nbsp;checksum&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;00000000<br/>
&nbsp;&nbsp;&nbsp;&nbsp;design size&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;10485760 2^{-20}&nbsp;points&nbsp;=&nbsp;10 points </p>
<p>&nbsp;&nbsp;&nbsp;&nbsp;Mapped Font 1<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font dsize&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;10485760 2^{-20}&nbsp;points&nbsp;=&nbsp;10 points<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font at&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;&nbsp;0.962216<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;font name&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;=&nbsp;rml </p>
</dd></dl>
<p> Listing the fonts used in a DVI file (as shown in the first example) is almost equivalent to <code>dvifontlist</code> in TeX-Guy package &lt;<a rel="nofollow" href="http://www-masu.ist.osaka-u.ac.jp/%7Ekakugawa/TeX-Guy/">http://www-masu.ist.osaka-u.ac.jp/%7Ekakugawa/TeX-Guy/</a>&gt; and a script <code>dviinfox</code> &lt;<a rel="nofollow" href="https://ctan.org/pkg/dviinfox">https://ctan.org/pkg/dviinfox</a>&gt;. I don&#8217;t know any alternatives for obtaining information about TFM, OFM, VF and other font formats.</p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/1-pltotf/">pltotf</a>(1), <a href="/docs/linux/man/1-tftopl/">tftopl</a>(1), <a href="/docs/linux/man/1-vptovf/">vptovf</a>(1), <a href="/docs/linux/man/1-vftovp/">vftovp</a>(1)</p>
<h2>AUTHOR</h2>
<p> The program <code>chkdvifont</code> (original name &quot;chkfont&quot;) is derived from the DVIOUT package (DVI previewer for Windows) by Toshio OSHIMA (&quot;SHIMA&quot;), Yoshiki OTOBE, and Kazunori ASAYAMA. Current version is maintained by Japanese TeX Development Community &lt;<a rel="nofollow" href="https://texjp.org">https://texjp.org</a>&gt;.<br/>
 For more information, please refer to chkdvifont-ja.txt (in Japanese) on our GitHub repository, &lt;<a rel="nofollow" href="https://github.com/texjporg/tex-jp-build">https://github.com/texjporg/tex-jp-build</a>&gt; (under source/texk/dviout-util directory). </p>
