---
title: "i.cluster(1)"
name: "i-cluster"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-cluster/"
description: "i.cluster – Generates spectral signatures for land cover types in an image using a clustering algorithm. The resulting signature file is used as input for i.maxlik, to generate an unsupervised image classification."
---

<p><i></i><b>i.cluster</b> - Generates spectral signatures for land cover types in an image using a clustering algorithm. <br/> The resulting signature file is used as input for i.maxlik, to generate an unsupervised image classification.</p> <h2>KEYWORDS</h2>
<p>imagery, classification, signatures</p> <h2>SYNOPSIS</h2>
<p>i.cluster i.cluster --help i.cluster group=name subgroup=name signaturefile=name classes=integer [seed=name] [sample=rows,cols] [iterations=integer] [convergence=float] [separation=float] [min_size=integer] [reportfile=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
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
<dt><b>group</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input imagery group</dd> 
<dt><b>subgroup</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input imagery subgroup</dd> 
<dt><b>signaturefile</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output file containing result signatures</dd> 
<dt><b>classes</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Initial number of classes <br/> Options: <i>1-255</i></dd> 
<dt><b>seed</b>=<i>name</i></dt> 
<dd>Name of file containing initial signatures</dd> 
<dt><b>sample</b>=<i>rows,cols</i></dt> 
<dd>Number of rows and columns over which a sample pixel is taken</dd> 
<dt><b>iterations</b>=<i>integer</i></dt> 
<dd>Maximum number of iterations <br/> Default: <i>30</i></dd> 
<dt><b>convergence</b>=<i>float</i></dt> 
<dd>Percent convergence <br/> Options: <i>0-100</i> <br/> Default: <i>98.0</i></dd> 
<dt><b>separation</b>=<i>float</i></dt> 
<dd>Cluster separation <br/> Default: <i>0.0</i></dd> 
<dt><b>min_size</b>=<i>integer</i></dt> 
<dd>Minimum number of pixels in a class <br/> Default: <i>17</i></dd> 
<dt><b>reportfile</b>=<i>name</i></dt> 
<dd>Name for output file containing final report</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.cluster</i> performs the first pass in the two-pass unsupervised classification of imagery, while the GRASS module <i></i> <i>i.maxlik</i> executes the second pass. Both commands must be run to complete the unsupervised classification.</p>
<p><i>i.cluster</i> is a clustering algorithm (a modification of the <i>k</i>-means clustering algorithm) that reads through the (raster) imagery data and builds pixel clusters based on the spectral reflectances of the pixels (see Figure). The pixel clusters are imagery categories that can be related to land cover types on the ground. The spectral distributions of the clusters (e.g., land cover spectral signatures) are influenced by six parameters set by the user. A relevant parameter set by the user is the initial number of clusters to be discriminated.</p>

<table> <tr> <td><i>Fig.: Land use/land cover clustering of LANDSAT scene (simplified)</i></td> </tr>
</table>
<p><i>i.cluster</i> starts by generating spectral signatures for this number of clusters and &quot;attempts&quot; to end up with this number of clusters during the clustering process. The resulting number of clusters and their spectral distributions, however, are also influenced by the range of the spectral values (category values) in the image files and the other parameters set by the user. These parameters are: the minimum cluster size, minimum cluster separation, the percent convergence, the maximum number of iterations, and the row and column sampling intervals.</p>
<p>The cluster spectral signatures that result are composed of cluster means and covariance matrices. These cluster means and covariance matrices are used in the second pass (<i>i.maxlik</i>) to classify the image. The clusters or spectral classes result can be related to land cover types on the ground. The user has to specify the name of group file, the name of subgroup file, the name of a file to contain result signatures, the initial number of clusters to be discriminated, and optionally other parameters (see below) where the <i>group</i> should contain the imagery files that the user wishes to classify. The <i>subgroup</i> is a subset of this group. The user must create a group and subgroup by running the GRASS program <i>i.group</i> before running <i>i.cluster</i>. The subgroup should contain only the imagery band files that the user wishes to classify. Note that this subgroup must contain more than one band file. The purpose of the group and subgroup is to collect map layers for classification or analysis. The <i>signaturefile</i> is the file to contain result signatures which can be used as input for <i>i.maxlik</i>. The classes value is the initial number of clusters to be discriminated; any parameter values left unspecified are set to their default values.</p>
<p>For all raster maps used to generate signature file it is recommended to have semantic label set. Use <i>r.support</i> to set semantc labels of each member of the imagery group. Signatures generated for one scene are suitable for classification of other scenes as long as they consist of same raster bands (semantic labels match). If semantic labels are not set, it will be possible to use obtained signature file to classify only the same imagery group used for generating signatures.</p> <h3>Parameters:</h3>
<dl> 
<dt><b>group=</b><i>name</i> </dt> 
<dd>The name of the group file which contains the imagery files that the user wishes to classify.</dd> 
<dt><b>subgroup=</b><i>name</i> </dt> 
<dd>The name of the subset of the group specified in group option, which must contain only imagery band files and more than one band file. The user must create a group and a subgroup by running the GRASS program <i>i.group</i> before running <i>i.cluster</i>.</dd> 
<dt><b>signaturefile=</b><i>name</i> </dt> 
<dd>The name assigned to output signature file which contains signatures of classes and can be used as the input file for the GRASS program <i>i.maxlik</i> for an unsupervised classification.</dd> 
<dt><b>classes=</b><i>value</i> </dt> 
<dd>The number of clusters that will initially be identified in the clustering process before the iterations begin.</dd> 
<dt><b>seed=</b><i>name</i> </dt> 
<dd>The name of a seed signature file is optional. The seed signatures are signatures that contain cluster means and covariance matrices which were calculated prior to the current run of <i>i.cluster</i>. They may be acquired from a previously run of <i>i.cluster</i> or from a supervised classification signature training site section (e.g., using the signature file output by <i>g.gui.iclass</i>). The purpose of seed signatures is to optimize the cluster decision boundaries (means) for the number of clusters specified.</dd> 
<dt><b>sample=</b><i>rows,cols</i> </dt> 
<dd>These numbers are optional with default values based on the size of the data set such that the total pixels to be processed is approximately 10,000 (consider round up). The smaller these numbers, the larger the sample size used to generate the signatures for the classes defined.</dd> 
<dt><b>iterations=</b><i>value</i> </dt> 
<dd>This parameter determines the maximum number of iterations which is greater than the number of iterations predicted to achieve the optimum percent convergence. The default value is 30. If the number of iterations reaches the maximum designated by the user; the user may want to rerun <i>i.cluster</i> with a higher number of iterations (see <i>reportfile</i>). <br/> Default: 30</dd> 
<dt><b>convergence=</b><i>value</i> </dt> 
<dd>A high percent convergence is the point at which cluster means become stable during the iteration process. The default value is 98.0 percent. When clusters are being created, their means constantly change as pixels are assigned to them and the means are recalculated to include the new pixel. After all clusters have been created, <i>i.cluster</i> begins iterations that change cluster means by maximizing the distances between them. As these means shift, a higher and higher convergence is approached. Because means will never become totally static, a percent convergence and a maximum number of iterations are supplied to stop the iterative process. The percent convergence should be reached before the maximum number of iterations. If the maximum number of iterations is reached, it is probable that the desired percent convergence was not reached. The number of iterations is reported in the cluster statistics in the report file (see <i>reportfile</i>). <br/> Default: 98.0</dd> 
<dt><b>separation=</b><i>value</i> </dt> 
<dd>This is the minimum separation below which clusters will be merged in the iteration process. The default value is 0.0. This is an image-specific number (a &quot;magic&quot; number) that depends on the image data being classified and the number of final clusters that are acceptable. Its determination requires experimentation. Note that as the minimum class (or cluster) separation is increased, the maximum number of iterations should also be increased to achieve this separation with a high percentage of convergence (see <i>convergence</i>). <br/> Default: 0.0</dd> 
<dt><b>min_size=</b><i>value</i> </dt> 
<dd>This is the minimum number of pixels that will be used to define a cluster, and is therefore the minimum number of pixels for which means and covariance matrices will be calculated. <br/> Default: 17</dd> 
<dt><b>reportfile=</b><i>name</i> </dt> 
<dd>The reportfile is an optional parameter which contains the result, i.e., the statistics for each cluster. Also included are the resulting percent convergence for the clusters, the number of iterations that was required to achieve the convergence, and the separability matrix.</dd>
</dl> <h2>NOTES</h2> <h3>Sampling method</h3>
<p><i>i.cluster</i> does not cluster all pixels, but only a sample (see parameter <b>sample</b>). The result of that clustering is not that all pixels are assigned to a given cluster; essentially, only signatures which are representative of a given cluster are generated. When running <i>i.cluster</i> on the same data asking for the same number of classes, but with different sample sizes, likely slightly different signatures for each cluster are obtained at each run.</p> <h3>Algorithm used for i.cluster</h3>
<p>The algorithm uses input parameters set by the user on the initial number of clusters, the minimum distance between clusters, and the correspondence between iterations which is desired, and minimum size for each cluster. It also asks if all pixels to be clustered, or every &quot;x&quot;th row and &quot;y&quot;th column (sampling), the correspondence between iterations desired, and the maximum number of iterations to be carried out.</p>
<p>In the 1st pass, initial cluster means for each band are defined by giving the first cluster a value equal to the band mean minus its standard deviation, and the last cluster a value equal to the band mean plus its standard deviation, with all other cluster means distributed equally spaced in between these. Each pixel is then assigned to the class which it is closest to, distance being measured as Euclidean distance. All clusters less than the user-specified minimum distance are then merged. If a cluster has less than the user-specified minimum number of pixels, all those pixels are again reassigned to the next nearest cluster. New cluster means are calculated for each band as the average of raster pixel values in that band for all pixels present in that cluster.</p>
<p>In the 2nd pass, pixels are then again reassigned to clusters based on new cluster means. The cluster means are then again recalculated. This process is repeated until the correspondence between iterations reaches a user-specified level, or till the maximum number of iterations specified is over, whichever comes first.</p> <h2>EXAMPLE</h2>
<p>Preparing the statistics for unsupervised classification of a LANDSAT scene within North Carolina project: <br/>
</p>
<pre># Set computational region to match the scene
g.region raster=lsat7_2002_10 -p
# store VIZ, NIR, MIR into group/subgroup (leaving out TIR)
i.group group=lsat7_2002 subgroup=res_30m \
  input=lsat7_2002_10,lsat7_2002_20,lsat7_2002_30,lsat7_2002_40,lsat7_2002_50,lsat7_2002_70
# generate signature file and report
i.cluster group=lsat7_2002 subgroup=res_30m \
  signaturefile=cluster_lsat2002 \
  classes=10 reportfile=rep_clust_lsat2002.txt
</pre>
<p>To complete the unsupervised classification, <i>i.maxlik</i> is subsequently used. See example in its manual page.</p>
<p>The signature file obtained in the example above will allow to classify the current imagery group only (lsat7_2002). If the user would like to re-use the signature file for the classification of different imagery group(s), they can set semantic labels for each group member beforehand, i.e., before generating the signature files. Semantic labels are set by means of <i>r.support</i> as shown below: <br/>
</p>
<pre># Define semantic labels for all LANDSAT bands
r.support map=lsat7_2002_10 semantic_label=TM7_1
r.support map=lsat7_2002_20 semantic_label=TM7_2
r.support map=lsat7_2002_30 semantic_label=TM7_3
r.support map=lsat7_2002_40 semantic_label=TM7_4
r.support map=lsat7_2002_50 semantic_label=TM7_5
r.support map=lsat7_2002_61 semantic_label=TM7_61
r.support map=lsat7_2002_62 semantic_label=TM7_62
r.support map=lsat7_2002_70 semantic_label=TM7_7
r.support map=lsat7_2002_80 semantic_label=TM7_8
</pre> <h2>SEE ALSO</h2> <ul> <li>Image classification wiki page</li> <li>Historical reference also the GRASS GIS 4 Image Processing manual (PDF)</li> <li>Wikipedia article on <i>k</i>-means clustering (note that <i>i.cluster</i> uses a modification of the <i>k</i>-means clustering algorithm)</li>
</ul> <p><i></i> <i>r.support,</i> <i>g.gui.iclass,</i> <i>i.group,</i> <i>i.gensig,</i> <i>i.maxlik,</i> <i>i.segment,</i> <i>i.smap,</i> <i>r.kappa</i> <i></i></p> <h2>AUTHORS</h2>
<p>Michael Shapiro, U.S. Army Construction Engineering Research Laboratory <br/> Tao Wen, University of Illinois at Urbana-Champaign, Illinois <br/> Semantic label support: Maris Nartiss, University of Latvia</p> <h2>SOURCE CODE</h2>
<p>Available at: i.cluster source code (history)</p>
<p>Latest change: Thursday Nov 06 22:27:54 2025 in commit: 298b38614712934179355ea767403d6bfea8f5f9</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
