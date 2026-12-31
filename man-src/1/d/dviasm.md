---

title: "dviasm(1)"
name: "dviasm"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dviasm/"
description: "DVIasm – a TeX utility program for editing DVI files directly"
---

<p>DVIasm – a TeX utility program for editing DVI files directly</p> <h2>SYNOPSIS</h2>
<pre><code>dviasm [&lt;options&gt;] &lt;dvi_file&gt;|&lt;dvi_dump_file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>DVIasm</b> is a TeX utility program which is designed for editing DeVice-Independent (DVI) files directly. It consists of a single Python script, dviasm.py, in a human readable text format. It runs on any platform in which Python 3 is installed.</p>
<dl> 
<dt>Features of <b>DVIasm</b> includes:</dt> 

<dd>1) Disassemble a DVI file (or XeTeX XDV file) into a human-readable text file, the contents of which are easy to modify.</dd> 
 
<dd>2) Assembles the output text file back to the binary format.</dd></dl>
<dl> 
<dt>There are several alternatives for dumping and editing DVI files:</dt> 

<dd>1) <b>DVItype</b> developed by Donald E. Knuth supports one-way conversion from DVI to a text format. There are also some derivatives: <b>pDVItype</b> for pTeX, <b>upDVItype</b> for upTeX, <b>ODVItype</b> for Omega.</dd> 
 
<dd>2) The programs <b>dv2dt</b> and <b>dt2dv</b> can be used in pairs to allow two-way conversion between DVI and the DVI Text Language (DTL).</dd> 
 
<dd>3) The program <b>dvispc</b> (part of DVIOUT previewer) also has an ability to convert between DVI and text.</dd></dl>
<p>Among those, <b>DVIasm</b> is designed to allow users to edit DVI files easily, for example by unifying ``right1''-``right4'' to a single command ``right'' which can be used regardless of the amount of move.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Show program's version number and exit.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>-u</b> &lt;<i>STR</i>&gt;, <b>--unit=</b>&lt;<i>STR</i>&gt;</dt> 
<dd>Set unit [default: `pt']. Allowed values are: `sp', `pt', `bp', `mm', `cm' and `in'.</dd> 
<dt><b>-o</b> &lt;<i>FILE</i>&gt;, <b>--output=</b>&lt;<i>FILE</i>&gt;</dt> 
<dd>Set filename for output instead of stdout.</dd> 
<dt><b>-e</b> &lt;<i>STR</i>&gt;, <b>--encoding=</b>&lt;<i>STR</i>&gt;</dt> 
<dd>Set encoding for input/output of dumped text [default: `utf8']. Allowed values are: `ascii', `latin1', `utf8', `sjis' and `eucjp'. When used with the option <b>-p</b> (or <b>--ptex</b>), allowed values are only `utf8', `sjis' and `eucjp'.</dd>
</dl>
<p># NOTE: This feature does not support dumping through stdout.</p>
<dl> 
<dt><b>-x</b> &lt;<i>STR</i>&gt;, <b>--xxx-encoding=</b>&lt;<i>STR</i>&gt;</dt> 
<dd>Set encoding for interpreting `xxx:' strings [default: `none']. Allowed values are: `none', `utf8', `sjis' and `eucjp'.</dd>
</dl>
<p>This option allows users to specify the correct encoding for dumping/compiling the contents of \special.</p><dl> 
<dt>Typical usages are as follows:</dt> 

<dd>1) By default, the contents of \special are dumped/compiled as byte-to-byte escape sequences in `\x..' format. This would suffice when you don't need to read/edit the contents of \special.</dd> 
 
<dd>3) For XeTeX and upTeX users, `<b>-x utf8</b>' would be useful since these engines use UTF-8 to encode strings inside \special commands.</dd> 
 
<dd>2) For pTeX users with ISO-2022-JP-encoded DVI, it would be helpful to select the appropriate option `<b>-x eucjp</b>' (for Unix) or `<b>-x sjis</b>' (for Windows) to be consistent with the internal Kanji encoding used by pTeX engine.</dd></dl> <dl> 
<dt><b>-t</b> &lt;<i>INT</i>&gt;, <b>--tabsize=</b>&lt;<i>INT</i>&gt;</dt> 
<dd>Set tab size for push/pop [default: 2].</dd> 
<dt><b>-p</b>, <b>--ptex</b></dt> 
<dd>Dump and compile ISO-2022-JP-encoded DVI for Japanese pTeX. This option is required to decode or encode Japanese characters being typeset (using `set2' or `put2') properly.</dd> 
<dt><b>-s</b> &lt;<i>STR</i>&gt;, <b>--subfont=</b>&lt;<i>STR</i>&gt;</dt> 
<dd>Specify the list of fonts with UCS2 subfont scheme in the comma-separated format. If &lt;<i>STR</i>&gt; is empty, the pre-defined internal subfont list is disabled.</dd>
</dl>
<p>This option would be useful for example when using CJK package.</p> <h2>EXAMPLE</h2>
<p>Documentation of <b>DVIasm</b> by the original author Jin-Hwan Cho is published as: <br/> https://tug.org/TUGboat/Articles/tb28-2/tb89cho.pdf (TUGboat) <br/> http://ajt.ktug.kr/assets/2008/5/1/0201cho.pdf (Asian Journal of TeX)</p> <h2>AUTHORS</h2>
<p>The first version was written in Python 2 by Jin-Hwan Cho in 2007. Khaled Hosny started to support dumping/compiling XeTeX XDV format in 2014. Arthur Reutenauer ported the script to Python 3 in 2019. Current maintainer of <b>DVIasm</b> is Hironobu Yamashita, since 2020.</p> <h2>BUG REPORT</h2>
<p>Please visit the GitHub repository &lt;https://github.com/aminophen/dviasm&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dvitype/">dvitype</a></b>(1), <b><a href="/docs/linux/man/1-dv2dt/">dv2dt</a></b>(1), <b><a href="/docs/linux/man/1-dt2dv/">dt2dv</a></b>(1), <b><a href="/docs/linux/man/1-dvispc/">dvispc</a></b>(1).</p>
