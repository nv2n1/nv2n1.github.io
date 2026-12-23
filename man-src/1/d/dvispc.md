---

title: "dvispc(1)"
name: "dvispc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dvispc/"
description: "dvispc – Modify a DVI file to be page-independent in specials"
---

<p>dvispc – Modify a DVI file to be page-independent in specials</p> <h2>SYNOPSIS</h2>
<p>dvispc [-c] [-bvz] input_dvi_file [output_dvi_file]</p><p>dvispc -d input_dvi_file</p><p>dvispc -s [-p..] input_dvi_file [output_text_file]</p><p>dvispc -a [-ltv] [-J..] [-p..] [-r..] input_dvi_file [output_text_file]</p><p>dvispc -x[..] [-ltv] [-r..] [input_text_file] output_dvi_file</p><h2>DESCRIPTION</h2>
<p><b>Dvispc</b> is a utility to modify/edit TeX DVI file with the following features:</p>
<p> <br/> Mode option <b>-c</b> (default): <br/> correct an input DVI to be page-independent in specials (default)</p>
<p> <br/> Mode option <b>-d</b>: <br/> dry run to check if an input DVI is page-independent in specials</p>
<p> <br/> Mode option <b>-s</b>: <br/> show all specials in the input DVI</p>
<p> <br/> Mode option <b>-a</b>: <br/> translate DVI into a Text (like <b>dv2dt</b> in dtl)</p>
<p> <br/> Mode option <b>-x</b>: <br/> translate Text into a DVI (like <b>dt2dv</b> in dtl)</p>
<p>(1) The <i>main</i> feature of <b>dvispc</b> is the first one, to make a page-independent DVI file.</p>
<p>A &quot;pure&quot; DVI file must be actually page-independent. However in recent years, DVI files with lots of \special's (color, annotation etc.) are commonly used, and they are not always page-independent. In such case, for example, <b>dviselect</b> or <b>dvidvi</b> fails to preserve \special's (e.g. page color might be lost).</p>
<p>The program <b>dvispc</b> corrects such page-&quot;dependent&quot; DVI files to be page-independent, which can be safely processed by <b>dviselect</b> or <b>dvidvi</b> and then properly converted to other formats such as PostScript and PDF.</p>
<p>(2) To know whether such a correction is needed or not, <b>dvispc -d</b> will suffice.</p>
<p>(3) The mode <b>-s</b> lists all specials found in the input DVI as-is, with a preceding number which denotes the page where it appears. For example,</p>

<p>[1]
<br/>
{color push Black}
<br/>
{color pop}
<br/>
{color push rgb 1 0 0}
<br/>
{color pop}
<br/>
[2]
<br/>
{color push Black}
<br/>
{color pop}</p>
<p>This feature is equivalent to a program <b>dvispecials</b> in TeX-Guy package &lt;http://www-masu.ist.osaka-u.ac.jp/%7Ekakugawa/TeX-Guy/&gt; and <b>dvii -s</b> &lt;https://ctan.org/pkg/dvii&gt;.</p>
<p>(4) The mode <b>-a</b> and <b>-x</b> correspond to <b>dv2dt</b> and <b>dt2dv</b> in the dtl (= DVI Text Language) package respectively. By default <b>dvispc -a</b> formats the output text in its own style, but DTL-compatible format is available with <b>-t</b> option. Also, <b>dvispc -x</b> can accept DTL-compatible text input.</p> <h2>SUPPORTED SPECIALS</h2>
<p>Currently <b>dvispc</b> supports the followings:</p>
<p> <br/> dvips-compatible specials <br/> color push, color pop, background <br/> dvipdfm(x) specials <br/> pdf:bcolor, pdf:ecolor, pdf:bgcolor, pdf:bann, pdf:eann <br/> tpic specials: <br/> pn</p>
<p>Other specials might be supported in the future if needed.</p> <h2>SEE ALSO</h2>
<p>dviselect(1), <a href="/docs/linux/man/1-dvidvi/">dvidvi</a>(1), <a href="/docs/linux/man/1-dvips/">dvips</a>(1), <a href="/docs/linux/man/1-dvipdfmx/">dvipdfmx</a>(1)</p> <h2>AUTHOR</h2>
<p>The program <b>dvispc</b> is derived from the DVIOUT package (DVI previewer for Windows) by Toshio OSHIMA (&quot;SHIMA&quot;), Yoshiki OTOBE, and Kazunori ASAYAMA. Current version is maintained by Japanese TeX Development Community &lt;https://texjp.org&gt;. <br/> For more information, please refer to dvispc-en.txt (in English) and dvispc-ja.txt (in Japanese) on our GitHub repository, &lt;https://github.com/texjporg/tex-jp-build&gt; (under source/texk/dviout-util directory).</p>
