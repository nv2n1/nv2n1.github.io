---
title: "mDAG(1)"
name: "mdag"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdag/"
description: "mDAG – Create a Directed Acyclic Graph (DAG) for Pegasus"
---

<p>mDAG – Create a Directed Acyclic Graph (DAG) for Pegasus</p>
 <h2>SYNOPSIS</h2>
<p>mDAG survey band objstr width height cdelt workdir workurlbase [urlbase]</p><p>mDAG -h survey band hdrfile workdir workurlbase [urlbase]</p><h2>DESCRIPTION</h2>
<p>mDAG creates an XML-based Directed Acyclic Graph (DAG) that specifies &quot;jobs&quot; or Montage modules to be run to produce a mosaic, &quot;files&quot; to be consumed or generated during processing (input, intermediate, and output files), and &quot;dependencies&quot; between jobs and files that imply an order in which jobs should be run. In this &quot;abstract graph&quot;, logical names are assigned to jobs and files. The abstract graph is intended to be an input to a job scheduler, such as Pegasus in the Chimera Virtual Data System.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd> <p>Output mosaic is based on a header file rather than explicit object name (for location), sizes and scale.</p>   </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt>survey</dt> 
<dd> <p>mDAG has custom code for dealing with surveys (<i>e.g.</i> DSS) where we know we have to use the slower mProject module rather than mProjectPP.</p>  </dd> 
<dt>band</dt> 
<dd> <p>mDAG also has custom code for the 2MASS survey where Montage scales the data to a project-specified magnitude zero point by band (J,H,K).</p>  </dd> 
<dt>objstr</dt> 
<dd> <p>Object name, resolved through NED/SIMBAD for sky location.</p>  </dd> 
<dt>width/height</dt> 
<dd> <p>Size of the image in degrees.</p>  </dd> 
<dt>cdelt</dt> 
<dd> <p>Pixel scale in degrees.</p>  </dd> 
<dt>hdrfile</dt> 
<dd> <p>Instead of objstr, width, height, and cdelt the user an provide a pre-built FITS header.</p>  </dd> 
<dt>workdir</dt> 
<dd> <p>There are a collection of files the processing will need ane which mDAG creates. The user needs to create a location for this and give it to mDAG.</p>  </dd> 
<dt>workurlbase</dt> 
<dd> <p>While working, some files in the workspace are accessed via URL. Again, this needs to be set up by the user beforehand.</p>  </dd> 
<dt>urlbase</dt> 
<dd> <p>Optionally, results can be made URL-accessible if this parameter is given.</p>   </dd>
</dl> <h2>RESULT</h2>
<p>If successful, the workspace will be populated with severeal tables and with the &quot;dag.xml&quot; file to be given to the workflow manager.</p>

 <h2>MESSAGES</h2>
<dl> 
<dt>ERROR</dt> 
<dd>Error opening debug file</dd> 
<dt>ERROR</dt> 
<dd>Error opening header template file</dd> 
<dt>ERROR</dt> 
<dd>Error opening big header template file</dd> 
<dt>ERROR</dt> 
<dd>Error opening image list</dd> 
<dt>ERROR</dt> 
<dd>Error opening working file list for write</dd> 
<dt>ERROR</dt> 
<dd>Error opening working file list for read</dd> 
<dt>ERROR</dt> 
<dd>Error opening parent list</dd> 
<dt>ERROR</dt> 
<dd>Error opening sorted parent list</dd> 
<dt>ERROR</dt> 
<dd>Bad template: <i>file</i></dd> 
<dt>ERROR</dt> 
<dd>Output wcsinit() failed.</dd> 
<dt>ERROR</dt> 
<dd><i>general error message</i></dd> 
<dt>ERROR</dt> 
<dd>No return message from object lookup.</dd> 
<dt>ERROR</dt> 
<dd>Invalid location specification or object name.</dd> 
<dt>ERROR</dt> 
<dd>Can't find RA in lookup return.</dd> 
<dt>ERROR</dt> 
<dd>Can't find Dec in lookup return.</dd> 
<dt>ERROR</dt> 
<dd>Couldn't find host <i>hostname</i></dd> 
<dt>ERROR</dt> 
<dd>Couldn't create socket()</dd> 
<dt>ERROR, msg=</dt> 
<dd><i>hostname</i>: connect failed.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>mDAG 2mass j m51 0.5 0.5 0.00277778 m51work http://montage-web.ipac.caltech.edu/workspace/m51</dt> 
<dd>[struct stat=&quot;OK&quot;, id=&quot;20150904_095958_21631&quot;]  </dd>
</dl> <h2>BUGS</h2>
<p>The drizzle algorithm has been implemented but has not been tested in this release.</p>
<p>If a header template contains carriage returns (i.e., created/modified on a Windows machine), the cfitsio library will be unable to read it properly, resulting in the error: [struct stat=&quot;ERROR&quot;, status=207, msg=&quot;illegal character in keyword&quot;]</p>
<p>It is best for the background correction algorithms if the area described in the header template completely encloses all of the input images in their entirety. If parts of input images are &quot;chopped off&quot; by the header template, the background correction will be affected. We recommend you use an expanded header for the reprojection and background modeling steps, returning to the originally desired header size for the final coaddition. The default background matching assumes that there are no non-linear background variations in the individual images (and therefore in the overlap differences). If there is any uncertainty in this regard, it is safer to turn on the &quot;level only&quot; background matching (the &quot;-l&quot; flag in mBgModel.</p>
 <h2>COPYRIGHT</h2>
<p>2001-2015 California Institute of Technology, Pasadena, California</p>
<p>If your research uses Montage, please include the following acknowledgement: &quot;This research made use of Montage. It is funded by the National Science Foundation under Grant Number ACI-1440620, and was previously funded by the National Aeronautics and Space Administration's Earth Science Technology Office, Computation Technologies Project, under Cooperative Agreement Number NCC5-626 between NASA and the California Institute of Technology.&quot;</p>
<p>The Montage distribution includes an adaptation of the MOPEX algorithm developed at the Spitzer Science Center.</p>
