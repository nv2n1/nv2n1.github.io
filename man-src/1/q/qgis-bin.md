---
title: "qgis.bin(1)"
name: "qgis-bin"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qgis-bin/"
description: "qgis – QGIS Geographic Information System"
---

<p>qgis – QGIS Geographic Information System</p> <h2>SYNOPSIS</h2>
<p>qgis [--snapshot filename] [--lang language] [--project projectfile] [--extent xmin,ymin,xmax,ymax] [--width width] [--height height] [--nologo] [--noplugins] [--optionspath path] [--configpath path] [--help] [file]... See OPTIONS for a full description.</p><h2>DESCRIPTION</h2>
<p>QGIS is a cross platform, Free and Open Source Geographic Information System (GIS). Supported platforms include Linux/Unix, Mac OS X and Microsoft Windows. QGIS supports vector, raster, and database formats. QGIS is licensed under the GNU General Public License.</p>
<p>Some of the major features include:</p>
<p>*Support for spatially enabled PostGIS tables <br/> *Support for shapefiles, ArcInfo coverages, Mapinfo, and other formats <br/> supported by OGR <br/> *Raster support for a large number of formats <br/> *Identify features <br/> *Display attribute tables <br/> *Select features <br/> *GRASS Digitizing <br/> *Feature labeling</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--snapshot filename</b></dt> 
<dd>Create a snapshot image from the specified layers and save it to filename. The snapshot is saved in PNG format.</dd> 
<dt><b>--lang language</b></dt> 
<dd>Set the language used by QGIS. Language is specified using the locale string that matches one of the translations supported by QGIS. For example, to use the German translation, specify <b>--lang de</b></dd> 
<dt><b>--project filename</b></dt> 
<dd>Load the specified <small>QGIS</small> project file. The layers specified in the project file are loaded, the layers are symbolized, and the view extent is restored.</dd> 
<dt><b>--extent xmin,ymin,xmax,ymax</b></dt> 
<dd>Set initial map extent by passing coordinates of that rectangle.</dd> 
<dt><b>--width width</b></dt> 
<dd>Width of snapshot to emit</dd> 
<dt><b>--height height</b></dt> 
<dd>Height of snapshot to emit</dd> 
<dt><b>--nologo</b></dt> 
<dd>Hide splash screen</dd> 
<dt><b>--noplugins</b></dt> 
<dd>Don't restore plugins on startup. Useful if some third-party plugins make QGIS crash during startup.</dd> 
<dt><b>--optionspath path</b></dt> 
<dd>Use the given QSettings path</dd> 
<dt><b>--configpath path</b></dt> 
<dd>Use the given path for all user configuration</dd> 
<dt><b>--help</b></dt> 
<dd>Display brief usage help.</dd> 
<dt><b>file...</b></dt> 
<dd>A list of one or more files to be loaded into QGIS at startup. Files must consist of a data format supported by QGIS and only disk-based formats can be loaded using this method. This includes shapefiles, MapInfo files, and most raster formats. Data stores that cannot be loaded in this way include PostGIS layers in a PostgreSQL database and GRASS vector/raster data.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.config/QGIS/qgis.conf</b></dt> 
<dd>QGIS preferences file. This file stores windows size/location, loaded plugins, user options, and other application settings.</dd>
</dl> <h2>BUGS</h2>
<p>See the QGIS home page (http://qgis.org) for a list of known issues with the latest release.</p> <h2>AUTHOR</h2>
<p>Gary Sherman &lt;sherman at mrcc.com&gt;</p>
