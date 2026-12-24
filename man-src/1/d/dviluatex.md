---

title: "dviluatex(1)"
name: "dviluatex"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dviluatex/"
description: "luatex, dviluatex, luahbtex, luajithbtex, luajittex, texlua, texluac, texluajit, texluajitc – TeX extended with Lua as an embedded scripting language"
---

<p>luatex, dviluatex, luahbtex, luajithbtex, luajittex, texlua, texluac, texluajit, texluajitc – TeX extended with Lua as an embedded scripting language</p> <h2>SYNOPSIS</h2>
<pre><code>luatex [--lua=luafile] [options]
    [&amp;format] [ file [ more-input ] | [
    \more-input ]</code></pre><h2>DESCRIPTION</h2>
<p>Run the LuaTeX typesetter on <i>file</i>[.tex], usually creating <i>file<b>.pdf</b></i>. If the file argument has no extension, &quot;.tex&quot; will be appended to it. See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) for details of command-line parsing, with the exceptions described here.</p>
<p>LuaTeX began as an extended version of pdfTeX with <b><a href="/docs/linux/man/1-lua/">lua</a></b>(1) as an embedded scripting language, Unicode and OpenType/TrueType font support, the e-TeX and Omega extensions, as well as an integrated MetaPost library. It can generate either pdf or dvi output. For more information about LuaTeX, see https://www.luatex.org; or you can read the LuaTeX manual using the texdoc utility (<b>texdoc luatex</b>).</p>
<p>All LuaTeX text input and output is read natively as Unicode text, although filters make it possible to support any encoding. Caveat: just because any Unicode character can be recognized as input does not mean it can be typeset as output; you still have to load the necessary fonts.</p>
<p>If the program is called as <b>texlua</b> it acts as a Lua interpreter. If called as <b>texluac</b> it acts as a Lua bytecode compiler.</p>
<p>By default, <b>luatex</b> produces pdf output, and <b>dviluatex</b> produces dvi output; both executables behave identically otherwise, within the limits of the output format. Both variants can be configured to produce either dvi or pdf output.</p>
<p>In pdf mode, LuaTeX can natively handle the pdf, jpg, jbig2, and png graphics formats, but not PostScript or Encapsulated PostScript (eps) graphics; see <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1). As a special case, the PostScript files output by MetaPost can be handled directly via the <i>supp-pdf.tex</i> and <i>supp-pdf.mkii</i> macros.</p>
<p>The regular <b>luatex</b> programs embed Lua 5.3, developed by PUC-Rio; the <b>jit</b> variants such as <b>luajittex</b> embed LuaJIT for just-in-time compilation, developed by Mike Pall.</p>
<p>The <b>luahbtex</b> variant includes the HarfBuzz engine for glyph shaping. HarfBuzz must still be explicitly enabled at the TeX level.</p>
<p>By default, LuaTeX does not provide any primitives beyond those from TeX3. All extended primitives must be enabled at runtime using \directlua; see the LuaTeX manual and existing format-building files, e.g., luatex.ini.</p> <h2>OPTIONS</h2>
<p>For the common TeX command-line options and handling, see <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p>
<p>When the LuaTeX executable starts, it looks for the <b>--lua</b> command-line option. If there is no <b>--lua</b> option, the command line is interpreted similarly to traditional pdfTeX and Aleph. But if the option is present, LuaTeX will enter an alternative mode of command-line parsing, unrelated to the standard Web2C programs. The presence of <b>--lua</b> thus makes all other options unreliable, because the Lua initialization file can disable the default file searching via Kpathsea and/or hook functions into various callbacks.</p>
<dl> 
<dt><b>--lua=</b><i>luafile</i></dt> 
<dd>The Lua initialization file. The LuaTeX executables embed a default initialization file (luatex-core.lua); if this option is used, <i>luafile</i> will be used instead. The Lua initialization file is responsible for setting up security restrictions, path searching behaviour, and other low-level settings, so you must be careful when using a custom file or else you will likely crash the engine. If this option is used, you must pass the same file both when dumping the format and when typesetting a document. This option is used by ConTeXt.</dd>
</dl>
<p>The following two options alter the executable behaviour:</p>
<dl> 
<dt><b>--luaonly</b></dt> 
<dd>Start LuaTeX as a Lua interpreter. In this mode, it will set Lua's <i>arg[0]</i> to the found script name, pushing preceding options in negative values and the rest of the command line in the positive values, just like the Lua interpreter. LuaTeX will exit immediately after executing the specified Lua script.</dd> 
<dt><b>--luaconly</b></dt> 
<dd>Start LuaTeX as a Lua bytecode compiler. In this mode, LuaTeX is exactly like <b>luac</b> from the standalone Lua distribution, except that it does not have the <b>-l</b> switch, and that it accepts and ignores the <b>--luaconly</b> switch.</dd> 
<dt><b>--safer</b></dt> 
<dd>Disable most file-modifying and program-executing Lua functions. This option is disabled by default since it breaks most documents.</dd> 
<dt><b>--luadebug</b></dt> 
<dd>Enables the standard Lua <i>debug</i> module, which is disabled by default for security reasons. This option is implicitly enabled when unrestricted shell-escape is enabled.</dd> 
<dt><b>--[no-]socket</b></dt> 
<dd>Enables the Lua <i>socket</i> module, which allows TeX documents to make arbitrary network requests, and is disabled by default for security reasons. This option is implicitly enabled when unrestricted shell escape is enabled.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1) and <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1).</p> <h2>BUGS</h2>
<p>See <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aleph/">aleph</a></b>(1), <b><a href="/docs/linux/man/1-etex/">etex</a></b>(1), <b><a href="/docs/linux/man/1-lua/">lua</a></b>(1), <b><a href="/docs/linux/man/1-mpost/">mpost</a></b>(1), <b><a href="/docs/linux/man/1-pdftex/">pdftex</a></b>(1), <b><a href="/docs/linux/man/1-tex/">tex</a></b>(1).</p>
<p>LuaTeX home page: https://luatex.org <br/> Package page on CTAN: https://ctan.org/pkg/luatex <br/> LuaTeX reference manual: https://mirror.ctan.org/systems/doc/luatex/luatex.pdf <br/> Web2c manual: https://tug.org/web2c <br/> Kpathsea manual: https://tug.org/kpathsea</p>
<p>Numerous articles have been published in <i>TUGboat</i> about LuaTeX: https://tug.org/TUGboat/Contents</p> <h2>AUTHORS</h2>
<p>TeX was created by Donald E. Knuth. The primary authors of the LuaTeX enhancements are Taco Hoekwater, Hartmut Henkel, Hans Hagen, and Luigi Scarso, with help from Martin Schröder, Karel Skoupý, and Hàn The Thành.</p>
<p>Bug reports: dev-luatex@ntg.nl <br/> Public discussion list for LuaTeX-specific issues: https://lists.tug.org/luatex <br/> Public discussion list for all things TeX: https://lists.tug.org/texhax</p>
