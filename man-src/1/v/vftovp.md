---

title: "vftovp(1)"
name: "vftovp"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vftovp/"
description: "vftovp – convert TeX virtual font (vf) files to virtual property lists (vpl)"
---

<p>vftovp – convert TeX virtual font (vf) files to virtual property lists (vpl)</p> <h2>SYNOPSIS</h2>
<pre><code>vftovp [options] vf_file[.vf]
    [tfm_file[.tfm]
  [vpl_file[.vpl]]]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>vftovp</b> program translates a (binary) virtual font file and its accompanying TeX font metric file to a (plain text) property list file. Thus, the virtual font can be edited, and its exact contents can be displayed mnemonically. It also serves as a vf-file validating program, i.e., if no error messages are given, the input files are correct.</p>
<p>The filenames are extended with the appropriate extension if necessary.</p>
<p>TeX's virtual font format supports composing new characters from characters from any number of existing fonts, and also using rules in characters. This allows, for example, re-encoding with a mixture of characters from different fonts. These vf fonts are entirely unrelated to the variable fonts that can be created with OpenType, which also conventionally use the <i>.vf</i> extension.</p> <h2>OPTIONS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing.</p>
<dl> 
<dt><b>-charcode-format=</b><i>format</i></dt> 
<dd>The argument <i>format</i> specifies how character codes are output in the vpl file. By default (the historical behavior), ASCII letters and digits are output using the &quot;C&quot; code (i.e., as themselves), and other characters are output in octal; unless the font's coding scheme starts with &quot;TeX math sy&quot; or &quot;TeX math ex&quot;, in which case all character codes are output in octal.</dd>
<dd>If <i>format</i> is <b>ascii</b>, all character codes that correspond to graphic characters, besides the left and right parentheses, are output in ASCII.</dd> 
 
<dd>Finally, if <i>format</i> is <b>octal</b>, all character codes are output in octal. (This option is the same as in <b>tftopl</b>.)</dd></dl>
<dl> 
<dt><b>-verbose</b></dt> 
<dd>By default, the program operates silently. With this option, some reports are written to stdout.</dd>
</dl>
<p>The standard <b>-help</b> and <b>-version</b> options are also supported.</p> <h2>ENVIRONMENT</h2>
<p>The program looks for <i>vf_file</i> using the environment variable VFFONTS, and <i>tfm_file</i> using the environment variable TFMFONTS. If either is not set, it then checks the variable TEXFONTS. If that is not set, it uses the system default. See the Kpathsea manual at https://tug.org/kpathsea for the details of the searching.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pltotf/">pltotf</a></b>(1), <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1), <b><a href="/docs/linux/man/1-vptovf/">vptovf</a></b>(1).</p>
<p>Brief description of virtual fonts, and additional references: https://tug.org/texinfohtml/dvips.html#Virtual-fonts <br/> Knuth's original message introducing virtual fonts: https://mirror.ctan.org/info/virtual-fonts.knuth <br/> Font utility topic on CTAN: https://ctan.org/topic/font-util <br/> Package page on CTAN: https://ctan.org/pkg/vftovp <br/> Section in the Web2c manual: https://tug.org/texinfohtml/web2c.html#vftovp-invocation <br/> Typeset source code, including the vf file format description: https://ctan.org/pkg/knuth-pdf</p> <h2>AUTHORS</h2>
<p>Donald E. Knuth wrote the program, based in part on an idea of David Fuchs, starting with the code for <b><a href="/docs/linux/man/1-tftopl/">tftopl</a></b>(1). Karl Berry adapted it for compilation with <b>web2c</b>.</p>
<p>Public discussion list and bug reports: https://lists.tug.org/tex-k</p>
