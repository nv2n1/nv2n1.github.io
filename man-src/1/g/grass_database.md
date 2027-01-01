---
title: "grass_database(1)"
name: "grass_database"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grass_database/"
description: "grass_database"
---

<h2>GRASS Database</h2>
<p>A GRASS Database is simply a set of directories and files with certain structure which GRASS works efficiently with. Project is a directory with data related to one geographic location or a project. All data within one project has the same coordinate reference system. A project contains mapsets and each mapset contains data related to a specific task, user or a smaller project. Within each project, a mandatory PERMANENT mapset exists which can contain commonly used data within one GRASS project such as base maps. The PERMANENT mapset also contains metadata related to the project such as the coordinate reference system. When GRASS is started it connects to a database, project and mapset specified by the user.</p>
<p><i>Fig. 1: GRASS Database structure as visible to the user</i></p> <h3>GRASS Database</h3>
<p>All data for GRASS must be in GRASS Database which is a directory (visible on the disk) containing subdirectories which are GRASS projects. User can have one or more of Databases on the disk. Typically users have one directory called grassdata in their home directory. In multi-user environment users often have a grassdata directory mounted as a network directory (network file system). For teams, a centralized GRASS DATABASE would be defined in a shared network file system (e.g. NFS).</p>
<p>GRASS Databases can be safely copied or moved as any other directories. Don’t be confused with (relational) databases which are used in GRASS to hold attribute data and might be part of the GRASS Database. From user point of view, GRASS Database with all its data in it is similar to, e.g. PostGIS, database, as it stores all information inside in a specific format and is accessible by specific tools. GRASS Databases is in GRASS often called GISDBASE or DATABASE.</p> <h3>GRASS Projects</h3>
<p>A project is further organized into mapsets which are subdirectories of the project directory. All data in one project have the same coordinate reference system (projection, datum). Each project contains a mapset called PERMANENT. Typically, a project contains all data related to one real-world project or a geographic area (geographic location or region). Alternatively, a project can simply contain data in a given coordinate reference system.</p>
<p>GRASS projects can be safely copied or moved as any other directories. Compressed projects are usually what GRASS users exchange between each other when they want to share a lot of data. For example, GRASS sample data are provided as projects.</p>
<p>Note that a GRASS project used to be called <i>location</i> and this name has not been completely removed from code and documentation yet.</p>
<p>Users and programmers familiar with relational databases such as PostgreSQL can view projects as individual databases inside a storage area (the GRASS Database). Mapsets in a project are like namespaces or schemas inside a database.</p> <h3>GRASS Mapsets</h3>
<p>Mapsets contains the actual data, mostly geospatial data, referred to as maps in GRASS. Mapsets are a tool for organizing maps in a transparent way as well as a tool for isolating different tasks to prevent data loss.</p>
<p>GRASS is always connected to one particular mapset. GRASS modules can create, modify, change, or delete a data only in the current mapset. By default, only the data from the current mapset and PERMANENT mapset are visible. Using <i>g.mapsets</i> module or in GUI other mapsets can be made visible and seamlessly accessible. All data are available for reading when mapset is specified explicitly, for example to access map streets in mapset new_highway user can use streets@new_highway. For maps which are in the current or PERMAENT mapsets or mapsets sets as visible (accessible), there is no need to use @mapset syntax.</p>
<p>Mapsets are used to store maps related to one project, smaller project, specific task, issue or subregions. In a multi-user environment, where team members work together on a single project, individual mapsets support simultaneous access of several users to the maps stored within the same project. Besides access to their own mapset, each user can also read maps in PERMANENT Mapsent and in other users’ mapsets when set. However, each user can modify or remove only the maps in his or her own mapset.</p>
<p>Besides the geospatial data, mapset holds additional data such as color tables (managed e.g. by <i>r.colors</i>) and the current computational region’s extent and resolution stored in a file called WIND and managed by <i>g.region</i>.</p>
<p>Mapsets can be copied and moved as directories only when it is clear that their coordinate reference systems (as reported by <i>g.proj</i>) match. In case of data coming with different coordinate reference systems, it is recommended to use <i>r.proj</i> or <i>v.proj</i> to reproject the data. The files and directories should not be moved or modified directly, but only using GRASS tools.</p> <h3>The role of the PERMANENT Mapset</h3>
<p>When creating a new project, GRASS automatically creates a special mapset called PERMANENT where the core data for the project are stored.</p>
<p>Since the maps in PERMANENT mapset are visible from all the other mapsets, it can be used to store the base maps (base cartography), data common to all projects or needed for different analyses done is separate mapsets.</p>
<p>In multi-user environment, data in the PERMANENT mapset can only be added, modified or removed by the owner of the PERMANENT mapset; however, they can be accessed, analyzed, and copied into their own mapset by the other users. The PERMANENT mapset is useful for providing general spatial data (e.g. an elevation model), accessible but write-protected to all users who are working with the same GRASS project as the database owner. To manipulate or add data to PERMANENT, the owner can start GRASS and choose the relevant project and the PERMANENT mapset.</p>
<p>The PERMANENT mapset also contains the DEFAULT_WIND file which holds the default computational region’s extent and resolution values for the project (which all mapsets will inherit when they are created). Users have the option of switching back to the default region at any time.</p> <h3>Importing, exporting and linking data</h3>
<p>GRASS works only with data which are imported into a GRASS Database, so all data needs to be imported, e.g. by <i>r.in.gdal</i> or highly convenient <i>r.import</i>, before the actual analysis. Data in GRASS Datable can be exported using for example <i>r.in.gdal</i> in case of raster maps.</p>
<p>For cases when import is not desirable, an option to link external data exists. The coordinate reference system of the linked data must match the project’s coordinate reference system otherwise the external data cannot be linked. (Linking data in different projection is not allowed as it would require on-the-fly reprojection which could cause inconsistencies in the data.</p>
<p>For example, module <i>r.external</i> links external raster data, so that the data are accessible in GRASS Database as standard raster maps. Similarly for newly created maps, <i>r.external.out</i> setups a format and directory where the actual data will be stored, however in GRASS Database the data will be created as standard maps.</p> <h3>Starting GRASS</h3>
<p>After launching GRASS for the first time, the GUI opens in a default project world_latlong_wgs84. From there a new project can be created.</p>
<p>GRASS can be also started with a given database, project and mapset from the command line. For example, the following will start in a given mapset with only command line interface: <br/>
</p>
<pre># Linux, Mac, *BSD, ...:
grass --text ~/grassdata/nc_spm_08_grass7/user1
# Windows
grass --text D:\grassdata\nc_spm_08_grass7\user1
</pre><p>And the following will create the given project with coordinate reference system given by the EPSG code and it will start the default interface (GUI or command line):
</p><pre># Linux, Mac, *BSD, ...:
grass -c EPSG:5514:3 ~/grassdata/myproject
# Windows
grass -c EPSG:5514:3 D:\grassdata\myproject
</pre><p>See <i>grass</i> command manual for more details.</p><h3>Creating a New Project with the Project Wizard</h3>
<p>The GUI provides a graphical <i>Project Wizard</i> which lets you easily create a new project for your own data. You will be guided through a series of dialogues to browse and select predefined projections or to define custom projections.</p>
<p>The most convenient way of using the <i>Project Wizard</i> is creating new project based on a georeferenced file, such as Shapefile or GeoTIFF, or by selecting the corresponding EPSG code of the coordinate reference system. In case of using georeferenced file, you are asked whether the data itself should be imported into the new project. The default region is then set to match imported map.</p>
<p>If data were already imported, you can add them into the Layer Manager now and display them. More data can be imported into the project, e.g. using import options in the <i>File</i> menu in <i>Layer Manager</i> or <i>r.import</i>.</p> <h2>See also</h2>
<p><i></i> <i>GRASS Reference Manual</i> <br/> GRASS startup program manual page <br/> Importing data on GRASS Wiki <br/> r.import, v.import, r.external, v.external, r.proj, v.proj, </p> <h2>SOURCE CODE</h2>
<p>Available at: GRASS Database source code (history)</p>
<p>Accessed: Friday May 08 10:38:23 2026</p>
<p>Main index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
