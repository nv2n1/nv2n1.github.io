---
title: "dtxgen(1)"
name: "dtxgen"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtxgen/"
description: "dtxgen – generate template for LaTeX self-extracting .dtx file"
---

<p>dtxgen – generate template for LaTeX self-extracting .dtx file</p>
 <h2>Synopsis</h2>
<p>dtxgen [options] basename.[sty,cls]</p><h3>Options</h3><p>-h,--help</p><p>print short help and exit</p><p>-H,--Help</p><p>print full documentation via less and exit</p><p>-V</p><p>print version and exit</p><p>-s,--short=X</p><p>set short, one-liner, package description to X</p><p>-v,--version=X</p><p>set initial version to X.</p><p>Default: 1.00</p><p>-d,--date=X</p><p>set initial version’s date to X.</p><p>Default: current date</p><p>-m,--mail=X</p><p>set your email address to X.</p><p>Default: $EMAIL</p><p>-n,--name=X</p><p>set your name to X.</p><p>Default: $NAME</p><p>-c,--class=X</p><p>(class packs only) set class to be preloaded to X.</p><p>Default: article</p><p>-f,--format=X</p><p>set latex format to be used for compilation to X.</p><p>Default: pdflatex</p><p>-b,--body=X</p><p>existing style or class X to be used instead of demo</p><p>-i,--history</p><p>replace standard Change History section with simpler one.</p><h2>Description</h2>
<p>dtxgen creates a template for a self-extracting .dtx file, based on the model described by Joseph Wright (www.texdev.net<i>2009</i>10<i>06</i>a-model-dtx-file/). It is useful for those who plan to create a new Documented LaTeX Source (.dtx) file.</p>
<p>Usage example:</p>
<p> <br/> dtxgen -n 'your name' -m 'your@email.ad' myclass.cls</p>
<p>The script takes some variables such as:</p>
<dl> 
<dt>‣</dt> 
<dd>name and email address of the author,</dd> 
<dt>‣</dt> 
<dd>a short description of the class or package generated from the .dtx file,  </dd> 
<dt>‣</dt> 
<dd>a date  </dd>
</dl>
<p>from environment variables, or from command line options and generates, among more, a template for the .dtx file with some minimal examples. Of course, the user will have to replace those examples with the real work, but the dates, basename, author's name and email address are already in place and, depending on whether you use used a .cls or a .sty extension in the argument, it is formatted to be either a class or a package source file.</p>
<p>If you have an environment with your name and email address defined in NAME and EMAIL, you could simply type:</p>
<p> <br/> dtxgen myclass.cls</p>
<p>and you would end up with five files: myclass.dtx, myclass.cls, myclass.pdf, README.md, and Makefile.</p>
 <h2>Options</h2>
<p>dtxgen recognizes the following options:</p>
<p><b>-h,--help</b></p>
<p>Prints help information and exits.</p><p><b>-H,--Help</b></p><p>print full documentation via less and exit</p><p><b>-V</b></p><p>Prints the script's version and exits.</p><p>-s,--short=X 	A short, one-liner, description for the class or package. By default, the string /A new LaTeX class/ or /A new LaTeX package/ will be used.</p><p>-n,--name=X 	Your name (first name, followed by surname). Alternatively, you can set a default value in the environment variable |NAME|; if you do so and still use this option, the option's value wills have priority.</p>
<p>-m,--mail=X Your email address. Alternatively, you can set a default value ins the environment variable |EMAIL|; if you do so and still use this option, the option's value will have priority.</p>
<p>-c,--class=X For class templates only: inserts a | that the new class will start with the properties of the |...| class. The default is |article|.</p>
<p>-v,--version=X Set the initial version; by default 1.00 wil be used.</p>
<p>-d,--date=X Set the initial version's date. By default, the current date will be used. The date should be entered in the |yyyymmdd| format, although it will be stored the LaTeX way: |yyyy/mm/dd|.</p>
<p>-f,--format=X Latex format to be used for compilation. The default is pdflatex, but you may need another format, like xelatex of lualatex.</p>
<p><b>-i,--history</b></p>
<p>Create a section History instead of the standard Change History section. The standard Change History allows very detailed reports, but most people contine themselves to global remarks about changes between versions, appearing at one place in the document. The --␣history option provides a straightforward history section, formatted in a longtable environment.</p>
 <h2>Makefile</h2>
<p>The Makefile can be used to compile new versions of your work; it contains the following targets:</p>
<p><b>all</b></p>
<p>(the default) generate the style or class file,</p>
<p>the pdf-documentation, and a README.md file.</p><p><b>distclean</b></p><p>remove all files that can be regenerated,</p><p><b>clean</b></p><p>same, except the style or class file, the</p>
<p>pdf-documentation, and a README.md file.</p><p><b>inst</b></p><p>install in the user's TeX tree,</p><p><b>install</b></p><p>install in the local TeX tree (uses sudo)</p><p><b>zip</b></p><p>produce a zip file ready for upload to CTAN</p>
 <h2>Author</h2>
<p>Wybo Dekker (wybodekker@me.com)</p>
 <h2>Copyright</h2>
<p>Released under the GNU General Public License (www.gnu.org<i>copyleft</i>gpl.html)</p>
