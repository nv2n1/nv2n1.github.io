---

title: "qrencode(1)"
name: "qrencode"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qrencode/"
description: "qrencode – Encode input data in a QR Code and save as a PNG or EPS image."
---

<p>qrencode – Encode input data in a QR Code and save as a PNG or EPS image.</p> <h2>SYNOPSIS</h2>
<pre><code>qrencode [-o FILENAME] [OPTION]... [STRING]</code></pre><h2>DESCRIPTION</h2>
<p>Libqrencode is a library for encoding data in a QR Code symbol, a kind of 2D symbology that can be scanned by handy terminals such as a mobile phone with CCD. The capacity of QR Code is up to 7000 digits or 4000 characters, and has high robustness.</p>
<p>Qrencode is a utility software using libqrencode to encode string data in a QR Code and save as a PNG or EPS image.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>display help message.</dd> 
<dt><b>-o FILENAME, --output=FILENAME</b></dt> 
<dd>write image to FILENAME. If '-' is specified, the result will be output to standard output. If -S is given, structured symbols are written to FILENAME-01.png, FILENAME-02.png, ... (suffix is removed from FILENAME, if specified)</dd> 
<dt><b>-r FILENAME, --read-from=FILENAME</b></dt> 
<dd>read input data from FILENAME.</dd> 
<dt><b>-s NUMBER, --size=NUMBER</b></dt> 
<dd>specify the size of dot (pixel). (default=3)</dd> 
<dt><b>-l {LMQH}, --level={LMQH}</b></dt> 
<dd>specify error correction level from L (lowest) to H (highest). (default=L)</dd> 
<dt><b>-v NUMBER, --symversion=NUMBER</b></dt> 
<dd>specify the minimum version of the symbol. See SYMBOL VERSIONS for more information. (default=auto)</dd> 
<dt><b>-m NUMBER, --margin=NUMBER</b></dt> 
<dd>specify the width of margin. (default=4)</dd> 
<dt><b>-d NUMBER, --dpi=NUMBER</b></dt> 
<dd>specify the DPI of the generated PNG. (default=72)</dd> 
<dt><b>-t {PNG,PNG32,EPS,SVG,XPM,ANSI,ANSI256,ASCII,ASCIIi,UTF8,UTF8i,ANSIUTF8,ANSIUTF8i,ANSI256UTF8}</b></dt> 
 
<dt><b>--type={PNG,PNG32,EPS,SVG,XPM,ANSI,ANSI256,ASCII,ASCIIi,UTF8,UTF8i,ANSIUTF8,ANSIUTF8i,ANSI256UTF8}</b></dt> 
<dd>specify the type of the generated image. (default=PNG)</dd> 
<dt><b>-S, --structured</b></dt> 
<dd>make structured symbols. Version number must be specified with '-v'.</dd> 
<dt><b>-k, --kanji</b></dt> 
<dd>assume that the input text contains kanji (shift-jis).</dd> 
<dt><b>-c, --casesensitive</b></dt> 
<dd>encode lower-case alphabet characters in 8-bit mode. (default)</dd> 
<dt><b>-i, --ignorecase</b></dt> 
<dd>ignore case distinctions and use only upper-case characters.</dd> 
<dt><b>-8, --8bit</b></dt> 
<dd>encode entire data in 8-bit mode. -k, -c and -i will be ignored.</dd> 
<dt><b>-M, --micro</b></dt> 
<dd>encode in a Micro QR Code. See MICRO QR CODE for more information.</dd> 
<dt><b>--rle</b></dt> 
<dd>enable run-length encoding for SVG.</dd> 
<dt><b>--svg-path</b></dt> 
<dd>use single path to draw modules for SVG.</dd> 
<dt><b>--inline</b></dt> 
<dd>only useful for SVG output, generates an SVG without the XML tag.</dd> 
<dt><b>--foreground=RRGGBB[AA]</b></dt> 
 
<dt><b>--background=RRGGBB[AA]</b></dt> 
<dd>specify foreground/background color in hexadecimal notation. 6-digit (RGB) or 8-digit (RGBA) form are supported. Color output support available only in PNG, EPS and SVG.</dd> 
<dt><b>--strict-version</b></dt> 
<dd>disable automatic version number adjustment. If the input data is too large for the specified version, the program exits with the code of 1.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>display the version number and copyrights of the qrencode.</dd> 
<dt><b>--verbose</b></dt> 
<dd>display verbose information to stderr.</dd> 
<dt><b>[STRING]</b></dt> 
<dd>input data. If it is not specified, data will be taken from standard input.  </dd>
</dl> <h2>SYMBOL VERSIONS</h2>
<p>The symbol versions of QR Code range from Version 1 to Version 40. Each version has a different module configuration or number of modules, ranging from Version 1 (21 x 21 modules) up to Version 40 (177 x 177 modules). Each higher version number comprises 4 additional modules per side by default. See http://www.qrcode.com/en/about/version.html for a detailed version list.</p>
 <h2>MICRO QR CODE</h2>
<p>With Micro QR Code, You can embed data in a smaller area than with QR Code, but the data capacity is strongly limited. The symbol versions range from Version 1 to 4.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>qrencode -l L -v 1 -o output.png 'Hello, world!'</b></dt> 
<dd>encode into a symbol version 1, level L.</dd> 
<dt><b>qrencode -iSv 1 --output=output.png</b></dt> 
<dd>read standard input and encode it into a structured-appended symbols in case-insensitive mode.</dd> 
<dt><b>qrencode -S -v 40 -l L -r bigfile.txt -o output.png</b></dt> 
<dd>read input data from bigfile.txt and encode into a symbol version 40, level L.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Kentaro Fukuchi.</p>
 <h2>RESOURCES</h2>
<dl> 
<dt>Main Web Site: https://fukuchi.org/works/qrencode/</dt> 
 
<dt>Source code repository: https://github.com/fukuchi/libqrencode/</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2018 Kentaro Fukuchi.</p>
