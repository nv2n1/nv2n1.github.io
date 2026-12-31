---

title: "img2txt(1)"
name: "img2txt"
section: "1"
letter: "i"
url: "/docs/linux/man/1-img2txt/"
description: "img2txt – convert images to various text-based coloured files"
---

<p>img2txt – convert images to various text-based coloured files</p> <h2>SYNOPSIS</h2>
<p>img2txt [ -W width ] [ -H height ] [ -x font-width ] [ -y font-height ]</p><dl> 
 
<dd>[ <b>-b</b> <i>brightness</i> ] [ <b>-c</b> <i>contrast</i> ] [ <b>-g</b> <i>gamma</i> ]</dd> 
 
<dd>[ <b>-d</b> <i>dither</i> ] [ <b>-f</b> <i>format</i> ] <i>FILE</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><b>img2txt</b> converts images to colour ASCII characters and outputs them to text-based coloured files.</p>
<p><b>img2txt</b> can load the most widespread image formats: PNG, JPEG, GIF, PNG, BMP etc (see <b>NOTES</b> for details). By default the output text is 60 columns wide, and the line count is computed accordingly to respect aspect ratio of original file. The default output format is standard ANSI coloured text.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-W, --width=&lt;width&gt;</b></dt> 
<dd>Change output column count. If not given, the default is set to 60.</dd> 
<dt><b>-H, --height=&lt;height&gt;</b></dt> 
<dd>Change output line count. If not given, the height is computed to match correct aspect ratio.</dd> 
<dt><b>-x, --font-width=&lt;width&gt;</b></dt> 
<dd>Change output font width. If not given, the default is set to 6. This value will be used for computing aspect ratio.</dd> 
<dt><b>-y, --font-height=&lt;height&gt;</b></dt> 
<dd>Change output font height. If not given, the default is set to 10. This value will be used for computing aspect ratio.</dd> 
<dt><b>-b, --brightness=&lt;brightness&gt;</b></dt> 
<dd>Change image brightness. Default to 1.0.</dd> 
<dt><b>-c, --contrast=&lt;contrast&gt;</b></dt> 
<dd>Change image contrast. Default to 1.0.</dd> 
<dt><b>-g, --gamma=&lt;gamma&gt;</b></dt> 
<dd>Change image gamma. Default to 1.0.</dd> 
<dt><b>-d, --dither=&lt;dither&gt;</b></dt> 
<dd>Change dithering algorithm. This can be one of the following (default to fstein) : <br/> none : Nearest color <br/> ordered2 : Ordered 2x2 <br/> ordered4 : Ordered 4x4 <br/> ordered8 : Ordered 8x8 <br/> random : Random <br/> fstein : Floyd Steinberg</dd> 
<dt><b>-f, --format=&lt;format&gt;</b></dt> 
<dd>Change output format. This can be one of the following (default to ansi) : <br/> ansi : coloured ANSI <br/> caca : internal libcaca format <br/> utf8 : UTF8 with CR <br/> utf8cr : UTF8 with CRLF (MS Windows) <br/> html : HTML with CSS and DIV support <br/> html3 : Pure HTML3 with tables <br/> irc : IRC with ctrl-k codes <br/> bbfr : BBCode (French) <br/> ps : Postscript <br/> svg : Scalable Vector Graphics <br/> tga : Targa Image</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display version of the program and exit.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>img2txt hello.jpg &gt; hello.ans</p>
<p>img2txt --width=40 --format=svg hello.jpg &gt; tinyhello.svg</p>
 <h2>NOTES</h2>
<p>Setting both column and line count (using --width and --height) will let you choose the exact output size without taking aspect ratio in account.</p>
<p>You must compile libcaca package with support of <i>Imlib2</i> to be able to load a wide variety of image formats. Otherwise you will only be able to load regular BMP files.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cacaview/">cacaview</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sam Hocevar &lt;sam@hocevar.net&gt; and Jean-Yves Lamoureux &lt;jylam@lnxscene.org&gt;.</p>
