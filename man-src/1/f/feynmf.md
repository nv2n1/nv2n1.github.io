---

title: "feynmf(1)"
name: "feynmf"
section: "1"
letter: "f"
url: "/docs/linux/man/1-feynmf/"
description: "feynmf – Process LaTeX files using FeynMF"
---

<p>feynmf – Process LaTeX files using FeynMF</p> <h2>SYNOPSIS</h2>
<p>feynmf [-hvqncfT] [-t tfm [-t tfm ...]] [-m mode] file [file ...]</p><p>feynmf [--help] [--version] [--quiet] [--noexec] [--clean] [--force] [--notfm] [--tfm tfm [--tfm tfm ...]] [--mode mode] file [file ...]</p><h2>DESCRIPTION</h2>
<p>The most complicated part of using the <b>FeynMF</b> style appears to be the proper invocation of <b>Metafont</b>. The <b>feynmf</b> script provides a convenient front end and will automagically invoke <b>Metafont</b> with the proper mode and magnification. It will also avoid cluttering system font directories and offers an option to clean them.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short help text.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version of <b>feynmf</b>.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't echo the commands being executed.</dd> 
<dt><b>-n</b>, <b>--noexec</b></dt> 
<dd>Don't execute <b>LaTeX</b> or <b>Metafont</b>.</dd> 
<dt><b>-c</b>, <b>--clean</b></dt> 
<dd>Offer to delete font files that have accidentally been placed in a system directory by the <b>MakeTeXTFM</b> and <b>MakeTeXPK</b> scripts (these scripts are run by <b>tex</b> (and <b>latex</b>) in the background). This option has only been tested with recent versions of UNIX TeX.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Don't ask any questions.</dd> 
<dt><b>-T</b>, <b>--notfm</b></dt> 
<dd>Don't try to prepare fake &quot;.tfm&quot; files for the first run.</dd> 
<dt><b>-t</b>, <b>--tfm</b> <i>tfm</i></dt> 
<dd>Don't try guess the names of the &quot;.tfm&quot; files to fake for the first run and use the given name(s) instead. This option can be useful if our incomplete parsing of the LaTeX input files fails.</dd> 
<dt>-<b>m</b> <i>mode</i>, <b>--mode</b> <i>mode</i></dt> 
<dd>Select the METAFONT mode <i>mode</i>. The default is guessed or &quot;localfont&quot; if the guess fails.</dd> 
<dt><i>file</i></dt> 
<dd>Main <b>LaTeX</b> input files.</dd> 
<dt><i>file</i> ...</dt> 
<dd>Other LaTeX input files that are included by the main file.</dd>
</dl> <h2>AUTHOR</h2>
<p>Thorsten Ohl &lt;Thorsten.Ohl@Physik.TH-Darmstadt.de&gt;</p> <h2>BUGS</h2>
<p>The preparation of &quot;.tfm&quot; files is not foolproof yet, because we can parse <b>TeX</b> files only superficially.</p>
<p>This script has only been tested for recent <b>teTeX</b> distributions of UNIX <b>TeX</b>, though it will probably work with other versions of UNIX <b>TeX</b>. The author will be grateful for portability suggestions, even concerning <b>Borg</b> operating systems, for the benefit of those users that are forced to live with DOS or Windows.</p>
