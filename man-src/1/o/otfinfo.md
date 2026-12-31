---

title: "otfinfo(1)"
name: "otfinfo"
section: "1"
letter: "o"
url: "/docs/linux/man/1-otfinfo/"
description: "otfinfo – report information about OpenType fonts"
---

<p>otfinfo – report information about OpenType fonts</p> <h2>SYNOPSIS</h2>
<pre><code>otfinfo [-sfzpvag] [FILE...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Otfinfo</b> reports information about the named OpenType font <i>FILE</i>s (or standard input, if no <i>FILE</i>s are given). Results are printed to standard output. Each line is prefaced with the relevant <i>FILE</i> if more than one <i>FILE</i> was supplied.</p> <h2>OPTIONS</h2>
<p>With long options, you need type only as many characters as will make the option unique.</p> <h3>Query options</h3>
<dl> 
<dt><b>-s</b>, <b>--scripts</b></dt> 
<dd>Print supported scripts and language systems. The scripts are printed one per line, with human-readable descriptions; for example: <pre>  cyrl            Cyrillic
  grek            Greek
  latn            Latin
  latn.TUR        Latin/Turkish</pre>  </dd> 
<dt><b>-f</b>, <b>--features</b></dt> 
<dd>Print GSUB and GPOS features supported by the selected script (see the <b>--script</b> option below). The scripts are printed one per line, with human-readable descriptions; for example: <pre>  aalt    Access All Alternates
  c2sc    Small Capitals From Capitals
  case    Case-Sensitive Forms
  cpsp    Capital Spacing
  ...
  zero    Slashed Zero</pre>  </dd> 
<dt><b>-z</b>, <b>--optical-size</b></dt> 
<dd>Print optical size information. For example: <pre>  design size 11 pt, size range (8.4 pt, 13 pt], subfamily ID 11, subfamily name Semibold Italic</pre>  </dd> 
<dt><b>-p</b>, <b>--postscript-name</b></dt> 
<dd>Print each font's PostScript name. For example: <pre>  MinionPro-SemiboldItCapt</pre>  </dd> 
<dt><b>-a</b>, <b>--family</b></dt> 
<dd>Print each font's family name. For example: <pre>  Minion Pro</pre>  </dd> 
<dt><b>-v</b>, <b>--font-version</b></dt> 
<dd>Print font version information, if available. For example: <pre>  OTF 1.013;PS 001.000;Core 1.0.27;makeotf.lib(1.11)</pre>  </dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Print each font's name, version, designer, vendor, copyright, and license information. For example: <pre>  Family:              Minion Pro
  Subfamily:           Regular
  Full name:           Minion Pro
  PostScript name:     MinionPro-Regular
  Version:             OTF 1.011;PS 001.000;Core 1.0.27;makeotf.lib1.3.1
  Unique ID:           1.011;ADBE;MinionPro-Regular
  Designer:            Robert Slimbach
  Vendor URL:          http://www.adobe.com/type/
  Trademark:           Minion is either a registered trademark or a trademark of Adobe Systems Incorporated in the United States and/or other countries.
  Copyright:           © 2000 Adobe Systems Incorporated. All Rights Reserved. U.S. Patent Des. 337,604. Other patents pending.
  License URL:         http://www.adobe.com/type/legal.html</pre>  </dd> 
<dt><b>-g</b>, <b>--glyphs</b></dt> 
<dd>Print the name of every glyph in each font, one per line. For example: <pre>  .notdef
  space
  exclam
  ...
  ncommaaccent.end
  lje.alt</pre>  </dd> 
<dt><b>-u</b>, <b>--unicode</b></dt> 
<dd>Print each Unicode code point supported by the font, followed by the glyph number representing that code point (and, if present, the name of the corresponding glyph).  </dd> 
<dt><b>--variable</b></dt> 
<dd>Print information about a variable font's variation axes, including their names and parameter ranges. For example: <pre>  Axis 0:                 wght
  Axis 0 name:            Weight
  Axis 0 range:           300 800
  Axis 0 default:         400
  Axis 1:                 wdth
  Axis 1 name:            Width
  Axis 1 range:           75 100
  Axis 1 default:         100
  Instance 0 name:        Light
  Instance 0 position:    300 100
  Instance 1 name:        Regular
  Instance 1 position:    400 100</pre>  </dd> 
<dt><b>-t</b>, <b>--tables</b></dt> 
<dd>Print the size and name of every OpenType table in the font. For example: <pre>       52 BASE
    87723 CFF
     4940 DSIG
    21366 GPOS
  ...</pre>  </dd> 
<dt><b>-T</b> <i>table</i>, <b>--dump-table=</b><i>table</i></dt> 
<dd>Print the contents of the font's OpenType table <i>table</i>.</dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt><b>--script=</b><i>script[.<i>lang</i>]</i></dt> 
<dd>Select the script system <i>script</i> and language system <i>lang</i> used to look up features by <b>--features</b>. Examples include &quot;latn&quot; (Latin script), &quot;grek&quot; (Greek script), and &quot;yi.YIC&quot; (Yi script with classic characters). If <i>lang</i> is not specified, otfinfo will use the default language system for that script. Defaults to &quot;latn&quot;.  </dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Write progress messages to standard error.  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Do not generate any error messages.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-otftotfm/">otftotfm</a></b>(1)</p>
<p><i>OpenType Specification</i>, Version 1.4</p> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
