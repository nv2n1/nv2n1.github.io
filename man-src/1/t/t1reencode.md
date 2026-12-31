---

title: "t1reencode(1)"
name: "t1reencode"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t1reencode/"
description: "t1reencode – re-encode a PostScript Type 1 font"
---

<p>t1reencode – re-encode a PostScript Type 1 font</p> <h2>SYNOPSIS</h2>
<pre><code>t1reencode -e ENCODING [OPTIONS...] font [outputfile]</code></pre><h2>DESCRIPTION</h2>
<p><b>T1reencode</b> changes a PostScript Type 1 font's embedded encoding. The re-encoded font is written to the standard output (but see the <b>--output</b> option). If no input font file is supplied, <b>t1reencode</b> reads a PFA or PFB font from the standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--encoding</b>=<i>file</i>, <b>-e</b> <i>file</i></dt> 
<dd>Read the encoding from <i>file</i>, which must contain an encoding in <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) format. Alternatively, <i>file</i> can be one of the following special names, in which case the corresponding standard encoding is used.  </dd>
</dl> <dl> 
<dt><b>Name</b></dt> 
<dd><b>Source</b></dd> 
<dt>StandardEncoding</dt> 
<dd>Adobe</dd> 
<dt>ISOLatin1Encoding</dt> 
<dd>Adobe/ISO (synonym: ISO_8859_1_Encoding)</dd> 
<dt>ExpertEncoding</dt> 
<dd>Adobe</dd> 
<dt>ExpertSubsetEncoding</dt> 
<dd>Adobe</dd> 
<dt>SymbolEncoding</dt> 
<dd>Adobe</dd> 
<dt>ISOLatin2Encoding</dt> 
<dd>ISO (synonym: ISO_8859_2_Encoding)</dd> 
<dt>ISOLatin3Encoding</dt> 
<dd>ISO (synonym: ISO_8859_3_Encoding)</dd> 
<dt>ISOLatin4Encoding</dt> 
<dd>ISO (synonym: ISO_8859_4_Encoding)</dd> 
<dt>ISOCyrillicEncoding</dt> 
<dd>ISO (synonym: ISO_8859_5_Encoding)</dd> 
<dt>ISOGreekEncoding</dt> 
<dd>ISO (synonym: ISO_8859_7_Encoding)</dd> 
<dt>ISOLatin5Encoding</dt> 
<dd>ISO (synonym: ISO_8859_9_Encoding)</dd> 
<dt>ISOLatin6Encoding</dt> 
<dd>ISO (synonym: ISO_8859_10_Encoding)</dd> 
<dt>ISOThaiEncoding</dt> 
<dd>ISO (synonym: ISO_8859_11_Encoding)</dd> 
<dt>ISOLatin7Encoding</dt> 
<dd>ISO (synonym: ISO_8859_13_Encoding)</dd> 
<dt>ISOLatin8Encoding</dt> 
<dd>ISO (synonym: ISO_8859_14_Encoding)</dd> 
<dt>ISOLatin9Encoding</dt> 
<dd>ISO (synonym: ISO_8859_15_Encoding)</dd> 
<dt>KOI8REncoding</dt> 
<dd>-</dd>
</dl> 
<dl> 
<dt><b>--encoding-text</b>=<i>text</i>, <b>-E</b> <i>text</i></dt> 
<dd>Use the encoding in the <i>text</i> argument, which must be formatted as a <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1) encoding. One of <b>--encoding</b> and <b>--encoding-text</b> must be supplied.  </dd> 
<dt><b>--name</b>=<i>name</i>, <b>-n</b> <i>name</i></dt> 
<dd>Set the output font's PostScript name to <i>name</i>. The default is the input font name followed by the encoding's name.  </dd> 
<dt><b>--full-name</b>=<i>name</i>, <b>-N</b> <i>name</i></dt> 
<dd>Set the output font's FullName to <i>name</i>. The default is the input FullName followed by the encoding's name.  </dd> 
<dt><b>--output</b>=<i>file</i>, <b>-o</b> <i>file</i></dt> 
<dd>Send output to <i>file</i> instead of standard output.  </dd> 
<dt><b>--pfb</b>, <b>-b</b></dt> 
<dd>Output a PFB font. This is the default.  </dd> 
<dt><b>--pfa</b>, <b>-a</b></dt> 
<dd>Output a PFA font.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage information and exit.  </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version number and some short non-warranty information and exit.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>T1reencode</b> exits with value 0 if a re-encoded font was successfully generated, and 1 otherwise.</p> <h2>NOTES</h2>
<p><b>T1reencode</b> should be used only in special situations. It's generally much better to use PostScript commands to re-encode a font; for instance, executing the PostScript commands to generate two differently-encoded versions of a single font will take up much less memory than loading two <b>t1reencode</b>d fonts.</p> <h2>EXAMPLES</h2>
<p>This command re-encodes Frutiger Roman in the ISO Latin 1 encoding. The new font will have the PostScript name Frutiger-RomanISOLatin1Encoding.</p>

<pre>    <b>t1reencode</b> <b>-e</b> ISOLatin1Encoding FrutiRom.pfb \
            <b>-o</b> FrutiRomISOL1.pfb</pre>
<p>This series of commands, which use <b><a href="/docs/linux/man/1-cfftot1/">cfftot1</a></b>(1) and <b><a href="/docs/linux/man/1-otftotfm/">otftotfm</a></b>(1) as well as <b>t1reencode</b> itself, generate a version of Warnock Pro Regular with old-style figures in the slots for numbers (because of <b>otftotfm</b>'s <b>-f</b>onum option). The new font will be called WarnockPro-RegularOsF.</p>

<pre>    <b>otftotfm</b> <b>-f</b>onum WarnockPro-Regular.otf \
            <b>--output-encoding</b> /tmp/osf.enc
    <b>cfftot1</b> WarnockPro-Regular.otf | <b>t1reencode</b> <b>-e</b> /tmp/osf.enc \
            <b>-n</b> WarnockPro-RegularOsF <b>-N</b> &quot;Warnock Pro Regular OsF&quot; \
            <b>-o</b> WarnoProRegOsF.pfb</pre> <h2>SEE ALSO</h2>
<p><i>Adobe Type 1 Font Format</i>, <b><a href="/docs/linux/man/1-dvips/">dvips</a></b>(1), <b><a href="/docs/linux/man/1-cfftot1/">cfftot1</a></b>(1), <b><a href="/docs/linux/man/1-otftotfm/">otftotfm</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Eddie Kohler (ekohler@gmail.com)</p>
