---

title: "pbmtextps(1)"
name: "pbmtextps"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pbmtextps/"
description: "pbmtextps – render text into a PBM image using a postscript interpreter"
---

<p>pbmtextps – render text into a PBM image using a postscript interpreter</p>
 <h2>SYNOPSIS</h2>
<pre><code>pbmtextps [-font fontname] [-fontsize
    float] [-resolution n] [-leftmargin=n]
    [-rightmargin=n] [-topmargin=n]
    [-bottommargin=n] [-ascent=n]
    [-descent=n] [-pad] [-crop] [-stroke
    n] [-asciihex] [-ascii85] [-verbose]
    [-dump-ps] text [text ...]</code></pre><h2>DESCRIPTION</h2>
<p>This program is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
<p><b>pbmtextps</b> takes a single line of text from the command line and renders it into a PBM image. The image is of a single line of text; newline characters in the input have no effect.</p>
<p>See <b>pbmtext</b> for a more sophisticated generator of text, but using less common font formats. <b>pbmtext</b> can generate multiple lines of text.</p>
<p>The <b>-plain</b> <a href="index.html#commonoptions">common option</a> has no effect before Netpbm 10.42 (March 2008). The output is always raw PBM.</p>
 <h3>Margins</h3>
<p>By default, the image is cropped at the top and the right. It is not cropped at the left or bottom so that the text begins at the same position relative to the origin. The size of the default left and bottom margins is explained below.</p>
<p>You can set whatever margin you want with options <b>-leftmargin</b>, <b>-rightmargin</b>, <b>-topmargin</b> and <b>-bottommargin</b>. The specified amount of white space gets added to the far edge of type, e.g. if you specify 10 points for <b>-topmargin</b>, you will get 10 points of white space above the highest character on the line. Specify 0 to crop a side.</p>
<p><b>-ascent</b> adds white space to the top to reach a specified distance above the text baseline, and <b>-descent</b> adds white space to to the bottom to reach a specified distance below the text baseline.</p>
<p><b>-ascent</b> and <b>-descent</b> are more useful than <b>-topmargin</b> and <b>-bottomargin</b> when you render two pieces of text (in separate invocations of <b>pbmtextps</b>) that you will concatenate horizontally. With <b>-ascent</b> and <b>-descent</b>, as long as you specify a value greater than the height or detph of every character in the font, the two images will be the same height with the text baseline in the same place. With <b>-topmargin</b> and <b>-bottommargin</b>, that may not be the case.</p>
<p>Example:</p>

<pre>     $ pbmtextps -font=Times-Roman -descent=20 \
          'The soup is called' &gt; a1.pbm
     $ pbmtextps -font=Itallic -descent=20 'Goulash.' &gt; a2.pbm
     $ pamcat -leftright -jbottom a1.pbm a2.pbm &gt; out.pbm

</pre>
<p>If you're using <b>-descent</b> to line up the segments of text you are <br/> concatenating horizontally with <b>pamcat</b>, use the <b>-jbottom</b> <br/> (justify to bottom) option on <b>pamcat</b> as in the example above. If you <br/> use <b>-ascent</b>, use <b>-jtop</b> instead.</p>
<p>Similarly, if you render two lines of text (in separate invocations of <br/> <b>pbmtextps</b>) that you will concatenate vertically, <b>-ascent</b> and <br/> <b>-descent</b> with sufficiently large values will ensure your baselines <br/> are uniformly spaced.</p>
<p>If you have <b>-ascent</b>, there is probably no point in specifying <b>-topmargin</b> too, but if you do, the effect is cumulative. The same is true of <b>-descent</b> and <b>-bottommargin</b>.</p>
<p><b>-pad</b> pads the image on the top and bottom to the where the highest and lowest characters in the font would reach, even if you don't have those characters in your text. This is useful if you will generate multiple images of text (with multiple invocations of <b>pbmtextps</b>) and concatenate them vertically to create a multiline text image. <b>-pad</b> makes sure the lines in this image are equally spaced.</p>
<p>Example:</p>

<pre>    $ pbmtextps 'cat'   | pamfile
    $ pbmtextps 'Catty' | pamfile

</pre>
<p>The commands above, with no <b>-pad</b>, show that the 'Catty' image is higher because capital C reaches high and 'y' reaches low.</p>

<pre>    $ pbmtextps -pad 'cat'   | pamfile
    $ pbmtextps -pad 'Catty' | pamfile

</pre>
<p>The commands above, with <b>-pad</b>, show that both images are the same height.</p>
<p>If you specify <b>-pad</b> with <b>-ascent</b> or <b>-descent</b>, the larger value is effective.</p>
<p><b>-crop</b> makes the program crop all sides to the far edge of the type. It is the same as -leftmargin=0 -rightmargin=0 -topmargin=0 -bottommargin=0.</p>
<p>You cannot specify any other margin-affecting options with <b>-crop</b>.</p>
<p>The default top margin, when you specify neither <b>-ascent</b>, <b>-topmargin</b>, nor <b>-pad</b>, is as if you specified <b>topmargin=0</b>.</p>
<p>The default bottom margin, when you specify neither <b>-descent</b>, <b>-bottommargin</b>, nor <b>-pad</b>, is as if you specified <b>-descent=</b><i>1.5*fontsize</i>.</p>
<p>The default left margin, when you do not specify <b>-leftmargin</b>, is as if you specified <b>-leftmargin=</b><i>0.5*fontsize</i>.</p>
<p>The default right margin, when you do not specify <b>-rightmargin</b>, is as if you specified <b>-rightmargin=0</b>.</p>

 <h3>Input Text</h3>
<p>The simplest way to specify the text to render is just to specify it, <br/> in ASCII, as the sole argument of the command. For example,</p>

<pre>    
  $ pbmtextps 'hello world'
    
</pre>
<p>But you can also spread it across multiple arguments. <b>pbmtextps</b> <br/> concatenates them right to left with a single space in between:</p>

<pre>    
  $ pbmtextps hello world
    
</pre>
<p>With an <b>-asciihex</b> option, you can specify the text in Postscript's ASCII-HEX code:</p>

<pre>    
  $ pbmtextps -asciihex 68656c6c6f20776f726c64
    
</pre>
<p>You can optionally include the ASCII-HEX text delimiters that would appear around the text in a Postscript program:</p>

<pre>    
  $ pbmtextps -asciihex '&lt;68656c6c6f20776f726c64&gt;'
    
</pre>
<p>Note that the &lt;&gt; delimiters have special meaning to command shells, so if you are invoking <b>pbmtextps</b> via a command shell, be sure to quote them, as is done in this example.</p>

<p>With <b>-asciihex</b>, you can include white space anywhere in the coded text; it has no effect. And you can spread the argument across multiple arguments as for plain ASCII input:</p>

<pre>    
  $ pbmtextps -asciihex '&lt;' 68656c6c6f 20 776f726c64 '&gt;'
    
</pre>
<p>But note that while Postscript allows an ASCII NUL character as white <br/> space, there is no way to pass an argument including a NUL character to <br/> <b>pbmtextps</b>.</p>

<p>With an <b>-ascii85</b> option, you can specify the text in Postscript's ASCII-85 code. This is analogous to <b>-asciihex</b>. The Postscript delimiters for an ASCII-85 text string are &lt;~ ~&gt;.</p>

 <h2>OPTIONS</h2>
<p>In addition to the options common to all programs based on libnetpbm (most notably <b>-quiet</b>, see <a href="index.html#commonoptions"> <br/> Common Options</a> ), <b>pbmtextps</b> recognizes the following command line options:</p>

<dl> 
<dt><b>-font=</b><i>fontname</i></dt> 
<dd> <p>This specifies the font to use. <i>fontname</i> is the name of any valid Postscript font which is installed on the system.</p> <p>The default is <b>TimesRoman</b>.</p> <p>Here is a way to get a list of the names of all the available fonts:</p>  <pre>        $ gs -c '(*) {==} 256 string /Font resourceforall'

    </pre> <p><b>Warning:</b> if <i>fontname</i> does not name a valid font, <b>pbmtextps</b> just uses the default font. It does not tell you it is doing this.</p>  </dd> 
<dt><b>-fontsize=</b><i>float</i></dt> 
<dd>This is the size of the font in points. See the <b>-resolution</b> option for information on how to interpret this size. <p>The default is 24 points.</p> <p>Before Netpbm 10.75 (June 2016), this has to be a whole number.</p>  </dd> 
<dt><b>-resolution=</b><i>n</i></dt> 
<dd>This is the resolution in dots per inch of distance measurements pertaining to generation of the image. PBM images don't have any inherent resolution, so a distance such as &quot;1 inch&quot; doesn't mean anything unless you separately specify what resolution you're talking about. That's what this option does. <p>In particular, the meaning of the font size is determined by this resolution. If the font size is 24 points and the resolution is 150 dpi, then the font size is 50 pixels.</p> <p>The default is 150 dpi.</p>  </dd> 
<dt><b>-leftmargin=</b><i>n</i></dt> 
 
<dt><b>-rightmargin=</b><i>n</i></dt> 
 
<dt><b>-topmargin=</b><i>n</i></dt> 
 
<dt><b>-bottommargin=</b><i>n</i></dt> 
<dd>These options control the margins added to the image, measured from the far edge of the type. See Margins for details. <p>All sizes are in points, as a floating point number.</p> <p>These options were new in Netpbm 10.75 (June 2016).</p>  </dd> 
<dt><b>-ascent=</b><i>n</i></dt> 
 
<dt><b>-descent=</b><i>n</i></dt> 
<dd>These options control the margins added to the image, measured from the text baseline. See Margins for details. <p>Sizes are in points, as a floating point number.</p> <p>These options were new in Netpbm 10.75 (June 2016).</p>  </dd> 
<dt><b>-pad</b></dt> 
<dd>This pads the image on the top and bottom to the where the highest and lowest characters in the font would reach, even if you don't have those characters in your text. See Margins for details. <p>This option was new in Netpbm 10.75 (June 2016).</p>  </dd> 
<dt><b>-crop</b></dt> 
<dd>This makes the program crop all sides to the far edge of the type. It is the same as -leftmargin=0 -rightmargin=0 -topmargin=0 -bottommargin=0. See Margins for details. <p>This option was new in Netpbm 10.75 (June 2016).</p>  </dd> 
<dt><b>-asciihex</b></dt> 
<dd>This means the text in the arguments is in Postscript ASCII-HEX code. See Input Text . <p>You cannot specify this together with <b>-ascii85</b>.</p> <p>This option was new in Netpbm 11.02 (March 2023)</p>  </dd> 
<dt><b>-ascii85</b></dt> 
<dd>This means the text in the arguments is in Postscript ASCII-85 code. See Input Text . <p>You cannot specify this together with <b>-asciihex</b>.</p> <p>This option was new in Netpbm 11.02 (March 2023)</p>  </dd> 
<dt><b>-stroke=</b><i>n</i></dt> 
<dd>This is the width of line, in points, to use for stroke font. There is no default stroke width because the characters are solid by default.  </dd> 
<dt><b>-verbose</b></dt> 
<dd>This option makes <b>pbmtextps</b> display extra information on Standard Error about its processing.  </dd> 
<dt><b>-dump-ps</b></dt> 
<dd>This option makes <b>pbmtextps</b> write to Standard Output the Postscript program it would use to create the image, rather than the image itself. You can use this as input to a Postscript interpreter (such as Ghostscript or a printer) or to understand the program better. <p>This option was new in Netpbm 10.75 (June 2016).</p>    </dd>
</dl> <h2>USAGE</h2>
<p>You can generate antialiased text by using a larger resolution than the default and scaling the image down using <b>pamscale</b>.</p>
<p>See the manual for the similar <b>pbmtext</b> for more advice on usage.</p>
 <h2>HISTORY</h2>
<p><b>pbmtextps</b> was added to Netpbm in Release 10.0 (June 2002).</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pbmtext/">pbmtext</a></b>(1), <b><a href="/docs/linux/man/1-pamcut/">pamcut</a></b>(1), <b><a href="/docs/linux/man/1-pnmcrop/">pnmcrop</a></b>(1), <b><a href="/docs/linux/man/1-pamcomp/">pamcomp</a></b>(1), <b><a href="/docs/linux/man/1-ppmchange/">ppmchange</a></b>(1), <b><a href="/docs/linux/man/1-pnmrotate/">pnmrotate</a></b>(1), <b><a href="/docs/linux/man/1-pamscale/">pamscale</a></b>(1), <b><a href="/docs/linux/man/1-ppmlabel/">ppmlabel</a></b>(1), <b>pbm</b>(1)</p>
 <h2>AUTHOR</h2>
<p>Copyright (C) 2002 by James McCann</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/pbmtextps.html</b></dd>
</dl>
