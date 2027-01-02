---
title: "epgsearchblacklists.conf(5)"
name: "epgsearchblacklists-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearchblacklists-conf/"
description: "epgsearchblacklists.conf – blacklist for searches and search timers"
---

<p>epgsearchblacklists.conf – blacklist for searches and search timers</p> <h2>DESCRIPTION</h2>
<p>Blacklists can be created for searches and search timers and are saved in this file.</p>
<p>Blacklists are essentially the same as normal searches. One or more blacklists can be selected for each search or search timer as needed.</p>
<p>As an example, consider a search timer &quot;Crime&quot; that is intended to find all crime series. The blacklist &quot;Columbo&quot;, on the other hand, retrieves all episodes of the crime series &quot;Columbo.&quot;</p>
<p>If the blacklist &quot;Columbo&quot; is added to the search timer &quot;Crime&quot;, all crime series are first searched for, and the results are then compared with the results in the blacklist. Events that are also included in the results of the blacklist are then discarded.</p> <h2>SYNTAX</h2>
<p>This file has a format similar to <i>epgsearch.conf</i>. However, blacklists are no search timers, but rather &quot;simple&quot; searches. Therefore, the fields (&quot;parameters&quot;) that are only needed for timer management, such as 'use as search timer', are irrelevant and omitted. The fields are also arranged differently than in search timers for historical reasons.</p>
<p>Blacklists include the following fields, which (with the exception of field 22) are also present in search timers:</p>
<dl> 
<dt><b>1 – Unique identifier</b></dt> 
 
<dt><b>2 – Search term</b></dt> 
 
<dt><b>3 – Use time</b></dt> 
 
<dt><b>4 – Start after [HHMM]</b></dt> 
 
<dt><b>5 – Start before [HHMM]</b></dt> 
 
<dt><b>6 – Use channel</b></dt> 
 
<dt><b>7 – Channel selection</b></dt> 
 
<dt><b>8 – Match case</b></dt> 
 
<dt><b>9 – Search mode</b></dt> 
 
<dt><b>10 – Use title</b></dt> 
 
<dt><b>11 – Use subtitle</b></dt> 
 
<dt><b>12 – Use description</b></dt> 
 
<dt><b>13 – Use duration</b></dt> 
 
<dt><b>14 – Minimum duration [HHMM]</b></dt> 
 
<dt><b>15 – Maximum duration [HHMM]</b></dt> 
 
<dt><b>16 – Use day of week</b></dt> 
 
<dt><b>17 – Day of week</b></dt> 
 
<dt><b>18 – Use extended EPG information</b></dt> 
 
<dt><b>19 – Extended EPG information values</b></dt> 
 
<dt><b>20 – Fuzzy tolerance</b></dt> 
 
<dt><b>21 – Matching mode of extended EPG information</b></dt> 
 
<dt><b>22 – Use as global blacklist</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>23 – Content descriptors</b></dt> 
 
<dt><b>24 – Matching mode of content categories</b></dt> 
 
<dt><b>25 – Matching mode of special characteristics</b></dt> 
 
<dt><b>26 – Use parental rating</b></dt> 
 
<dt><b>27 – Minimum parental rating</b></dt> 
 
<dt><b>28 – Maximum parental rating</b></dt> 

</dl>
<p>A blacklists's entry is considered valid if covers at least the first 19 fields.</p>
<p>For common fields of blacklists and search timers, the specifications from <b>epgsearch.conf</b>(5) apply.</p> <h2>AUTHORS (man pages)</h2>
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
<p><b>epgsearch</b>(1), <b>epgsearch.conf</b>(5)</p>
