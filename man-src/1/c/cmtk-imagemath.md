---
title: "cmtk-imagemath(1)"
name: "cmtk-imagemath"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmtk-imagemath/"
description: "imagemath – Image operations"
---

<p>imagemath – Image operations</p> <h2>DESCRIPTION</h2>
<p>Perform operations on images using stack-based postfix notation.</p>
<p>Images can be read from files and pushed onto the stack. Images on the stack can be processed and combined via different operators. Results of all operations are put back onto the stack, where they can be further processed or written back to image files.</p> <h2>OPTIONS</h2> <h3>Global Toolkit Options (these are shared by all CMTK tools)</h3>
<dl> 
<dt><b>--help</b></dt> 
<dd>Write list of basic command line options to standard output.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Write complete list of basic and advanced command line options to standard output.</dd> 
<dt><b>--wiki</b></dt> 
<dd>Write list of command line options to standard output in MediaWiki markup.</dd> 
<dt><b>--man</b></dt> 
<dd>Write man page source in 'nroff' markup to standard output.</dd> 
<dt><b>--version</b></dt> 
<dd>Write toolkit version to standard output.</dd> 
<dt><b>--echo</b></dt> 
<dd>Write the current command line to standard output.</dd> 
<dt><b>--verbose-level</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set verbosity level.</dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Increment verbosity level by 1 (deprecated; supported for backward compatibility).</dd> 
<dt><b>--threads</b> <i>&lt;integer&gt;</i></dt> 
<dd>Set maximum number of parallel threads (for POSIX threads and OpenMP).</dd>
</dl> <h3>Input/output operations</h3>
<dl> 
<dt><b>--in</b> <i>&lt;string-vector&gt;</i></dt> 
<dd>Read input image(s) to top of stack</dd> 
<dt><b>--out</b> <i>&lt;string&gt;</i></dt> 
<dd>Write output image from top of stack (but leave it on the stack)</dd> 
<dt><b>--set-padding-value</b> <i>&lt;double&gt;</i></dt> 
<dd>Set the value that is interpreted as padding value in subsequently read images.</dd> 
<dt><b>--unset-padding</b></dt> 
<dd>Disable padding. All values in subsequently read images will be interpreted as actual data.</dd>
</dl> <h3>Internal settings</h3>
<dl> 
<dt><b>--float</b></dt> 
<dd>Use single precision for computations and results <b>[This is the default]</b></dd> 
<dt><b>--double</b></dt> 
<dd>Use double precision for computations and results</dd>
</dl> <h3>Stack operations</h3>
<dl> 
<dt><b>--pop</b></dt> 
<dd>Pop (discard) top image from stack.</dd> 
<dt><b>--dup</b></dt> 
<dd>Duplicate image on top of the stack.</dd> 
<dt><b>--all</b></dt> 
<dd>Apply next single-image operation to all images on the stack.</dd>
</dl> <h3>Single-image operators</h3>
<dl> 
<dt><b>--fill</b> <i>&lt;double&gt;</i></dt> 
<dd>Fill top image with constant value (i.e., assign value to all pixels)</dd> 
<dt><b>--abs</b></dt> 
<dd>Apply abs() function to top image</dd> 
<dt><b>--log</b></dt> 
<dd>Apply log() function to top image</dd> 
<dt><b>--logit</b></dt> 
<dd>Apply log(x/(1-x)) function to top image</dd> 
<dt><b>--logistic</b></dt> 
<dd>Apply 1/(1+exp(-x)) function to top image</dd> 
<dt><b>--exp</b></dt> 
<dd>Apply exp() function to top image</dd> 
<dt><b>--sqr</b></dt> 
<dd>Apply square operator to top image</dd> 
<dt><b>--sqrt</b></dt> 
<dd>Apply square root operator to top image</dd> 
<dt><b>--trunc</b></dt> 
<dd>Truncate all values in top image to integer</dd> 
<dt><b>--one-over</b></dt> 
<dd>For each pixel, replace its value x with 1.0/x</dd> 
<dt><b>--scalar-mul</b> <i>&lt;double&gt;</i></dt> 
<dd>Multiply top image with a scalar value</dd> 
<dt><b>--scalar-add</b> <i>&lt;double&gt;</i></dt> 
<dd>Add a scalar to each pixel of the top image</dd> 
<dt><b>--scalar-xor</b> <i>&lt;integer&gt;</i></dt> 
<dd>Bitwise exclusive-or between top level and given scalar value</dd> 
<dt><b>--scalar-and</b> <i>&lt;integer&gt;</i></dt> 
<dd>Bitwise and operation between top level and given scalar value</dd> 
<dt><b>--thresh-below</b> <i>&lt;double&gt;</i></dt> 
<dd>Set values below given threshold to threshold.</dd> 
<dt><b>--thresh-above</b> <i>&lt;double&gt;</i></dt> 
<dd>Set values above given threshold to threshold.</dd>
</dl> <h3>Image pair operators</h3>
<dl> 
<dt><b>--add</b></dt> 
<dd>Add top and second image, place result on stack</dd> 
<dt><b>--mul</b></dt> 
<dd>Multiply top and second image, place result on stack</dd> 
<dt><b>--div</b></dt> 
<dd>Divide top image by second image, place result on stack</dd> 
<dt><b>--atan2</b></dt> 
<dd>Compute atan2() function from tup two image pixel pairs, place result on stack</dd> 
<dt><b>--match-histograms</b></dt> 
<dd>Scale intensities in one image to match intensities of another. The last image pushed onto the stack provides the reference intensity distribution, the preceding image will be modified. Both input images are removed from the stack and the modified image is pushed onto the stack.</dd> 
<dt><b>--match-mean-sdev</b></dt> 
<dd>Scale intensities of one image to match mean and standard deviation of another. The last image pushed onto the stack provides the reference intensity distribution, the preceding image will be modified. Both input images are removed from the stack and the modified image is pushed onto the stack.</dd> 
<dt><b>--match-mean-sdev3</b></dt> 
<dd>Scale intensities of an image by a factor and offset computed from two other images to match their mean and standard deviations. The last image pushed onto the stack provides the reference intensity distribution, the preceding image provides the intensity distribution to match to the reference image's, and the third image on the stack will be modified. All three input images are removed from the stack and the modified image is pushed onto the stack.</dd> 
<dt><b>--mask-average</b></dt> 
<dd>Mask averaging: the top image is taken as a multi-label mask. The pixels in the second image are averaged by mask labels, and then replaced with the average value for each mask label.</dd>
</dl> <h3>Complex Arithmetic</h3>
<dl> 
<dt><b>--complex-div</b></dt> 
<dd>Complex division, (a+ib)/(c+id), assuming four values were put on the stack in order a, b, c, d. Place result on stack, real first, imaginary second (i.e., imaginary is top).</dd>
</dl> <h3>Operators that contract the entire stack into a single image</h3>
<dl> 
<dt><b>--sum</b></dt> 
<dd>Sum all images on stack, place result on stack</dd> 
<dt><b>--product</b></dt> 
<dd>Compute product of all images on stack, place result on stack</dd> 
<dt><b>--average</b></dt> 
<dd>Average all images on stack, place result on stack</dd> 
<dt><b>--variance</b></dt> 
<dd>For each pixel, compute variance over all images on stack, place result on stack</dd> 
<dt><b>--combine-pca</b></dt> 
<dd>Combine images using PCA by projecting onto direction of largest correlation</dd> 
<dt><b>--max-value</b></dt> 
<dd>For each pixel, compute maximum VALUE over all images, place result on stack</dd> 
<dt><b>--min-value</b></dt> 
<dd>For each pixel, compute minimum VALUE over all images, place result on stack</dd> 
<dt><b>--max-index</b></dt> 
<dd>For each pixel, compute INDEX of image with maximum value, place result on stack</dd>
</dl> <h3>Operators that contract a stack of label images into a single label image</h3>
<dl> 
<dt><b>--vote</b></dt> 
<dd>Merge all images on stack with voting, place result on stack</dd> 
<dt><b>--staple</b> <i>&lt;integer&gt;</i></dt> 
<dd>Combine binary maps on the stack using [arg] iterations of the STAPLE algorithm. The result of this operation is the spatial map of 'weights' W, which are the probabilities of image foreground at each pixel. In 'verbose' mode, estimated expert parameters p (sensitivity) and q (specificity) are also written to standard output.</dd> 
<dt><b>--contract-labels</b></dt> 
<dd>Contract multiple label maps into one by selecting the first (over all images on the stack) non-zero label at each pixel</dd> 
<dt><b>--mstaple</b> <i>&lt;integer&gt;</i></dt> 
<dd>Combine multi-label maps on the stack using [arg] iterations of the multi-class STAPLE algorithm.The result of this operation is the combined maximum-likeliood multi-label map.</dd> 
<dt><b>--mstaple-disputed</b> <i>&lt;integer&gt;</i></dt> 
<dd>Like previous operation, apply multi-class STAPLE algorithm, but restrict computation to 'disputed'voxels, i.e., those where the input label maps disagree. This often improves results by reducing, e.g., background effects.</dd> 
<dt><b>--stack-entropy-labels</b></dt> 
<dd>Compute stack entropy at each pixel from integer (label) input images</dd>
</dl> <h2>AUTHORS</h2>
<p>Torsten Rohlfing, with contributions from Michael P. Hasak, Greg Jefferis, Calvin R. Maurer, Daniel B. Russakoff, and Yaroslav Halchenko</p> <h2>LICENSE</h2>
<p>http://www.fsf.org/licensing/licenses/gpl.html</p> <h2>BUGS</h2>
<p>Report bugs at http://nitrc.org/projects/cmtk/</p> <h2>ACKNOWLEDGMENTS</h2>
<p>CMTK is developed with support from the NIAAA under Grant AA021697, National Consortium on Alcohol and Neurodevelopment in Adolescence (N-CANDA): Data Integration Component. From April 2009 through September 2011, CMTK development and maintenance was supported by the NIBIB under Grant EB008381.</p>
