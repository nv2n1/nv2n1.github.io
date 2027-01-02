---
title: "m-gif(4)"
name: "m-gif"
section: "4"
letter: "m"
url: "/docs/linux/man/4-m-gif/"
description: "m-gif – GIF87a and annimated GIF89a format for (X)MedCon"
---

<p>m-gif – GIF87a and annimated GIF89a format for (X)MedCon</p> <h2>DESCRIPTION</h2><p>The Graphics Interchange Format from CompuServe allows between 1 and 8 bits of color information with an RGB color palette. The image arrays are compressed with an LZW coding. The extension of the file is `.gif'.</p>
<p> <br/> The basic defines for the format:</p>

<pre>---------------------------------------------------------------------------
typedef struct {
        char sig[6];                       /* GIF87a or GIF89a         */
        Uint16 screenwidth,screenheight;   /* screen dimensions        */
        Uint8  flags,background,aspect;    /* background color, ratio  */
} MDC_GIFHEADER;
#define MDC_GIF_GH_SIZE 13
typedef struct {
        Uint16 left,top,width,height;       /* image dimensions         */
        Uint8  flags;
} MDC_GIFIMAGEBLOCK;
#define MDC_GIF_IBLK_SIZE  9
typedef struct {                           /* display information      */
        Uint8 blocksize;
        Uint8 flags;
        Uint16 delay;
        Uint8 transparent_colour;
        Uint8 terminator;
} MDC_GIFCONTROLBLOCK;
#define MDC_GIF_CBLK_SIZE 6
typedef struct {                           /* plain text block         */
        Uint8 blocksize;
        Uint16 left,top;
        Uint16 gridwidth,gridheight;
        Uint8 cellwidth,cellheight;
        Uint8 forecolour,backcolour;
} MDC_GIFPLAINTEXT;
#define MDC_GIF_TBLK_SIZE 13
typedef struct {                           /* application block        */
        Uint8 blocksize;
        char applstring[8];
        char authentication[3];
} MDC_GIFAPPLICATION;
#define MDC_GIF_ABLK_SIZE 12
---------------------------------------------------------------------------</pre>
<p> <br/> What does the format support or not support:</p>

<pre>===========================================================================
Item            Supported                             Not Supported
===========================================================================
Color Map     : max 256 RGB colors                          -
File Endian   : little                                     big
Pixeltypes    : Uint8                                       -
===========================================================================
Scaling factors  : quantify &amp; calibrate factors/image  are NOT supported
---------------------------------------------------------------------------
Dimensions/Image : different dimensions for each image are supported
---------------------------------------------------------------------------
Pixeltypes/Image : different pixeltypes for each image are NOT supported
===========================================================================</pre>
<p> <br/> Because of the flexible nature of the GIF format it could be possible to include scaling factors per image with the GIF extension blocks, but more about this later. The image is stored from left to right and from top to bottom, unless the images are interlaced.</p>
<p> <br/> First some explanation on the GIF format and its different structures.</p>
<p> <br/> ======================= <br/> The <b>GIFHEADER</b> structure <br/> =======================</p>
<p> <br/> This data structure is the very first information in a GIF file:</p>

<dl> 
<dt><b>sig[6]</b></dt> 
<dd>Holds the signature of the file &quot;GIF87a&quot; or &quot;GIF89a&quot;.</dd> 
<dt><b>screenwidth, screenheight</b></dt> 
<dd>The required screen dimensions in pixels to display the images.</dd> 
<dt><b>background</b></dt> 
<dd>This represents the background color. It is in fact an index entry in the color palette.</dd> 
<dt><b>aspect</b></dt> 
<dd>The aspect ratio of the pixels in the image. If this field is not 0 the aspect ratio is: ((gh.aspect + 15) / 64). This entry is always 0 for the GIF87a format.</dd> 
<dt><b>flags</b></dt> 
<dd>This fields contains a number of bits of information. <br/> if (gh.flags &amp; 0x0080) is true, a global color map will follow. <pre>     The number of color bits: ((gh.flags &amp; 0x0007) + 1)
     The number of colors    : (1 &lt;&lt; ((gh.flags &amp; 0x0007) + 1)</pre> if (gh.flags &gt; 0x0008) is true, the color palette is sorted with the most important colors first. This bit is low in GIF87a. <br/> Finally (1 &lt;&lt; ((gh.flags &gt;&gt; 4) + 1) represents the number of color bits in the original image. This bit is low in GIF87a.</dd>
</dl>
<p> <br/> After reading the GIFHEADER and any global colormap, there should be a `block separator' which introduce the following block of GIF information. There are three kind of <b>`block separators'</b> : a comma, an exclamation mark and a semicolon. <br/>
</p>
<pre>                     ','  =&gt;  the next block will be an image
                     '!'  =&gt;  the next block will be an extension
                     ';'  =&gt;  the end of the GIF file</pre>
<p> <br/> The image block after a comma consists of the IMAGEBLOCK structure and the compressed image. The IMAGEBLOCK structure defines the nature of the image and supersedes the global definitions.</p>
<p> <br/> ======================== <br/> The <b>IMAGEBLOCK</b> extension <br/> ========================</p>

<dl> 
<dt><b>left, top</b></dt> 
<dd>The upper left coordinate of the image relative to the screen.</dd> 
<dt><b>width, height</b></dt> 
<dd>The image dimensions. Width is the number of pixels in a line. Depth represents the number of rows.</dd> 
<dt><b>flags</b></dt> 
<dd>This field is similar to the global flags in the GIFHEADER structure. Number of colors in the image is ((iblk.flags &amp; 0x0007) + 1). <br/> If (iblk.flags &amp; 0x0040) is true, the image is <b>interlaced.</b> In this case the image is split into four passes instead of sequential lines: <br/> <br/> 1st pass: lines 0 8 16 24 ... (+8) <br/> 2nd pass: lines 4 12 20 28 ... (+8) <br/> 3rd pass: lines 2 6 10 14 ... (+4) <br/> 4th pass: lines 1 3 5 7 ... (+2) <br/> If (iblk.flags &amp; 0x0080) is true, there is a local color map. <br/> If (iblk.flags &amp; 0x0020) is true, the color map is sorted.</dd>
</dl>
<p> <br/> The next byte, after the IMAGEBLOCK should be the <b>initial image code size</b> The compressed image consists of <b>subblocks</b> of code, of which the first byte gives the amount of code bytes that follow. The last block is a zero-length block. This is how you could skip an image:</p>

<pre>     FILE *fp;
     int i,n;
     do {
       n = fgetc(fp);                     /* get code size               */
       if (n != EOF) {  
         for (i=0; i&lt;n; i++) fgetc(fp);   /* skip the block              */
       }
     }while( (n != 0) &amp;&amp; (n != EOF))      /* read the next block, if any */</pre>
<p> <br/> After reading this hole image block, the next byte should be again a `block separator'. If this separator is an exclamation mark, the following block is an extension. The GIF <b>extension blocks</b> allow additional features.</p>
<p> <br/> ===================== <br/> The <b>COMMENT</b> extension <br/> =====================</p>
<p> <br/> This is a very simple extension. The byte <b>0xfe</b> after a block separator, introduces a comment block. It contains text that does not make part of the image. The comment block is stored as subblocks, ending with a zero-length subblock (or endblock).</p>
<p> <br/> ======================= <br/> The <b>PLAINTEXT</b> extension <br/> =======================</p>
<p> <br/> This is identified by the byte <b>0x01</b> after the block separator. The data structure follows this byte.</p>
<dl> 
<dt><b>left, top</b></dt> 
<dd>The items give the starting position of the displayed text.</dd> 
<dt><b>gridwidth, gridheight</b></dt> 
<dd>Two elements that specify the distance in pixels from one character to the next.</dd> 
<dt><b>cellwidth, cellheight</b></dt> 
<dd>These fields represent the actual dimensions in pixels of the characters to be displayed.</dd> 
<dt><b>forecolor, backcolor</b></dt> 
<dd>Color map indices for the foreground and background respectively.</dd>
</dl>
<p> <br/> The next data after this structure is the text itself, stored in data subblocks just like the comment block is.</p>
<p> <br/> ========================== <br/> The <b>CONTROLBLOCK</b> extension <br/> ==========================</p>
<p> <br/> A GIF file with more then one picture also contains a CONTROLBLOCK extension. The byte <b>0xf9</b> after the block separator, represents this graphics control block. Following this byte is the data structure.</p>

<dl> 
<dt><b>blocksize</b></dt> 
<dd>This field always contains the value 0x04.</dd> 
<dt><b>flags</b></dt> 
<dd>if (cb.flags &amp; 0x01) is true, cb.transparent_color will contain a valid transparent color index. <br/> if (cb.flags &amp; 0x02) is true, the viewing program should wait for user input before displaying the next image. if (cb.delay) is greater than zero, the viewer should at least wait for the number of seconds specified in the delay data field. <br/> The value ((cb.flags &gt;&gt; 2) &amp; 0x0007) tells the method to remove the present image from the screen:</dd>
</dl>

<pre>          0 = do nothing
          1 = leave it
          2 = restore with the background color
          3 = restore with the previous graphic</pre>
<dl> 
<dt><b>delay</b></dt> 
<dd>The delay in 1/100ths of a second to dispose the present graphic.</dd> 
<dt><b>transparent_color</b></dt> 
<dd>This fields represents the color index of the transparent color.</dd> 
<dt><b>terminator</b></dt> 
<dd>Any clues on this?</dd>
</dl>
<p> <br/> ========================= <br/> The <b>APPLICATION</b> extension <br/> =========================</p>
<p> <br/> The final extension is the APPLICATION block. The application data structure is identified by the byte <b>0xff</b> just after the block separator.</p>
<dl> 
<dt><b>blocksize</b></dt> 
<dd>This contains the value 0x0b.</dd> 
<dt><b>applstring</b></dt> 
<dd>An 8-byte string that specifies the creator software.</dd> 
<dt><b>authentication</b></dt> 
<dd>This field should contain 3 bytes based on the applstring field to check the integrity of the applstring field.</dd>
</dl>
<p> <br/> The APPLICATION block extension can be followed by subblocks, ending with a zero-length subblock.</p>
<p> <br/> A special kind of APPLICATION block extension is the <b>LOOPBLOCK</b> extension used for annimated GIF files in concern to Netscape Navigator. This block comes between the GIFHEADER and IMAGEBLOCK data structures. It contains the following items: <br/>
</p>
<pre>       1. An application block
                ap.blocksize      = 0x0b;
                ap.applstring     = &quot;NETSCAPE&quot;;
                ap.authentication = &quot;2.0&quot;;
       2. subblock of 3 bytes: 0x03
                0x01,0xe8,0x03
       3. endblock of 0 bytes: 0x00</pre>
 <h2>NOTES</h2>
<p>For complete information on the GIF format, we liked reading this book: <br/>
</p>
<p> <br/> <b>``Supercharged Bitmapped Graphics''</b> <br/> written by Steve Rimmer <br/> published by Windcrest/McGraw-Hill <br/> ISBN: 0-8306-3788-5</p>
 <h2>FILES</h2><pre>/usr/local/xmedcon/source/m-gif.h     The header file.
/usr/local/xmedcon/source/m-gif.c     The source file.</pre>
 <h2>SEE ALSO</h2><p>medcon(1), xmedcon(1), xmedcon-config(1)</p>
<p> <br/> m-acr(4), m-anlz(4), m-inw(4), m-intf(4), m-ecat(4)</p>
<p> <br/> medcon(3)</p>
 <h2>AUTHOR</h2><p><i>(X)MedCon</i> project was originally written by Erik Nolf (eNlf) for the former PET-Centre at Ghent University (Belgium).</p>

<table> <tr> <td><b>e-mail:</b></td> <td>enlf-at-users.sourceforge.net</td> <td><b>www:</b></td> <td>http://xmedcon.sourceforge.net</td> </tr>
</table>
