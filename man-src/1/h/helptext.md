---
title: "helptext(1)"
name: "helptext"
section: "1"
letter: "h"
url: "/docs/linux/man/1-helptext/"
description: "helptext"
---

<h2>GRASS Quickstart</h2>
<p>When launching GRASS for the first time, you will open a <b>default project</b> &quot;world_latlog_wgs84&quot; where you can find a map layer called &quot;country_boundaries&quot; showing a world map in the WGS84 coordinate system. <br/>
</p>
<p>The main component of the Data tab is the <i>Data Catalog</i> which shows the GRASS hierarchical structure consisting of database , project and mapset .</p>
<dl> 
<dt> <b>GRASS database</b> (directory with projects)</dt> 
<dd>Running GRASS for the first time, a folder named &quot;grassdata&quot; is automatically created. Depending on your operating system, you can find it in your $HOME directory (*nix) or My Documents (MS Windows).</dd> 
<dt> <b>project</b> (previously called location)</dt> 
<dd>A project is defined by its coordinate reference system (CRS). In the case of the default project, it is a geographic coordinate reference system WGS84 (EPSG:4326). If you have data in another CRS than WGS84, you should create a new project corresponding to your system.</dd> 
<dt> <b>mapset</b> (a subproject)</dt> 
<dd>Each project can have many mapsets for managing different aspects of a project or project’s subregions. When creating a new project, GRASS automatically creates a special mapset called PERMANENT where the core data for the project can be stored.</dd>
</dl>
<p>For more info about data hierarchy, see GRASS Database page.</p> <h2>GRASS started in the default project, now what?</h2>
<p>First, if you would like to get to know GRASS better before importing your own data, please download provided samples such as the &quot;North Carolina&quot; dataset. You can simply reach them through &quot;Download sample project to current database&quot; management icon .</p>
<p>To work with your own data, you typically want to first create a new project with a coordinate reference system (CRS) suitable for your study area or one that matches your data’s CRS. The Project Wizard will help you with that by guiding you through a series of dialogs to browse and select predefined projections (also via EPSG code) or to define individual projections.</p> <h3>Creating a New project with the Project Wizard</h3>
<p>If you know the CRS of your data or study area, you can fill EPSG code or description and Project Wizard finds appropriate CRS from a predefined list of projections. If you do not know CRS of you data, you can read it from your georeferenced data file (e.g. shapefile or GeoTiff file with the related metadata properly included).</p> <h3>Importing data</h3>
<p>After creating a new project, you are ready to import your data. You can use simple raster or vector data import , or a variety of more specialized tools. If the data’s CRS does not match your project’s CRS, data will be automatically reprojected. After import your raster or vector data are added as a layer to Map Display. To change layer properties, go to Display tab. To analyze your data, search for a tool in the Modules tab.</p> <h2>Text-based startup and project creation</h2>
<p>GRASS can be run entirely without using the graphical user interface. See examples of running GRASS from a command line.</p> <h2>See also</h2>
<p><i></i> <i>GRASS Reference Manual</i> <br/> GRASS startup program manual page <br/> GRASS tutorials and books </p>
<p>List of EPSG codes (Database of worldwide coordinate systems), CRS Explorer - PROJ codes, and EPSG Geodetic Parameter Dataset</p> <h2>SOURCE CODE</h2>
<p>Available at: GRASS Quickstart source code (history)</p>
<p>Accessed: Tuesday Sep 08 11:53:42 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
