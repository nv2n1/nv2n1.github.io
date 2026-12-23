---

title: "tftopl(1)"
name: "tftopl"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tftopl/"
description: "tftopl – convert a TeX font metric (tfm) file to property list (pl) format"
---

<p>tftopl – convert a TeX font metric (tfm) file to property list (pl) format</p> <h2>SYNOPSIS</h2>
<pre><code>tftopl [options] tfm_file[.tfm]
    [pl_file[.pl]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>tftopl</b> program translates a (binary) TeX font metric file to a (plain text) property list file. Then you can view or edit the contents of the tfm file. It also serves as a tfm-file validating program, i.e., if no error messages are given, the input file is correct.</p>
<p>The <i>pl_file</i> is extended with <b>.pl</b> if necessary. If <i>pl_file</i> is not given, standard output is used. Likewise, <i>tfm_file</i> is extended with <b>.tfm</b> if it lacks a suffix.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b>-charcode-format=</b><i>format</i></dt> 
<dd>The argument <i>format</i> specifies how character codes are output in the pl file. By default (the historical behavior), ASCII letters and digits are output using the &quot;C&quot; code (i.e., as themselves), and other characters are output in octal; unless the font's coding scheme starts with &quot;TeX math sy&quot; or &quot;TeX math ex&quot;, in which case all character codes are output in octal.</dd>
<dd>If <i>format</i> is <b>ascii</b>, all character codes that correspond to graphic characters, besides the left and right parentheses, are output in ASCII.</dd> 
 
<dd>Finally, if <i>format</i> is <b>octal</b>, all character codes are output in octal. (This option is the same as in <b>vftovp</b>.)</dd></dl>
<dl> 
<dt><b>-verbose</b></dt> 
<dd>By default, the program operates silently. With this option, some reports are printed on stdout.</dd>
</dl>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>The program looks for <i>tfm_file</i> using the environment variables TFMFONTS and TEXFONTS, in that order. If neither are set, it uses the system default.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <br/> Donald E. Knuth, <i>TeXware</i>.</p>
<p>Font utility topic on CTAN: https://ctan.org/topic/font-util <br/> Package page on CTAN: https://ctan.org/pkg/tftopl <br/> Section in the Web2c manual (with an example and summary of the pl format): https://tug.org/texinfohtml/web2c.html#tftopl-invocation <br/> Typeset source code, including the tfm file format description: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Donald E. Knuth wrote the program. It was published as part of the <i>TeXware</i> technical report from Stanford. Howard Trickey and Pavel Curtis originally ported it to Unix.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
