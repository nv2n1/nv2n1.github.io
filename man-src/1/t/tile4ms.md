---
title: "tile4ms(1)"
name: "tile4ms"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tile4ms/"
description: "tile4ms – create a tile index Shape data set for use with MapServer's TILEINDEX feature"
---

<p>tile4ms – create a tile index Shape data set for use with MapServer's TILEINDEX feature</p> <h2>SYNOPSIS</h2>
<pre><code>tile4ms
[ metafile tilefile [-tile-path-only] | -h]</code></pre><h2>DESCRIPTION</h2>
<p><b>tile4ms</b> creates a tile index Shape data set for use with MapServer's TILEINDEX feature. The program creates a Shape data set of rectangles from extents of all the Shape data sets listed in <i>metafile</i> (one Shape data set name per line) and the associated DBF with the filename for each shape tile in a column called LOCATION as required by mapserv.</p>
<p><i>Note:</i> Similar functionality can be found in the GDAL commandline utilities ogrtindex ⟨http://www.gdal.org/ogrtindex.html⟩ (for vectors) and gdaltindex ⟨http://www.gdal.org/gdaltindex.html⟩ (for rasters).</p>
<p><b>tile4ms</b> creates a Shape data set containing the MBR (minimum bounding rectangle) of all shapes in the files provided, which can then be used in the LAYER object's TILEINDEX parameter of the mapfile. The new filed created with this command is used by MapServer to only load the files associated with that extent (or tile).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>metafile</i></dt> 
<dd>INPUT file containing list of shapefile names. (complete paths 255 chars max, no extension)</dd> 
<dt><i>tilefile</i></dt> 
<dd>OUTPUT shape file of extent rectangles and names of tiles in <i>tilefile</i>.dbf</dd> 
<dt><b>-tile-path-only</b></dt> 
<dd>Optional flag. If specified then only the path to the shape files will be stored in the LOCATION field instead of storing the full filename.</dd> 
<dt><b>-h</b></dt> 
<dd>Display usage information</dd>
</dl> <h2>EXAMPLE</h2>
<p><b>Short Example</b></p>
<p>Create tileindex.shp for all tiles under the /path/to/data directory:</p>

<pre>       cd /path/to/data
       find . -name &quot;/*.shp&quot; -print &gt; metafile.txt
       tile4ms metafile.txt tileindex
      </pre>
<p><b>Long Example</b></p>
<p>This example uses TIGER Census data, where the data contains files divided up by county (in fact there are over 3200 counties, a very large dataset indeed). In this example we will show how to display all lakes for the state of Minnesota. (note that here we have already converted the TIGER data into Shape format, but you could keep the data in TIGER format and use the ogrtindex utility instead) The TIGER Census data for Minnesota is made up of 87 different counties, each containing its own lakes file ('wp.shp').</p>
<dl> 
<dt>1.</dt> 
<dd>We need to create the 'meta-file' for the tile4ms command. This is a text file of the paths to all 'wp.shp' files for the MN state. To create this file we can use a few simple commands:  <pre>   find -name *wp.shp -print &gt; wp_list.txt
          </pre> <p>The newly created file might look like the following (after removing the full path):</p>  <pre>   001\wp.shp
   003\wp.shp
   005\wp.shp
   007\wp.shp
   009\wp.shp
   011\wp.shp
   013\wp.shp
   015\wp.shp
   017\wp.shp
   019\wp.shp
   ...
            </pre> </dd> 
<dt>2.</dt> 
<dd>Execute the tile4ms command with the newly created meta-file to create the index file:  <pre>   tile4ms wp_list.txt index
     Processed 87 of 87 files
            </pre> </dd> 
<dt>3.</dt> 
<dd>A new file named 'index.shp' is created. This is the index file with the MBRs of all 'wp.shp' files for the entire state, as shown in Figure 1. The attribute table of this file contains a field named 'LOCATION', that contains the path to each 'wp.shp file', as shown in Figure 2. <p><b>Figure 1: Index file created by tile4ms utility</b> <br/> ⟨http://mapserver.org/_images/tile4ms-view.png⟩</p> <p><b>Figure 2: Attributes of index file created by tile4ms utility</b> <br/> ⟨http://mapserver.org/_images/tile4ms-attributes.png⟩</p> </dd> 
<dt>4.</dt> 
<dd>The final step is to use this in your mapfile.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>LAYER object's TILEINDEX - must point to the location of the index file</dd> 
<dt>•</dt> 
<dd>LAYER object's TILEITEM - specify the name of the field in the index file containing the paths (default is 'location')</dd> 
<dt>•</dt> 
<dd>do not need to use the LAYER's DATA parameter</dd>
</dl> 
<p>For example:</p>
<pre>   LAYER
     NAME 'mn-lakes'
     STATUS ON
     TILEINDEX &quot;index&quot;
     TILEITEM &quot;location&quot;
     TYPE POLYGON
     CLASS
       NAME &quot;mn-lakes&quot;
       STYLE
         COLOR 0 0 255
       END
     END
   END
                </pre> <p>When you view the layer in a MapServer application, you will notice that when you are zoomed into a small area of the state only those lakes layers are loaded, which speeds up the application.</p> <h2>SEE ALSO</h2>
<p><b>map2img</b>(1), <b>shptree</b>(1), <b>shptreetst</b>(1), <b>shptreevis</b>(1), <b>sortshp</b>(1)</p>
