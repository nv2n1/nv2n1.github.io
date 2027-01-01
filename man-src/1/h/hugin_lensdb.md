---
title: "hugin_lensdb(1)"
name: "hugin_lensdb"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hugin_lensdb/"
description: "hugin_lensdb – Tool for lens database maintenance"
---

<p>hugin_lensdb – Tool for lens database maintenance</p> <h2>USAGE</h2>
<dl> 
<dt><b>hugin_lensdb [--recursive] --populate BASEPATH</b></dt> 
<dd>Populate database with information from all pto files in given BASEPATH. With the --recursive switch all subfolders/directories will also be searched.</dd> 
<dt><b>hugin_lensdb --compress</b></dt> 
<dd>Compresses the database by replacing single values with averaged values.</dd> 
<dt><b>hugin_lensdb --remove-lens=LENS</b></dt> 
<dd>Removes given lens from the database.</dd> 
<dt><b>hugin_lensdb --remove-camera=MAKER|MODEL</b></dt> 
<dd>Removes given camera from the database.</dd> 
<dt><b>hugin_lensdb --export-database=FILENAME</b></dt> 
<dd>Export data from database to external file.</dd> 
<dt><b>hugin_lensdb --import-from-file=FILENAME</b></dt> 
<dd>Import data from external file.</dd> 
<dt><b>-h</b></dt> 
<dd>Shows help.</dd>
</dl>
<p>Thomas Modes</p>
