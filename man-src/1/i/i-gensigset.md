---
title: "i.gensigset(1)"
name: "i-gensigset"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-gensigset/"
description: "i.gensigset – Generates statistics for i.smap from raster map."
---

<p><i></i><b>i.gensigset</b> - Generates statistics for i.smap from raster map.</p> <h2>KEYWORDS</h2>
<p>imagery, classification, supervised classification, SMAP, signatures</p> <h2>SYNOPSIS</h2>
<p>i.gensigset i.gensigset --help i.gensigset trainingmap=name group=name subgroup=name signaturefile=name [maxsig=integer] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>trainingmap</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Ground truth training map</dd> 
<dt><b>group</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input imagery group</dd> 
<dt><b>subgroup</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input imagery subgroup</dd> 
<dt><b>signaturefile</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output file containing result signatures</dd> 
<dt><b>maxsig</b>=<i>integer</i></dt> 
<dd>Maximum number of sub-signatures in any class <br/> Default: <i>5</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.gensigset</i> is a non-interactive method for generating input into <i>i.smap.</i> It is used as the first pass in the a two-pass classification process. It reads a raster map layer, called the training map, which has some of the pixels or regions already classified. <i>i.gensigset</i> will then extract spectral signatures from an image based on the classification of the pixels in the training map and make these signatures available to <i>i.smap.</i></p>
<p>The user would then execute the GRASS program <i></i> <i>i.smap</i> to create the final classified map.</p>
<p>This module generates signature files of type &quot;sigset&quot;. Use module i.signatures to manage generated signature files.</p>
<p>For all raster maps used to generate signature file it is recommended to have semantic label set. Use <i>r.support</i> to set semantic labels of each member of the imagery group. Signatures generated for one scene are suitable for classification of other scenes as long as they consist of same raster bands (semantic labels match). If semantic labels are not set, it will be possible to use obtained signature file to classify only the same imagery group used for generating signatures.</p>
<p>An usage example can be found in i.smap documentation.</p> <h2>OPTIONS</h2> <h3>Parameters</h3>
<dl> 
<dt><b>trainingmap=</b><i>name</i> </dt> 
<dd>ground truth training map</dd>
</dl>
<p>This raster layer, supplied as input by the user, has some of its pixels already classified, and the rest (probably most) of the pixels unclassified. Classified means that the pixel has a non-zero value and unclassified means that the pixel has a zero value.</p>
<p>This map must be prepared by the user in advance by using a combination of <i>wxGUI vector digitizer</i> and <i>v.to.rast</i>, or some other import/development process (e.g., <i>v.transects)</i> to define the areas representative of the classes in the image.</p>
<p>At present, there is no fully-interactive tool specifically designed for producing this layer.</p>
<dl> 
<dt><b>group=</b><i>name</i> </dt> 
<dd>imagery group</dd>
</dl>
<p>This is the name of the group that contains the band files which comprise the image to be analyzed. The <i>i.group</i> command is used to construct groups of raster layers which comprise an image.</p>
<dl> 
<dt><b>subgroup=</b><i>name</i> </dt> 
<dd>subgroup containing image files</dd>
</dl>
<p>This names the subgroup within the group that selects a subset of the bands to be analyzed. The <i>i.group</i> command is also used to prepare this subgroup. The subgroup mechanism allows the user to select a subset of all the band files that form an image.</p>
<dl> 
<dt><b>signaturefile=</b><i>name</i> </dt> 
<dd>resultant signature file</dd>
</dl>
<p>This is the resultant signature file (containing the means and covariance matrices) for each class in the training map that is associated with the band files in the subgroup selected.</p>
<dl> 
<dt><b>maxsig=</b><i>value</i> </dt> 
<dd>maximum number of sub-signatures in any class <br/> default: 5</dd>
</dl>
<p>The spectral signatures which are produced by this program are &quot;mixed&quot; signatures (see NOTES). Each signature contains one or more subsignatures (representing subclasses). The algorithm in this program starts with a maximum number of subclasses and reduces this number to a minimal number of subclasses which are spectrally distinct. The user has the option to set this starting value with this option.</p> <h2>NOTES</h2>
<p>The algorithm in <i>i.gensigset</i> determines the parameters of a spectral class model known as a Gaussian mixture distribution. The parameters are estimated using multispectral image data and a training map which labels the class of a subset of the image pixels. The mixture class parameters are stored as a class signature which can be used for subsequent segmentation (i.e., classification) of the multispectral image.</p>
<p>The Gaussian mixture class is a useful model because it can be used to describe the behavior of an information class which contains pixels with a variety of distinct spectral characteristics. For example, forest, grasslands or urban areas are examples of information classes that a user may wish to separate in an image. However, each of these information classes may contain subclasses each with its own distinctive spectral characteristic. For example, a forest may contain a variety of different tree species each with its own spectral behavior.</p>
<p>The objective of mixture classes is to improve segmentation performance by modeling each information class as a probabilistic mixture with a variety of subclasses. The mixture class model also removes the need to perform an initial unsupervised segmentation for the purposes of identifying these subclasses. However, if misclassified samples are used in the training process, these erroneous samples may be grouped as a separate undesired subclass. Therefore, care should be taken to provided accurate training data.</p>
<p>This clustering algorithm estimates both the number of distinct subclasses in each class, and the spectral mean and covariance for each subclass. The number of subclasses is estimated using Rissanen’s minimum description length (MDL) criteria [1]. This criteria attempts to determine the number of subclasses which &quot;best&quot; describe the data. The approximate maximum likelihood estimates of the mean and covariance of the subclasses are computed using the expectation maximization (EM) algorithm [2,3].</p> <h2>WARNINGS</h2>
<p>If warnings like this occur, reducing the remaining classes to 0: <br/>
</p>
<pre>...
WARNING: Removed a singular subsignature number 1 (4 remain)
WARNING: Removed a singular subsignature number 1 (3 remain)
WARNING: Removed a singular subsignature number 1 (2 remain)
WARNING: Removed a singular subsignature number 1 (1 remain)
WARNING: Unreliable clustering. Try a smaller initial number of clusters
WARNING: Removed a singular subsignature number 1 (-1 remain)
WARNING: Unreliable clustering. Try a smaller initial number of clusters
Number of subclasses is 0
</pre>
<p>then the user should check for:</p> <ul> <li>the range of the input data should be between 0 and 100 or 255 but not between 0.0 and 1.0 (<i>r.info</i> and <i>r.univar</i> show the range)</li> <li>the training areas need to contain a sufficient amount of pixels</li>
</ul> <h2>REFERENCES</h2> <ul> <li>J. Rissanen, &quot;A Universal Prior for Integers and Estimation by Minimum Description Length,&quot; <i>Annals of Statistics,</i> vol. 11, no. 2, pp. 417-431, 1983.</li> <li>A. Dempster, N. Laird and D. Rubin, &quot;Maximum Likelihood from Incomplete Data via the EM Algorithm,&quot; <i>J. Roy. Statist. Soc. B,</i> vol. 39, no. 1, pp. 1-38, 1977.</li> <li>E. Redner and H. Walker, &quot;Mixture Densities, Maximum Likelihood and the EM Algorithm,&quot; <i>SIAM Review,</i> vol. 26, no. 2, April 1984.</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.support,</i> <i>i.group,</i> <i>i.smap,</i> <i>r.info,</i> <i>r.univar,</i> <i>wxGUI vector digitizer</i> <i></i></p> <h2>AUTHORS</h2>
<p>Charles Bouman, School of Electrical Engineering, Purdue University <br/> Michael Shapiro, U.S.Army Construction Engineering Research Laboratory <br/> Semantic label support: Maris Nartiss, University of Latvia</p> <h2>SOURCE CODE</h2>
<p>Available at: i.gensigset source code (history)</p>
<p>Latest change: Monday Feb 09 18:47:00 2026 in commit: 8cec756bc3c21c1086ba7c09dfda94b6a0e82f04</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
