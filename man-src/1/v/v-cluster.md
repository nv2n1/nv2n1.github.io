---
title: "v.cluster(1)"
name: "v-cluster"
section: "1"
letter: "v"
url: "/docs/linux/man/1-v-cluster/"
description: "v.cluster – Performs cluster identification."
---

<p><i></i><b>v.cluster</b> - Performs cluster identification.</p> <h2>KEYWORDS</h2>
<p>vector, point cloud, cluster, clump, level1</p> <h2>SYNOPSIS</h2>
<p>v.cluster v.cluster --help v.cluster [-2bt] input=name output=name [layer=string] [distance=float] [min=integer] [method=string] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-2</b></dt> 
<dd>Force 2D clustering</dd> 
<dt><b>-b</b></dt> 
<dd>Do not build topology <br/> Advantageous when handling a large number of points</dd> 
<dt><b>-t</b></dt> 
<dd>Do not create attribute table</dd> 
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
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input vector map <br/> Or data source for direct OGR access</dd> 
<dt><b>output</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name for output vector map</dd> 
<dt><b>layer</b>=<i>string</i></dt> 
<dd>Layer number or name for cluster ids <br/> Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. <br/> Default: <i>2</i></dd> 
<dt><b>distance</b>=<i>float</i></dt> 
<dd>Maximum distance to neighbors</dd> 
<dt><b>min</b>=<i>integer</i></dt> 
<dd>Minimum number of points to create a cluster</dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Clustering method <br/> Options: <i>dbscan, dbscan2, density, optics, optics2</i> <br/> Default: <i>dbscan</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>v.cluster</i> partitions a point cloud into clusters or clumps.</p>
<p>If the minimum number of points is not specified with the <b>min</b> option, the minimum number of points to constitute a cluster is <i>number of dimensions + 1</i>, i.e. 3 for 2D points and 4 for 3D points.</p>
<p>If the maximum distance is not specified with the <b>distance</b> option, the maximum distance is estimated from the observed distances to the neighbors using the upper 99% confidence interval.</p>
<p><i>v.cluster</i> supports different methods for clustering. The recommended methods are <b>method=dbscan</b> if all clusters should have a density (maximum distance between points) not larger than <b>distance</b> or <b>method=density</b> if clusters should be created separately for each observed density (distance to the farthest neighbor).</p> <h3>Clustering methods</h3> <h3>dbscan method</h3>
<p>The Density-Based Spatial Clustering of Applications with Noise is a commonly used clustering algorithm. A new cluster is started for a point with at least <i>min</i> - 1 neighbors within the maximum distance. These neighbors are added to the cluster. The cluster is then expanded as long as at least <i>min</i> - 1 neighbors are within the maximum distance for each point already in the cluster.</p> <h3>dbscan2 method</h3>
<p>Similar to <i>dbscan</i>, but here it is sufficient if the resultant cluster consists of at least <b>min</b> points, even if no point in the cluster has at least <i>min - 1</i> neighbors within <b>distance</b>.</p> <h3>density method</h3>
<p>This method creates clusters according to their point density. The maximum distance is not used. Instead, the points are sorted ascending by the distance to their farthest neighbor (core distance), inspecting <i>min - 1</i> neighbors. The densest cluster is created first, using as threshold the core distance of the seed point. The cluster is expanded as for DBSCAN, with the difference that each cluster has its own maximum distance. This method can identify clusters with different densities and can create nested clusters.</p> <h3>optics method</h3>
<p>This method is Ordering Points to Identify the Clustering Structure. It is controlled by the number of neighbor points (option <i>min</i> - 1). The core distance of a point is the distance to the farthest neighbor. The reachability of a point <i>q</i> is its distance from a point <i>p</i> (original optics: max(core-distance(p), distance(p, q))). The aim of the <i>optics</i> method is to reduce the reachability of each point. Each unprocessed point is the seed for a new cluster. Its neighbors are added to a queue sorted by smallest reachability if their reachability can be reduced. The points in the queue are processed and their unprocessed neighbors are added to a queue sorted by smallest reachability if their reachability can be reduced.</p>
<p>The <i>optics</i> method does not create clusters itself, but produces an ordered list of the points together with their reachability. The output list is ordered according to the order of processing: the first point processed is the first in the list, the last point processed is the last in the list. Clusters can be extracted from this list by identifying valleys in the points’ reachability, e.g. by using a threshold value. If a maximum distance is specified, this is used to identify clusters, otherwise each separated network will constitute a cluster.</p>
<p>The OPTICS algorithm uses each yet unprocessed point to start a new cluster. The order of the input points is arbitrary and can thus influence the resultant clusters.</p> <h3>optics2 method</h3>
<p><b>EXPERIMENTAL</b> This method is similar to OPTICS, minimizing the reachability of each point. Points are reconnected if their reachability can be reduced. Contrary to OPTICS, a cluster’s seed is not fixed but changed if possible. Each point is connected to another point until the core of the cluster (seed point) is reached. Effectively, the initial seed is updated in the process. Thus separated networks of points are created, with each network representing a cluster. The maximum distance is not used.</p> <h2>NOTES</h2>
<p>By default, cluster IDs are stored as category values of the points in layer 2.</p> <h2>EXAMPLE</h2>
<p>Analysis of random points for areas in areas of the vector <i>urbanarea</i> (North Carolina sample dataset).</p>
<p>First generate 1000 random points within the areas the vector urbanarea and within the subregion, then do clustering and visualize the result: <br/>
</p>
<pre># pick a subregion of the vector urbanarea
g.region -p n=272950 s=188330 w=574720 e=703090 res=10
# create random points in areas
v.random output=random_points npoints=1000 restrict=urbanarea
# identify clusters
v.cluster input=random_points output=clusters_optics method=optics
# set random vector color table for the clusters
v.colors map=clusters_optics layer=2 use=cat color=random
# display in command line
d.mon wx0
# note the second layer and transparent (none) color of the circle border
d.vect map=clusters_optics layer=2 icon=basic/point size=10 color=none
</pre>
<p><i></i> <i>Figure: Four different methods with default settings applied to</i> <i>1000 random points generated in the same way as in the example.</i> <i></i> Generate random points for analysis (100 points per area), use different method for clustering and visualize using color stored the attribute table. <br/>
</p>
<pre># pick a subregion of the vector urbanarea
g.region -p n=272950 s=188330 w=574720 e=703090 res=10
# create clustered points
v.random output=rand_clust npoints=100 restrict=urbanarea -a
# identify clusters
v.cluster in=rand_clust out=rand_clusters method=dbscan
# create colors for clusters
v.db.addtable map=rand_clusters layer=2 columns=&quot;cat integer,grassrgb varchar(11)&quot;
v.colors map=rand_clusters layer=2 use=cat color=random rgb_column=grassrgb
# display with your preferred method
# remember to use the second layer and RGB column
# for example use
d.vect map=rand_clusters layer=2 color=none rgb_column=grassrgb icon=basic/circle
</pre> <h2>SEE ALSO</h2>
<p><i></i> <i>r.clump,</i> <i>v.hull,</i> <i>v.distance</i> <i></i></p> <h2>AUTHOR</h2>
<p>Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: v.cluster source code (history)</p>
<p>Latest change: Wednesday May 07 13:01:38 2025 in commit: f20dbc611e2caa7b8ef368c71d9f0452fe5940eb</p>
<p>Main index | Vector index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
