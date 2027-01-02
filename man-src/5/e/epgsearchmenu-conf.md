---
title: "epgsearchmenu.conf(5)"
name: "epgsearchmenu-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearchmenu-conf/"
description: "epgsearchmenu.conf – configuration of EPG menus"
---

<p>epgsearchmenu.conf – configuration of EPG menus</p> <h2>DESCRIPTION</h2>
<p>The display of selected EPGSearch menus can be customized to your own preferences. The configuration is done using this file.</p>
<p>The file <i>epgsearchmenu.conf</i> is not reloaded with every plugin call, since this is only useful when testing the configuration file itself. To activate permanent reloading the file during testing a configuration change, add the start parameter '−r' or '−−reloadmenuconf' in the VDR's start script (e.g., <i>runvdr</i>).</p> <h2>SYNTAX</h2>
<p>Each line configures the display of a certain menu. The entries specify the layouts for the following menus:</p>
<dl> 
<dt><b>MenuWhatsOnNow</b></dt> 
<dd>Template for the menu 'Now'.</dd> 
<dt><b>MenuWhatsOnNext</b></dt> 
<dd>Template for the menu 'Next'.</dd> 
<dt><b>MenuWhatsOnElse</b></dt> 
<dd>Template for the menu of a user-defined time.</dd> 
<dt><b>MenuSchedule</b></dt> 
<dd>Template for the menu 'Schedule'.</dd> 
<dt><b>MenuSearchResults</b></dt> 
<dd>Template for the menu 'Search results'.</dd> 
<dt><b>MenuFavorites</b></dt> 
<dd>Template for the menu 'Favorites'.</dd>
</dl>
<p>Without a respective entry, EPGSearch uses a menu's default layout.</p>
<p>The entry 'MenuSearchResults' has a special feature: If different layouts for search results are desired depending on the search, additional menu templates can be provided. Just add an entry for each template, with the template name directly appended to 'MenuSearchResults', like 'MenuSearchResultsTip of the Day'. If more than one entry starting with 'MenuSearchResults' exists, the menu 'Edit search' will be extended by a menu item 'Result menu layout' that allows choosing between the menu's default template and own templates.</p> <h2>VARIABLES</h2>
<p>The following variables exist (case ignored):</p>
<dl> 
<dt><b>%Time</b><b>%</b></dt> 
<dd>An event's start time in 'HH:MM' format.</dd> 
<dt><b>%TimeEnd</b><b>%</b></dt> 
<dd>An event's stop time in 'HH:MM' format.</dd> 
<dt><b>%Time_D</b><b>%</b></dt> 
<dd>An event's start date in 'DD' format.</dd> 
<dt><b>%Time_W</b><b>%</b></dt> 
<dd>Name of the weekday on which an event starts.</dd> 
<dt><b>%Time_Lng</b><b>%</b></dt> 
<dd>An event's start date and time in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC).</dd> 
<dt><b>%TimeSpan</b><b>%</b></dt> 
<dd>Time span til the start of an event (like 'in 15m') or the time an event is already running (like '10m').</dd> 
<dt><b>%Date</b><b>%</b></dt> 
<dd>An event's start date in 'DD.MM.YY' format.</dd> 
<dt><b>%DateSh</b><b>%</b></dt> 
<dd>An event's start date in 'DD.MM' format.</dd> 
<dt><b>%Date_ISO</b><b>%</b></dt> 
<dd>An event's start date in 'YYYY-MM-DD' format.</dd> 
<dt><b>%Day</b><b>%</b></dt> 
<dd>An event's start day (1..31).</dd> 
<dt><b>%Week</b><b>%</b></dt> 
<dd>Calendar week of an event's start date (01..53). <p>According to the ISO 8601 standard, Monday is the first day of a week. Calendar week 1 is the first week where four or more days fall within the new year, that is, the first week that contains a Thursday or has January 4 in it.</p> </dd> 
<dt><b>%Month</b><b>%</b></dt> 
<dd>An event's start month (1..12).</dd> 
<dt><b>%Year</b><b>%</b></dt> 
<dd>An event's start year (1970..2038, or even later).</dd> 
<dt><b>%EventID</b><b>%</b></dt> 
<dd>An event's numeric identifier.</dd> 
<dt><b>%LiveEventID</b><b>%</b></dt> 
<dd>An event's identifier as used in the front end <i>live</i>.</dd> 
<dt><b>%Title</b><b>%</b></dt> 
<dd>An event's title.</dd> 
<dt><b>%Subtitle</b><b>%</b></dt> 
<dd>An event's subtitle.</dd> 
<dt><b>%Summary</b><b>%</b></dt> 
<dd>An event's summary.</dd> 
<dt><b>%Aux</b><b>%</b></dt> 
<dd>An event's auxiliary information.</dd> 
<dt><b>%HtmlSummary</b><b>%</b></dt> 
<dd>An event's summary with all line feeds replaced by '&lt;br /&gt;'. <p><b>Caution:</b> The HTML reserved characters '&lt;&amp;&quot;&gt;' will not be replaced by their substitutes '&amp;lt;', '&amp;amp;', '&amp;quot;' and '&amp;gt;'.</p> </dd> 
<dt><b>%&lt;EPG Category&gt;%</b></dt> 
<dd>An event's value of the respective EPG category as specified in <i>epgsearchcats.conf</i>, like '%Genre%' or '%Category%'.</dd> 
<dt><b>%Length</b><b>%</b></dt> 
<dd>An event's length in seconds.</dd> 
<dt><b>%Status</b><b>%</b></dt> 
<dd>An event's status (the same as '%T_Status%%V_Status%%R_Status%').</dd> 
<dt><b>%T_Status</b><b>%</b></dt> 
<dd>A timer's status ('T', 't', or 'R'), else a space.</dd> 
<dt><b>%V_Status</b><b>%</b></dt> 
<dd>An event's VPS status ('V'), else a space.</dd> 
<dt><b>%R_Status</b><b>%</b></dt> 
<dd>An event's running status ('*'), else a space.</dd>
</dl>
<p>For the menus of user-defined times and the menu 'Search results', there are also:</p>
<dl> 
<dt><b>%ChNr</b><b>%</b></dt> 
<dd>An event's channel number.</dd> 
<dt><b>%ChSh</b><b>%</b></dt> 
<dd>The short name of an event's channel.</dd> 
<dt><b>%ChLng</b><b>%</b></dt> 
<dd>The long name of an event's channel.</dd> 
<dt><b>%ChData</b><b>%</b></dt> 
<dd>The VDR's internal channel representation (e.g., 'S19.2E-1-1101-28106').</dd> 
<dt><b>%Progr</b><b>%</b></dt> 
<dd>A graphical progress bar; not available for the menu 'Search results'. <p><b>Note:</b> The <i>VDRSymbols</i> font must be installed to display the graphics.</p> </dd> 
<dt><b>%ProgrT2S</b><b>%</b></dt> 
<dd>A progress bar in <i>text2skin</i> style; not available for the menu 'Search results'.</dd>
</dl>
<p>And, finally, some common variables:</p>
<dl> 
<dt><b>%TimeNow</b><b>%</b></dt> 
<dd>The current time in 'HH:MM' format.</dd> 
<dt><b>%DateNow</b><b>%</b></dt> 
<dd>The current date in 'DD.MM.YY' format.</dd> 
<dt><b>%DateShNow</b><b>%</b></dt> 
<dd>The current date in 'DD.MM' format.</dd> 
<dt><b>%Date_ISO_Now</b><b>%</b></dt> 
<dd>The current date in 'YYYY-MM-DD' format.</dd> 
<dt><b>%VideoDir</b><b>%</b></dt> 
<dd>The VDR's video directory (e.g., <i>/video</i>).</dd> 
<dt><b>%PlugConfDir</b><b>%</b></dt> 
<dd>The VDR's plugin configuration directory (e.g., <i>/etc/vdr/plugins</i>).</dd> 
<dt><b>%EPGSearchDir</b><b>%</b></dt> 
<dd>The EPGSearch configuration directory (e.g., <i>/etc/vdr/plugins/epgsearch</i>)</dd> 
<dt><b>%Colon</b><b>%</b></dt> 
<dd>The ':' character.</dd>
</dl>
<p>You can also use variables for extended EPG categories defined in <i>epgsearchcats.conf</i> or use your own variables defined in <i>epgsearchuservars.conf</i>. Variable names are not case sensitive.</p>
<p>An entry consists of up to six table columns, separated with '|' characters. The last entry of each table row should declare the table width in characters, separated with a ':' character.</p>
<p>When using characters like '~', '−' or '#' to separate items (e.g., '%Title% ~ %Subtitle%') with trailing elements being empty, EPGSearch will attempt to remove orphaned spaces and separators.</p>
<p>To enable icons from the font <i>VDRSymbols</i>, simply add the following line to the file:</p>

<pre>    WarEagleIcons=1
</pre>
<p>The font <i>VDRSymbols</i> can be downloaded from &lt;http://andreas.vdr-developer.org/fonts/download.html&gt;.</p>
<p><b>Note:</b> Once a file <i>epgsearchmenu.conf</i> is present and includes an entry for a certain menu, the default settings for displaying this menu are ignored.</p> <h2>EXAMPLE</h2>
<p>A sample <i>epgsearchmenu.conf</i> is provided in the subdirectory <i>conf</i> of EPGSearch. For quickly trying out, copy the file to the EPGSearch configuration directory (e.g., <i>/etc/vdr/plugins/epgsearch</i>).</p>

<pre>    MenuWhatsOnNow=%chnr%:3|%progrt2s%:5| %time% %t_status%:8|%category%:6| %title% ~ %subtitle%:35
    MenuWhatsOnNext=%chnr%:3|%time% %t_status%:8|%category%:8| %title% ~ %subtitle%:35
    MenuWhatsOnElse=%chnr%:3|%time% %t_status%:8|%category%:8| %title% ~ %subtitle%:35
    MenuSchedule=%time% %t_status%:8|%genre%:14| %title% ~ %subtitle%:35
    MenuFavorites=%chnr%:3|%time%:6|%timespan%:7|%t_status%:14|%genre%:8| %title%%colon%%subtitle%:35
    MenuSearchResults=%chnr%:3|%datesh% %time% %t_status%:14|%genre%:8| %title%%colon% %subtitle%:35
</pre>
<p>The entry 'MenuWhatsOnNow' instructs EPGSearch how to format a line for the menu 'Now'. The menu line starts with the channel number, followed by a progress bar in <i>text2skin</i> style, a single space, the start time, the timer status, the EPG category (like &quot;movie&quot;) and, finally, the title and subtitle.</p>
<p>Furthermore, suppose the following entry gets added:</p>

<pre>    MenuSearchResultsTip of the Day=%chnr%:3|%time_w%:4|%t_status%:3|%genre%:10|%title%%colon% %subtitle%:35
</pre>
<p>This will result in an additional menu item 'Result menu layout' in the menu 'Edit search' that allows choosing between the menu's default template and own templates. For the example above, 'Tip of the Day' will be listed as additional option, since EPGSearch simply strips the prefix 'MenuSearchResults'. When displaying the search results, the chosen layout will be used instead of the default one.</p>
<p>You should adapt the column-width values to fit your needs, since the layout often depends on the selected skin.</p> <h2>AUTHORS (man pages)</h2>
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
<p><b>epgsearch</b>(1), <b>epgsearchcats.conf</b>(5), <b>epgsearchuservars.conf</b>(5)</p>
