---

title: "gdcmconv(1)"
name: "gdcmconv"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gdcmconv/"
description: "gdcmconv – Tool to convert DICOM to DICOM."
---

<p>gdcmconv – Tool to convert DICOM to DICOM.</p> <h2>SYNOPSIS</h2>
<pre><code>gdcmconv [options] file-in file-out</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gdcmconv</b> command line program takes as input a DICOM file (file-in) and process it to generate an output DICOM file (file-out). The command line option dictate the type of operation(s) gdcmconv will use to generate the output file.</p> <h2>PARAMETERS</h2> <pre>file-in   DICOM input filename
file-out  DICOM output filename</pre> <h2>OPTIONS</h2> <pre>  -i --input      DICOM filename
  -o --output     DICOM filename</pre> <h2>SPECIFIC OPTIONS</h2> <pre>  -X --explicit            Change Transfer Syntax to explicit.
  -M --implicit            Change Transfer Syntax to implicit.
  -U --use-dict            Use dict for VR (only public by default).
     --with-private-dict   Use private dict for VR (advanced user only).
  -C --check-meta          Check File Meta Information (advanced user only).
     --root-uid            Root UID.
     --remove-gl           Remove group length (deprecated in DICOM 2008).
     --remove-private-tags Remove private tags.
     --remove-retired      Remove retired tags.</pre> <h2>IMAGE OPTIONS</h2> <pre>  -l --apply-lut                      Apply LUT (non-standard, advanced user only).
  -8 --apply-lut8                     Apply LUT/RGB8 (non-standard, advanced user only).
     --decompress-lut                 Decompress LUT (linearize segmented LUT).
  -P --photometric-interpretation %s  Change Photometric Interpretation (when possible).
  -w --raw                            Decompress image.
  -d --deflated                       Compress using deflated (gzip).
  -J --jpeg                           Compress image in jpeg.
  -K --j2k                            Compress image in j2k.
  -L --jpegls                         Compress image in jpeg-ls.
  -R --rle                            Compress image in rle (lossless only).
  -F --force                          Force decompression/merging before recompression/splitting.
     --generate-icon                  Generate icon.
     --icon-minmax %d,%d              Min/Max value for icon.
     --icon-auto-minmax               Automatically compute best Min/Max values for icon.
     --compress-icon                  Decide whether icon follows main TransferSyntax or remains uncompressed.
     --planar-configuration [01]      Change planar configuration.
  -Y --lossy                          Use the lossy (if possible) compressor.
  -S --split %d                       Write 2D image with multiple fragments (using max size)</pre> <h2>JPEG OPTIONS</h2> <pre>  -q --quality %*f           set quality.</pre> <h2>JPEG-LS OPTIONS</h2> <pre>  -e --allowed-error %*i       set allowed error.</pre> <h2>J2K OPTIONS</h2> <pre>  -r --rate    %*f           set rate.
  -q --quality %*f           set quality.
  -t --tile %d,%d            set tile size.
  -n --number-resolution %d  set number of resolution.
     --irreversible          set irreversible.</pre> <h2>GENERAL OPTIONS</h2> <pre>  -h   --help
         print this help text and exit
  -v   --version
         print version information and exit
  -V   --verbose
         verbose mode (warning+error).
  -W   --warning
         warning mode, print warning information
  -E   --error
         error mode, print error information
  -D   --debug
         debug mode, print debug information</pre> <h2>SPECIAL OPTIONS</h2> <pre>  -I --ignore-errors   convert even if file is corrupted (advanced users only, see disclaimers).</pre> <h2>ENVIRONMENT VARIABLE</h2> <pre>  GDCM_ROOT_UID Root UID</pre> <h2>SIMPLE USAGE</h2>
<p><b>gdcmconv</b> is a great tool to convert broken DICOM implementation into properly parsable DICOM file. Usage is simply:</p>
 <pre>$ gdcmconv input.dcm output.dcm</pre> <p>or if you prefer being explicit:</p>
 <pre>$ gdcmconv -i input.dcm -o output.dcm</pre> <p>Even though gdcmconv can overwrite directly on the same file (input.dcm = output.dcm), it is recommended that user should first convert into a different file to make sure the bug is properly handled by GDCM.</p>
<p>Typical cases where you would want to use gdcmconv in its simple form:</p>

<p>•convert non-cp246 conforming file into conforming cp246,</p>

<p>•convert implicit little endian transfer syntax file meta header into proper explicit little endian transfer syntax,</p>

<p>•convert the GE-13 bytes bug,</p>

<p>•convert dual syntax file: implicit/explicit,</p>

<p>•convert Philips dual Little Endian/Big Endian file,</p>

<p>•convert GDCM 1.2.0 broken UN-2-bytes fields,</p>

<p>•...</p>

<p>•All other broken files listed in the supported refsection.</p>
<p>When no option other is used, only the dataset is inspected. So encapsulated Pixel Data, for instance, is not inspected for well known bugs.</p>
<p>When doing this kind of work, this is usually a good idea to perform some kind of quality control, see gdcmconv Quality Control refsection (down below).</p> <h2>TYPICAL USAGE</h2> <h3>File Meta Header</h3>
<p>Running</p>
 <pre>$ gdcmconv input.dcm output.dcm</pre> <p>Is not enough to recompute file meta header, when input file is buggy. You may want to use: –check-meta</p>
 <pre>$ gdcmconv --check-meta input.dcm output.dcm</pre> <p>See typical cases such as: GE_DLX-8-MONO2-PrivateSyntax.dcm or PICKER-16-MONO2-No_DicomV3_Preamble.dcm from gdcmData.</p> <h3>Conversion to Explicit Transfer Syntax</h3>
<p>To convert a file that was written using Implicit Transfer Syntax into Explicit Transfer Syntax simply use:</p>
 <pre>$ gdcmconv --explicit uncompressed.dcm compressed.dcm</pre> <h3>Compressing to lossless JPEG</h3>
<p>To compress an uncompressed DICOM file to a JPEG Lossless encapsulated format:</p>
 <pre>$ gdcmconv --jpeg uncompressed.dcm compressed.dcm</pre> <h3>Compressing to lossy JPEG</h3>
<p>To compress an uncompressed DICOM file to a JPEG Lossy encapsulated format:</p>
 <pre>$ gdcmconv --lossy --jpeg -q 90 uncompressed.dcm compressed.dcm</pre> <p>Note:</p>
 <pre>  -q is just one of the many way to specify lossy quality, you need to inspect the other cmd line flag to specify lossyness properties.</pre> <h3>Compressing to lossless JPEG-LS</h3>
<p>To compress an uncompressed DICOM file to a JPEG-LS Lossless encapsulated format:</p>
 <pre>$ gdcmconv --jpegls uncompressed.dcm compressed.dcm</pre> <h3>Compressing to lossy JPEG-LS</h3>
<p>To compress an uncompressed DICOM file to a JPEG-LS Lossy encapsulated format:</p>
 <pre>$ gdcmconv --lossy --jpegls -e 2 uncompressed.dcm lossy_compressed.dcm</pre> <p>Note:</p>
<p>-e (or –lossy-error) means that the maximum tolerate error is 2 for each pixel value</p> <h3>Compressing to lossless J2K</h3>
<p>To compress an uncompressed DICOM file to a JPEG-2000 Lossless encapsulated format:</p>
 <pre>$ gdcmconv --j2k uncompressed.dcm compressed.dcm</pre> <h3>Compressing to lossy J2K</h3>
<p>To compress an uncompressed DICOM file to a JPEG-2000 Lossy encapsulated format:</p>
 <pre>$ gdcmconv --lossy -q 55,50,45 --j2k uncompressed.dcm lossy_compressed.dcm</pre> <p>Note:</p>
 <pre>  -q is just one of the many way to specify lossy quality, you need to inspect the other cmd line flag to specify lossyness properties.</pre> <h3>Compressing to lossless RLE</h3>
<p>To compress an uncompressed DICOM file to a RLE Lossless encapsulated format:</p>
 <pre>$ gdcmconv --rle uncompressed.dcm compressed.dcm</pre> <p>There is no such thing as lossy RLE compression.</p> <h3>Split encapsulated DICOM:</h3>
<p>To split an encapsulated stream into smaller chunk (1024 bytes each):</p>
 <pre>$ gdcmconv --split 1024 rle.dcm rle_1024.dcm</pre> <p>If an odd number of bytes is passed it will be rounded down to the next even number (eg. 1025 -&gt; 1024) since DICOM only allow even number for Value Length.</p> <h3>Forcing (re)compression</h3>
<p>Sometime it is necessary to use the –force option. By default when user specify –j2k and input file is already in JPEG 2000 encapsulated DICOM format then no operation takes places. By using –force you make sure that (re)compression operation takes places.</p>
<p>Real life example of why you would use –force:</p>

<p>•When Pixel Data is missing data / is padded with junk</p>

<p>•When you would like to make sure GDCM can handle decompression &amp; recompression cycle</p>
 <h3>Decompressing a Compressed DICOM</h3> <pre>$ gdcmconv --raw compressed.dcm uncompressed.dcm</pre> <p>In the case of uncompress file (Explicit and Implicit) the behavior is to keep the original Transfer Syntax (so Implicit remains Implit)</p> <h3>Decompressing a Compressed DICOM as implicit</h3> <pre>$ gdcmconv --raw --implicit compressed.dcm uncompressed_implicit.dcm</pre> <p>By symmetry it is also possible to use gdcmconv --raw --explicit to make sure that target file is always Explicit TS.</p> <h3>Compressing an uncompressed Icon</h3>
<p>By default when compressing a DICOM Image file, gdcmconv will not compress the icon. A user option needs to be turned on to explicitly force the compression of the Icon Image Sequence Pixel Data</p>
<p>For example, by default we will not compress the Icon Image Sequence Pixel Data attribute:</p>
 <pre>$ gdcmconv --jpeg gdcmData/simpleImageWithIcon.dcm uncompressed_icon.dcm</pre> <p>In the following example we will explicitly compress the Icon Image Sequence Pixel Data attribute. In that case the same Transfer Syntax is being used for both the main Pixel Data and the Pixel Data from the Icon Image Sequence:</p>
 <pre>$ gdcmconv --jpeg --compress-icon gdcmData/simpleImageWithIcon.dcm compressed_icon.dcm</pre> <h3>Generating an Icon</h3>
<p>For some application it might be necessary to produce a small preview of the main image to be able to quickly load that short preview instead of the main image. In that case:</p>
 <pre>$ gdcmconv --raw --generate-icon gdcmData/test.acr test_icon.dcm</pre> <p>In some cases the main Pixel Data element is expressed as pixel defined on 16bits. Since Icon can only store at most pixel of size 8bits, a rescale operation needs to take place. In order to properly select a better interval for doing the rescale operation user can specify the min max used for the rescale operation:</p>
 <pre>$ gdcmconv --raw --generate-icon --icon-minmax 0,192 gdcmData/012345.002.050.dcm icon_minmax.dcm</pre> <h3>Changing the planar Configuration</h3>
<p>Often RLE files are compressed using a different Planar Configuration (RRR ... GGG... BBB...) instead of the usual triplet (RGB ... RGB ... RGB ). So upon decompression the Planar Configuration is 1. This is perfectly legal in DICOM, however this is unconventional, and thus it may be a good idea to also change the planar configuration and set it to the default :</p>
 <pre>$ gdcmconv --raw --planar-configuration 0 compressed.dcm uncompressed1.dcm</pre> <p>To reinvert the planar configuration of file 'uncompressed1.dcm', simply do:</p>
 <pre>$ gdcmconv --raw --planar-configuration 1 uncompressed1.dcm uncompressed2.dcm</pre> <h2>LOSSLESS CONVERSION</h2>
<p>When talking about lossless conversion, there is an ambiguity that need to be understood. To achieve higher compression ratio, the RGB color space is usually not used, in favor of a YBR one. Changing from one color space to the other is (bit level) not lossless.</p>
<p>For more detail, see what are the true lossless transformations as described:</p>
<p><b>http://gdcm.sourceforge.net/wiki/index.php/Color_Space_Transformations</b></p> <h2>QUALITY CONTROL</h2>
<p>One important part when using gdcmconv it to have a way to quality control the output.</p>
<p>You can use 3rd party tool to check the output of gdcmconv is correct.</p> <h3>DCMTK / dicom3tools</h3>
<p>Using another DICOM implementation such as the one from DCMTK or dicom3tools can be a good process to check the output of gdcmconv.</p>

<p>•For DCMTK use: dcmdump</p>

<p>•For dicom3tools use: dcdump</p>
<p>For reference, gdcmconv --raw will act as dcmdjpeg +cn +px, since it never tries to convert color space.</p> <h3>VIM: vimdiff</h3>
<p>You can setup your favorite editor to compare the output, for instance in vim:</p>
 <pre>autocmd BufReadPre *.dcm set ro
autocmd BufReadPost *.dcm silent %!dcmdump -M +uc &quot;%&quot;</pre> <p>then simply do:</p>
 <pre>$ vimdiff input.dcm output.dcm</pre> <h3>vbindiff</h3>
<p>On UNIX you can visually compare binary file using the vbindiff command:</p>
 <pre>$ vbindiff input.dcm output.dcm</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gdcmdump/">gdcmdump</a></b>(1), <b><a href="/docs/linux/man/1-gdcmraw/">gdcmraw</a></b>(1), <b><a href="/docs/linux/man/1-gdcminfo/">gdcminfo</a></b>(1), <b>gdcmdiff</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Mathieu Malaterre</b></p>
<p>Main developer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006, 2011 Mathieu Malaterre</p>
