---
title: "i.segment(1)"
name: "i-segment"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-segment/"
description: "i.segment – Identifies segments (objects) from imagery data."
---

<p><i></i><b>i.segment</b> - Identifies segments (objects) from imagery data.</p> <h2>KEYWORDS</h2>
<p>imagery, segmentation, classification, object recognition</p> <h2>SYNOPSIS</h2>
<p>i.segment i.segment --help i.segment [-dwap] group=name[,name,...] output=name [band_suffix=name] threshold=float [radius=float] [hr=float] [method=string] [similarity=string] [minsize=integer] [memory=memory in MB] [iterations=integer] [seeds=name] [bounds=name] [goodness=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-d</b></dt> 
<dd>Use 8 neighbors (3x3 neighborhood) instead of the default 4 neighbors for each pixel</dd> 
<dt><b>-w</b></dt> 
<dd>Weighted input, do not perform the default scaling of input raster maps</dd> 
<dt><b>-a</b></dt> 
<dd>Use adaptive bandwidth for mean shift <br/> Range (spectral) bandwidth is adapted for each moving window</dd> 
<dt><b>-p</b></dt> 
<dd>Use progressive bandwidth for mean shift <br/> Spatial bandwidth is increased, range (spectral) bandwidth is decreased in each iteration</dd> 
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
<dt><b>group</b>=<i>name[,</i><i>name</i>,...] <b>[required]</b></dt> 
<dd>Name of input imagery group or raster maps</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output raster map</dd> 
<dt><b>band_suffix</b>=<i>name</i></dt> 
<dd>Suffix for output bands with modified band values <br/> Name for output raster map</dd> 
<dt><b>threshold</b>=<i>float</i> <b>[required]</b></dt> 
<dd>Difference threshold between 0 and 1 <br/> Threshold = 0 merges only identical segments; threshold = 1 merges all</dd> 
<dt><b>radius</b>=<i>float</i></dt> 
<dd>Spatial radius in number of cells <br/> Must be &gt;= 1, only cells within spatial bandwidth are considered for mean shift <br/> Default: <i>1.5</i></dd> 
<dt><b>hr</b>=<i>float</i></dt> 
<dd>Range (spectral) bandwidth [0, 1] <br/> Only cells within range (spectral) bandwidth are considered for mean shift. Range bandwidth is used as conductance parameter for adaptive bandwidth</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Segmentation method <br/> Options: <i>region_growing, mean_shift</i> <br/> Default: <i>region_growing</i></dd> 
<dt><b>similarity</b>=<i>string</i></dt> 
<dd>Similarity calculation method <br/> Options: <i>euclidean, manhattan</i> <br/> Default: <i>euclidean</i></dd> 
<dt><b>minsize</b>=<i>integer</i></dt> 
<dd>Minimum number of cells in a segment <br/> The final step will merge small segments with their best neighbor <br/> Options: <i>1-100000</i> <br/> Default: <i>1</i></dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>iterations</b>=<i>integer</i></dt> 
<dd>Maximum number of iterations</dd> 
<dt><b>seeds</b>=<i>name</i></dt> 
<dd>Name for input raster map with starting seeds</dd> 
<dt><b>bounds</b>=<i>name</i></dt> 
<dd>Name of input bounding/constraining raster map <br/> Must be integer values, each area will be segmented independent of the others</dd> 
<dt><b>goodness</b>=<i>name</i></dt> 
<dd>Name for output goodness of fit estimate map</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.segment</i> identifies segments (objects) from imagery data.</p>
<p>Image segmentation or object recognition is the process of grouping similar pixels into unique segments, also referred to as objects. Boundary and region based algorithms are described in the literature, currently a region growing and merging algorithm is implemented. Each object found during the segmentation process is given a unique ID and is a collection of contiguous pixels meeting some criteria. Note the contrast with image classification where all pixels similar to each other are assigned to the same class and do not need to be contiguous. The image segmentation results can be useful on their own, or used as a preprocessing step for image classification. The segmentation preprocessing step can reduce noise and speed up the classification.</p> <h2>NOTES</h2> <h3>Region Growing and Merging</h3>
<p>This segmentation algorithm sequentially examines all current segments in the raster map. The similarity between the current segment and each of its neighbors is calculated according to the given distance formula. Segments will be merged if they meet a number of criteria, including:</p>
<dl> 
<dt><b>1</b></dt> 
<dd>The pair is mutually most similar to each other (the similarity distance will be smaller than to any other neighbor), and</dd> 
<dt><b>2</b></dt> 
<dd>The similarity must be lower than the input threshold. The process is repeated until no merges are made during a complete pass.</dd>
</dl> <h3>Similarity and Threshold</h3>
<p>The similarity between segments and unmerged objects is used to determine which objects are merged. Smaller distance values indicate a closer match, with a similarity score of zero for identical pixels.</p>
<p>During normal processing, merges are only allowed when the similarity between two segments is lower than the given threshold value. During the final pass, however, if a minimum segment size of 2 or larger is given with the <b>minsize</b> parameter, segments with a smaller pixel count will be merged with their most similar neighbor even if the similarity is greater than the threshold.</p>
<p>The <b>threshold</b> must be larger than 0.0 and smaller than 1.0. A threshold of 0 would allow only identical valued pixels to be merged, while a threshold of 1 would allow everything to be merged. The threshold is scaled to the data range of the entire input data, not the current computational region. This allows the application of the same threshold to different computational regions when working on the same dataset, ensuring that this threshold has the same meaning in all subregions.</p>
<p>Initial empirical tests indicate threshold values of 0.01 to 0.05 are reasonable values to start. It is recommended to start with a low value, e.g. 0.01, and then perform hierarchical segmentation by using the output of the last run as <b>seeds</b> for the next run.</p> <h3>Calculation Formulas</h3>
<p>Both Euclidean and Manhattan distances use the normal definition, considering each raster in the image group as a dimension. In future, the distance calculation will also take into account the shape characteristics of the segments. The normal distances are then multiplied by the input radiometric weight. Next an additional contribution is added: (1-radioweight) * {smoothness * smoothness weight + compactness * (1-smoothness weight)}, where compactness = Perimeter Length / sqrt( Area ) and smoothness = Perimeter Length / Bounding Box. The perimeter length is estimated as the number of pixel sides the segment has.</p> <h3>Seeds</h3>
<p>The seeds map can be used to provide either seed pixels (random or selected points from which to start the segmentation process) or seed segments. If the seeds are the results of a previous segmentation with lower threshold, hierarchical segmentation can be performed. The different approaches are automatically detected by the program: any pixels that have identical seed values and are contiguous will be assigned a unique segment ID.</p> <h3>Maximum number of segments</h3>
<p>The current limit with CELL storage used for segment IDs is 2 billion starting segment IDs. Segment IDs are assigned whenever a yet unprocessed pixel is merged with another segment. Integer overflow can happen for computational regions with more than 2 billion cells and very low threshold values, resulting in many segments. If integer overflow occurs during region growing, starting segments can be used (created by initial classification or other methods).</p> <h3>Goodness of Fit</h3>
<p>The <b>goodness</b> of fit for each pixel is calculated as 1 - distance of the pixel to the object it belongs to. The distance is calculated with the selected <b>similarity</b> method. A value of 1 means identical values, perfect fit, and a value of 0 means maximum possible distance, worst possible fit.</p> <h3>Mean shift</h3>
<p>Mean shift image segmentation consists of 2 steps: anisotrophic filtering and 2. clustering. For anisotrophic filtering new cell values are calculated from all pixels not farther than <b>radius</b> pixels away from the current pixel and with a spectral difference not larger than <b>hr</b>. That means that pixels that are too different from the current pixel are not considered in the calculation of new pixel values. <b>radius</b> and <b>hr</b> are the spatial and spectral (range) bandwidths for anisotrophic filtering. Cell values are iteratively recalculated (shifted to the segment’s mean) until the maximum number of iterations is reached or until the largest shift is smaller than <b>threshold</b>.</p>
<p>If input bands have been reprojected, they should not be reprojected with bilinear resampling because that method causes smooth transitions between objects. More appropriate methods are bicubic or lanczos resampling.</p> <h3>Boundary Constraints</h3>
<p>Boundary constraints limit the adjacency of pixels and segments. Each unique value present in the <b>bounds</b> raster are considered as a mask. Thus, no segments in the final segmented map will cross a boundary, even if their spectral data is very similar.</p> <h3>Minimum Segment Size</h3>
<p>To reduce the salt and pepper effect, a <b>minsize</b> greater than 1 will add one additional pass to the processing. During the final pass, the threshold is ignored for any segments smaller then the set size, thus forcing very small segments to merge with their most similar neighbor. A minimum segment size larger than 1 is recommended when using adaptive bandwidth selected with the <b>-a</b> flag.</p> <h2>EXAMPLES</h2> <h3>Segmentation of RGB orthophoto</h3>
<p>This example uses the ortho photograph included in the NC Sample Dataset. Set up an imagery group: <br/>
</p>
<pre>i.group group=ortho_group input=ortho_2001_t792_1m@PERMANENT
</pre>
<p>Set the region to a smaller test region (resolution taken from input ortho photograph). <br/>
</p>
<pre>g.region -p raster=ortho_2001_t792_1m n=220446 s=220075 e=639151 w=638592
</pre>
<p>Try out a low threshold and check the results. <br/>
</p>
<pre>i.segment group=ortho_group output=ortho_segs_l1 threshold=0.02
</pre>
<p>From a visual inspection, it seems this results in too many segments. Increasing the threshold, using the previous results as seeds, and setting a minimum size of 2: <br/>
</p>
<pre>i.segment group=ortho_group output=ortho_segs_l2 threshold=0.05 seeds=ortho_segs_l1 min=2
i.segment group=ortho_group output=ortho_segs_l3 threshold=0.1 seeds=ortho_segs_l2
i.segment group=ortho_group output=ortho_segs_l4 threshold=0.2 seeds=ortho_segs_l3
i.segment group=ortho_group output=ortho_segs_l5 threshold=0.3 seeds=ortho_segs_l4
</pre>
<p>The output ortho_segs_l4 with <b>threshold</b>=0.2 still has too many segments, but the output with <b>threshold</b>=0.3 has too few segments. A threshold value of 0.25 seems to be a good choice. There is also some noise in the image, lets next force all segments smaller than 10 pixels to be merged into their most similar neighbor (even if they are less similar than required by our threshold):</p>
<p>Set the region to match the entire map(s) in the group. <br/>
</p>
<pre>g.region -p raster=ortho_2001_t792_1m@PERMANENT
</pre>
<p>Run <i>i.segment</i> on the full map: <br/>
</p>
<pre>i.segment group=ortho_group output=ortho_segs_final threshold=0.25 min=10
</pre>
<p>Processing the entire ortho image with nearly 10 million pixels took about 450 times more then for the final run.</p> <h3>Segmentation of panchromatic channel</h3>
<p>This example uses the panchromatic channel of the Landsat7 scene included in the North Carolina sample dataset: <br/>
</p>
<pre># create group with single channel
i.group group=singleband input=lsat7_2002_80
# set computational region to Landsat7 PAN band
g.region raster=lsat7_2002_80 -p
# perform segmentation with minsize=5
i.segment group=singleband threshold=0.05 minsize=5 \
  output=lsat7_2002_80_segmented_min5 goodness=lsat7_2002_80_goodness_min5
# perform segmentation with minsize=100
i.segment group=singleband threshold=0.05 minsize=100
  output=lsat7_2002_80_segmented_min100 goodness=lsat7_2002_80_goodness_min100
</pre>
<p>Original panchromatic channel of the Landsat7 scene</p>
<p>Segmented panchromatic channel, minsize=5</p>
<p>Segmented panchromatic channel, minsize=100</p> <h2>TODO</h2> <h3>Functionality</h3> <ul> <li>Further testing of the shape characteristics (smoothness, compactness), if it looks good it should be added. (<b>in progress</b>)</li> <li>Malahanobis distance for the similarity calculation.</li>
</ul> <h3>Use of Segmentation Results</h3> <ul> <li>Providing updates to <i>i.maxlik</i> to ensure the segmentation output can be used as input for the existing classification functionality.</li> <li>Integration/workflow for <i>r.fuzzy</i> (Addon).</li>
</ul> <h3>Speed</h3> <dl> 
<dt>•</dt> 
<dd>See create_isegs.c</dd>
</dl> <h2>REFERENCES</h2>
<p>This project was first developed during GSoC 2012. Project documentation, Image Segmentation references, and other information is at the project wiki.</p>
<p>Information about classification in GRASS is at available on the wiki.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.segment.stats (addon),</i> <i>i.segment.uspo (addon),</i> <i>i.segment.hierarchical (addon)</i> <i>g.gui.iclass,</i> <i>i.group,</i> <i>i.maxlik,</i> <i>i.smap,</i> <i>r.kappa</i> <i></i></p> <h2>AUTHORS</h2>
<p>Eric Momsen - North Dakota State University <br/> Markus Metz (GSoC Mentor)</p> <h2>SOURCE CODE</h2>
<p>Available at: i.segment source code (history)</p>
<p>Latest change: Friday Apr 17 01:04:26 2026 in commit: 32a143358df26b2e518b03c7e0d79541e8d1e5b1</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
