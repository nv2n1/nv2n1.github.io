---

title: "libnetpbm_ug(3)"
name: "libnetpbm_ug"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libnetpbm_ug/"
description: "libnetpbm_ug – netpbm sample code"
---

<p>libnetpbm_ug – netpbm sample code</p>
 <h2>DESCRIPTION</h2>
<p>The Libnetpbm programming library is part of <b><a href="/docs/linux/man/1-netpbm/">Netpbm</a></b>(1).</p>
 <h2>Contents</h2>
<ul> <li>Example </li> <li><b>libnetpbm</b> Classes </li> <li>Library Initialization classes </li> <li>The <b>pam</b> Structure </li> <li>Plain versus Raw Format </li> <li>Reference   </li>
</ul> <h2>Example</h2>
<p>Here is an example of a C program that uses <b>libnetpbm</b> to read a Netpbm image input and produce a Netpbm image output.</p>

<pre>   /* Example program fragment to read a PAM or PNM image
      from stdin, add up the values of every sample in it
      (I don't know why), and write the image unchanged to
      stdout. */
   #include &lt;netpbm/pam.h&gt;
   struct pam inpam, outpam;
   tuple * tuplerow;
   unsigned int row;
   pm_init(argv[0], 0);
   pnm_readpaminit(stdin, &amp;inpam, PAM_STRUCT_SIZE(tuple_type));
   outpam = inpam; outpam.file = stdout;
   pnm_writepaminit(&amp;outpam);
   tuplerow = pnm_allocpamrow(&amp;inpam);
   for (row = 0; row &lt; inpam.height; ++row) {
       unsigned int column;
       pnm_readpamrow(&amp;inpam, tuplerow);
       for (column = 0; column &lt; inpam.width; ++column) {
           unsigned int plane;
           for (plane = 0; plane &lt; inpam.depth; ++plane) {
               grand_total += tuplerow[column][plane];
           }
       }
       pnm_writepamrow(&amp;outpam, tuplerow);
   }
   pnm_freepamrow(tuplerow);
</pre>
 <h2><b>libnetpbm</b> Classes</h2>
<p>In this section, Guide To Using Libnetpbm, we cover only the PAM functions in <b>libnetpbm</b>. As described in <b>the</b> introduction to <b>libnetpbm</b>&quot; (1), there are four other classes of image processing functions (PBM, PGM, PPM, PNM). They are less important, since you can do everything more easily with the PAM functions, but if you're working on old programs or need the extra efficiency those older functions can sometimes provide, you can find them documented as here: <b>PBM Function Manual</b>(1), <b>PGM Function Manual</b>(1), <b>PPM Function Manual</b>(1), and <b>PNM Function Manual</b>(1).</p>
<p>In case you're wondering, what makes the PAM functions easier to use is:</p>

<ul> <li>Each function handles all the formats. It does so without converting to a common format, so your program can treat the different formats differently if it wants. However, the interface makes it easy for your program to ignore the differences between the formats if that's what you want.  </li> <li>The PAM function parameter lists convey most information about the image with which you're working with a single <b>pam</b> structure, which you can build once and use over and over, whereas the older functions require you to pass up to 5 pieces of image information (height, width, etc.) as separate arguments to every function.    </li>
</ul> <h2>Library Initialization</h2>
<p>Every program that uses the library must initialize the library, i.e. set up the process to use the library, as described in Initialization . That is the purpose of the call to <b>pm_init()</b> in the example above.</p>

 <h2>The <b>pam</b> Structure</h2>
<p>The PAM functions take most of their arguments in the form of a single <b>pam</b> structure. This is not an opaque object, but just a convenient way to organize the information upon which most the functions depend. So you are free to access or set the elements of the structure however you want. But you will find in most cases it is most convenient to call <b>pnm_readpaminit()</b> or <b>pnm_writepaminit()</b> to set the members in the <b>pam</b> structure before calling any other pam functions, and then just to pass the structure unchanged in all future calls to pam functions.</p>
<p>It depends upon the function to which you pass the structure what members are inputs, what members are outputs, and what members are irrelevant.</p>
<p>It is possible for a <b>pam</b> structure <i>not to specify</i> some members, by operation of its <b>len</b> member. When you supply a <b>pam</b> structure as an argument to a function, the function has default behavior defined for unspecified members. All the functions require that you specify at least up through <b>maxval</b>, and some require more.</p>
<p>Likewise, a function the returns a <b>pam</b> structure can return only a subset of the members defined here, according to its setting of the <b>len</b> member. But this normally happens only because the library is old and predates the existence of the omitted members.</p>
<p>The members are:</p>

<dl> 
<dt><b>size</b></dt> 
<dd>The storage size in bytes of this entire structure.  </dd> 
<dt><b>len</b></dt> 
<dd>The length, in bytes, of the information in this structure. The information starts in the first byte and is contiguous. This cannot be greater than <b>size</b>. <b>size</b> and <b>len</b> can be used to make programs compatible with newer and older versions of the Netpbm libraries.  </dd> 
<dt><b>file</b></dt> 
<dd>The file.  </dd> 
<dt><b>format</b></dt> 
<dd>The format code of the image, which tells which of the various Netpbm image formats is being processed. The following macros stand for those format codes:    </dd> 
<dt><b>PAM_FORMAT</b></dt> 
<dd>PAM  </dd> 
<dt><b>RPBM_FORMAT</b></dt> 
<dd>raw PBM format  </dd> 
<dt><b>RPGM_FORMAT</b></dt> 
<dd>raw PGM format  </dd> 
<dt><b>RPPM_FORMAT</b></dt> 
<dd>raw PPM format  </dd> 
<dt><b>PBM_FORMAT</b></dt> 
<dd>plain PBM format  </dd> 
<dt><b>PGM_FORMAT</b></dt> 
<dd>plain PGM format  </dd> 
<dt><b>PPM_FORMAT</b></dt> 
<dd>plain PPM format   <p>There is an important quirk in the meaning of this member when you use the pam structure to write an image: Only the type portion of it is meaningful. A Netpbm format code conveys two pieces of information: The format type (PBM, PGM, PPM, or PAM) and the plainness (plain PBM vs raw PBM, etc.). But when writing, <b>libnetpbm</b> ignores the plainness part and instead takes the plainness from the <b>plainformat</b> member. So <b>PBM_FORMAT</b> and <b>RPBM_FORMAT</b> are identical when writing.</p> <p>This quirk exists for historical purposes; it's necessary for consistency with the older functions such as <b>pnm_writepnmrow()</b> whose <i>format</i> and <i>forceplain</i> arguments are analogous.</p> <p>Before Netpbm 10.32 (February 2006), <b>libnetpbm</b> did not ignore the plainness. This caused many programs to behave poorly, producing plain format output when they should, for backward compatibility at the very least, produce raw format output.</p> <p>A common way to use this member is to copy it and the <b>plainformat</b> member from a pam for an input image to a pam for an output image. When you do that, your output image will be raw format regardless of whether your input image was plain or raw, and this is the conventional behavior of Netpbm programs.</p>  </dd> 
<dt><b>plainformat</b></dt> 
<dd>This is a boolean value (0 = false, 1 = true), meaningful only when writing an image file. It means to write in the plain (text) version of the format indicated by <b>format</b> as opposed to the raw (binary) version. Note that the format code in <b>format</b> would appear to completely specify the format, making <b>plainformat</b> redundant. But see the description of <b>format</b> for why that isn't true. <p>Until Netpbm 10.32 (February 2006), this was defined a little differently. The <b>format</b> member did in fact completely identify the format and <b>plainformat</b> was redundant and existed as a separate member only for computational speed. But this was inconsistent with the older <b>libnetpbm</b> interface (e.g. <b>pnm_writepnm()</b>, and it made it difficult to write backward compatible programs. Before Netpbm 10.32, it affected reading as well as writing.</p> <p><b>libnetpbm</b> image reading functions set this member to false, for your convenience in building an output image pam from an input image pam.</p>  </dd> 
<dt><b>height</b></dt> 
<dd>The height of the image in rows.  </dd> 
<dt><b>width</b></dt> 
<dd>The width of the image in number of columns (tuples per row).  </dd> 
<dt><b>depth</b></dt> 
<dd>The depth of the image (degree of or number of samples in each tuple).  </dd> 
<dt><b>maxval</b></dt> 
<dd>The maxval of the image. See definitions in <b>pam</b>(1).  </dd> 
<dt><b>bytes_per_sample</b></dt> 
<dd>The number of bytes used to represent each sample in the image file. See the format definition in <b>pam</b>(1). This is entirely redundant with <b>maxval</b>. It exists as a separate member for computational speed.  </dd> 
<dt><b>tuple_type</b></dt> 
<dd>The tuple type of the image. See definitions in <b>pam</b>(1). Netpbm defines values for the most common types of visual images, but any value is legal. There are macros for these values:   </dd> 
<dt><b>PAM_PBM_TUPLETYPE</b></dt> 
<dd>black and white image, such as would alternatively be represented by a PBM image.</dd> 
<dt><b>PAM_PGM_TUPLETYPE</b></dt> 
<dd>grayscale image, such as would alternatively be represented by a PGM image.</dd> 
<dt><b>PAM_PPM_TUPLETYPE</b></dt> 
<dd>color image, such as would alternatively be represented by a PPM image.</dd> 
<dt><b>PAM_PBM_ALPHA_TUPLETYPE</b></dt> 
<dd>black and white with a transparency (alpha) information.</dd> 
<dt><b>PAM_PGM_ALPHA_TUPLETYPE</b></dt> 
<dd>grayscale with a transparency (alpha) information.</dd> 
<dt><b>PAM_PPM_ALPHA_TUPLETYPE</b></dt> 
<dd>color with a transparency (alpha) information.   </dd> 
<dt><b>allocation_depth</b></dt> 
<dd>The number of samples for which memory is allocated for any tuple associated with this PAM structure. This must be at least as great as 'depth'. Only the first 'depth' of the samples of a tuple are meaningful. <p>The purpose of this is to make it possible for a program to change the type of a tuple to one with more or fewer planes.</p> <p>0 means the allocation depth is the same as the image depth.</p>  </dd> 
<dt><b>comment_p</b></dt> 
<dd>Pointer to a pointer to a NUL-terminated ASCII string of comments. When reading an image, this contains the comments from the image's PAM header; when writing, the image gets these as comments, right after the magic number line. The individual comments are delimited by newlines and are in the same order as in the PAM header. The &quot;#&quot; at the beginning of a PAM header line that indicates the line is a comment is not part of the comment. <p>On output, NULL means no comments.</p> <p>On input, libnetpbm mallocs storage for the comments and placed the pointer at *comment_p. Caller must free it. NULL means libnetpbm does not return comments and does not allocate any storage.</p> <p>Examples:</p>  <pre>    const char * comments;
    ...
    pam.comment_p = &amp;comments;
    pnm_readpaminit(fileP, &amp;pam, PAM_STRUCT_SIZE(comment_p));
    printf(&quot;The comments are:\n&quot;);
    printf(&quot;%s&quot;, comments)
    free(comments);

    </pre>  <pre>    const char * comments;
    ...
    comments = strdup(&quot;This is a comment 1\nThis is comment 2\n&quot;);
    pam.comment_p = &amp;comments;
    pnm_writepaminit(&amp;pam);
    free(comments);

    </pre> <p>This works only for PAM images. If you read a PNM image, you always get back a null string. If you write a PNM image, you always get an image that contains no comments.</p> <p>This member does not exist before Netpbm 10.35 (August 2006). Before that, there is no way with libnetpbm to get or set comments. The macro <b>PAM_HAVE_COMMENT_P</b> is defined in <b>pam.h</b> where the member exists.</p>      </dd>
</dl> <h2>Plain Versus Raw Format</h2>
<p>The PNM formats each come in two varieties: the older plain (text) format and the newer raw (binary) format. There are different format codes for the plain and raw formats, but which of the two formats the pnm and pam functions write is independent of the format code you pass to them.</p>
<p>The pam functions always write raw formats. If you specify the format code for a plain format, a pam function assumes instead the raw version of that format.</p>
<p>The pnm functions choose between plain and raw based on the <i>forceplain</i> parameter that every write-type pnm function has. If this boolean value is true, the function writes the plain version of the format specified by the format code. If it is false, the function writes the raw version of the format specified by the format code.</p>
<p>We are trying to stamp out the older plain formats, so it would be a wise choice not to write a program that sets <i>forceplain</i> true under any circumstance. A user who needs a plain format can use the <b>pnmtoplainpnm</b> program to convert the output of your program to plain format.</p>
 <h2>Reference</h2>
<p>The <b>Libnetpbm Netpbm Image</b> Processing Manual&quot; (1) describes the the <b>libnetpbm</b> functions for processing image data.</p>
<p>The <b>Libnetpbm Utility Manual</b>(1) describes the functions that are not specifically related to the Netpbm image formats.</p> <h2>DOCUMENT SOURCE</h2>
<p>This manual page was generated by the Netpbm tool 'makeman' from HTML source. The master documentation is at</p>
<dl> 
 
<dd><b>http://netpbm.sourceforge.net/doc/libnetpbm_ug.html</b></dd>
</dl>
