---
title: "epgsearchcats.conf(5)"
name: "epgsearchcats-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearchcats-conf/"
description: "epgsearchcats.conf – extended EPG information"
---

<p>epgsearchcats.conf – extended EPG information</p> <h2>DESCRIPTION</h2>
<p>Some EPG providers deliver supplemental EPG information, like the kind of event, the video and audio format, cast, etc. in the content summary. Using tools like <i>tvmovie2vdr</i> or <i>epg4vdr</i>, EPG content like this can be imported into the VDR.</p>
<p>Such information allows, for instance, creating a search for finding all tips of the day broadcasted in 16:9 format quite easily. For this purpose, EPGSearch scans the summary of an event for lines starting with the names of categories, followed by ':' and a space, that have one or more values set in the search timer. The search is case-sensitive for both the category name and its values.</p>
<p>To use this kind of information in search timers, appropriate settings must have been made in the file <i>epgsearchcats.conf</i> in the EPGSearch configuration directory. Sample files for <i>epgsearchcats.conf</i> can be found in the directory <i>conf</i> of EPGSearch. Quite often, copying the one that fits best as <i>epgsearchcats.conf</i> to the EPGSearch configuration directory and making some minor adjustments might be sufficient. Then just restart the VDR and open a search timer's edit menu for making use of the EPG categories.</p>
<p>Since setting up a new <i>epgsearchcats.conf</i> is quite a lot of work, EPGSearch comes with the small tool <i>createcats</i> that does the biggest part of the job. It should have been installed to the directory of the VDR. See <b>createcats</b>(1) for information about how to use it.</p> <h2>SYNTAX</h2>
<p>Lines within this file have the following format:</p>

<pre>    ID|category name[,format]|name in menu|values|search mode
</pre>
<p>A line's fields have the following meaning:</p>
<dl> 
<dt><b>1 – Unique identifier (ID)</b></dt> 
<dd>Integer with a positive value. <p><b>Caution:</b> Changing the identifier later on will require updating the search timers!</p> </dd> 
<dt><b>2 – Category name</b></dt> 
<dd>String with the EPG category's name as delivered by the EPG provider, like 'Genre'. <p>If an optional 'format' is supplied, the category value will be interpreted as integer and formatted as specified by the format string (see 'man printf' for applicable format strings).</p> </dd> 
<dt><b>3 – Name in menus</b></dt> 
<dd>String with the EPG category's name for display in EPGSearch menus.</dd> 
<dt><b>4 – Values</b></dt> 
<dd>String with an optional, comma-separated list of values for the EPG category.</dd> 
<dt><b>5 – Search mode</b></dt> 
<dd>Optional enumeration with the following values:</dd>
</dl> 
<p><b>Textual comparison:</b></p><dl> 
<dt>0 = the whole term must appear as substring</dt> 
 
<dt>1 = all single terms (delimited by one of ',;|~') must exist as substrings; this is the default search mode</dt> 
 
<dt>2 = at least one term (delimited by one of ',;|~') must exist as substring</dt> 
 
<dt>3 = exact match</dt> 
 
<dt>4 = regular expression</dt> 

</dl> <p><b>Numerical comparison:</b></p>
<dl> 
<dt>10 = less</dt> 
 
<dt>11 = less or equal</dt> 
 
<dt>12 = greater</dt> 
 
<dt>13 = greater or equal</dt> 
 
<dt>14 = equal</dt> 
 
<dt>15 = not equal</dt> 

</dl>   <h2>EXAMPLE</h2>
<pre>  1|Category|Kind|Information,Children,Music,Series,Show,Movie,Sports|2
  2|Genre|Genre|Adventure,Action,Business,Science,Cartoon|2
  3|Format|Video format|16:9,4:3|2
  4|Audio|Audio format|Dolby Surround,Dolby,Stereo|2
  5|Year|Release year||2
  6|Cast|Cast||2
  7|Director|Director||2
  8|Presenter|Presenter||2
  9|Rating|Rating|Excellent,Great,Average,Acceptable,Poor|2
  10|Age|Age|6,12,16,18|2
  11|Country|Country||2
  12|Themes|Themes||4
  13|Season,%02i|Season||14
  14|Season,%02i|Season from||13
  15|Episode,%02i|Episode||14
</pre>
<p>Identifiers 13 and 14 refer to the same EPG category, but provide distinct menu names for different search modes. As the evaluation sequence is not guaranteed, their formats should be identical to avoid unexpected results when referencing the category's variable.</p> <h2>AUTHORS (man pages)</h2>
<p>Originally provided by Mike Constabel &lt;epgsearch (at) constabel (dot) net&gt;.</p>
<p>Revised and adapted to recent plugin features by the current maintainers.</p> <h2>PROJECT SITE</h2>
<p>The plugin is maintained as GitHub project:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/&gt;</p> <h2>REPORTING BUGS</h2>
<p>Issues can be reported, and features be suggested, through the project's bug tracker:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/issues/&gt;</p> <h2>COPYRIGHT and LICENSE</h2>
<p>Copyright (C) 2004-2010 Christian Wieninger</p>
<p>Copyright © 2011-2025 TomJoad (VDR-Portal), et al.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA Or, point your browser to &lt;https://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt;</p>
<p>The original author can be reached via cwieninger@gmx.de.</p>
<p>Current maintainers can be reached via the project's GitHub site (see above).</p>
<p>The MD5 code has been derived from the MD5 Message-Digest Algorithm of RSA Data Security, Inc.</p> <h2>SEE ALSO</h2>
<p><b>epgsearch</b>(1), <b>createcats</b>(1), <b>epgsearchcats.conf</b>(5)</p>
