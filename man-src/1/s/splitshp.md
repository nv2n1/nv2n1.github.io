---
title: "splitshp(1)"
name: "splitshp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splitshp/"
description: "splitshp – Split Shape into frames or combine frames into Shapes"
---

<p>splitshp – Split Shape into frames or combine frames into Shapes</p>
 <h2>SYNOPSIS</h2>
<p>splitshp SHAPE FRAME...</p><p>splitshp SHAPE</p><h2>DESCRIPTION</h2>
<p>Shape files are used for storage of all visible elements (from UI buttons to terrain features) of the games <i>Exult</i> supports. Shapes contain one or more frames. <b>splitshp</b> can be used to combine frames into one file, or split a Shape file into its component frames.</p>
<p>The mode of operation is determined by looking at the number of commandline arguments. Exactly one argument means splitting, more than one argument signals a combining operation.</p>
 <h3>Combining</h3>
<p>Each <i>FRAME</i> names a Shape file typically consisting of only one frame (i.e. subsequent frames are ignored). All these frames are concatenated and written to the Shape file <i>SHAPE</i>.</p>
 <h3>Splitting</h3>
<p><i>SHAPE</i> will be read and split into its component frames. Each of those will be written to its own Shape file. The names of these files are determined by splitting the name of <i>SHAPE</i> before the last dot — anything before this dot is the <i>STEM</i>, anything else (including the dot) is the <i>PREFIX</i>, which may be empty in case there is no dot in the name. The output files are then named <i>STEM_nnSUFFIX</i> with <i>nn</i> replaced by the frame number.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>splitshp button.shp button-up.shp button-down.shp</b></dt> 
<dd>Packs the (first) two frames from <b>button-up.shp</b> and <b>button-down.shp</b> into the Shape file <b>button.shp</b>  </dd> 
<dt><b>splitshp grizzly</b></dt> 
<dd>Unpacks the frames contained in the Shape file <b>grizzly</b> into the (single-frame) Shape files <b>grizzly_00</b>, <b>grizzly_01</b>, <b>grizzly_02</b>, etc.  </dd> 
<dt><b>splitshp boar.new.shp</b></dt> 
<dd>Unpacks the frames contained in the Shape file <b>boar.new.shp</b> into the (single-frame) Shape files <b>boar.new_00.shp</b>, <b>boar.new_01.shp</b>, <b>boar.new_02.shp</b>, etc.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Robert Bihlmeyer. It may be freely redistributed and modified under the terms of the GNU General Public License version 2 or higher.</p>
 <h2>SEE ALSO</h2>
<p><b>exult</b>(6), <b>shp2pcx</b>(1)</p>
