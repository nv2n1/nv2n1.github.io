---
title: "epgsearch.conf(5)"
name: "epgsearch-conf"
section: "5"
letter: "e"
url: "/docs/linux/man/5-epgsearch-conf/"
description: "epgsearch.conf – searches and search timers"
---

<p>epgsearch.conf – searches and search timers</p> <h2>DESCRIPTION</h2>
<p>This file contains the searches and search timers created by EPGSearch.</p>
<p>The file should not be edited manually. Better use the plugin's menus, its SVDRP interface or supplemental front ends (like <i>live</i>) for creating, editing, or deleting searches and search timers.</p> <h2>SYNTAX</h2>
<p>Every line within the file represents a search or search timer, comprising the following fields:</p>
<dl> 
<dt><b>1 – Unique identifier (ID)</b></dt> 
<dd>Integer with a positive value.</dd> 
<dt><b>2 – Search term (&quot;query&quot;)</b></dt> 
<dd>String specifying the search criterion.</dd> 
<dt><b>3 – Use time</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>4 – Start after [HHMM]</b></dt> 
<dd>Integer with HH = 0..23, MM = 0..59; other values may result in undefined behavior.</dd> 
<dt><b>5 – Start before [HHMM]</b></dt> 
<dd>Integer with HH = 0..23, MM = 0..59; other values may result in undefined behavior.</dd> 
<dt><b>6 – Use channel</b></dt> 
<dd>Enumeration with values 0 = no, 1 = interval, 2 = channel group, 3 = FTA (free-to-air) only.</dd> 
<dt><b>7 – Channel selection</b></dt> 

</dl> <dl> 
<dt>if 'use channel' = 1:</dt> 
<dd>String with 'ChannelID' or 'MinChannelID'|'MaxChannelID'; the channel identifiers must conform to the VDR notation (e.g., 'S19.2E-1-1019-10301'). <p><b>Attention:</b> Please check the range settings of your search timers after changing the sequence of the channels!</p> </dd> 
<dt>if 'use channel' = 2:</dt> 
<dd>String referring to a previously configured channel-group name.</dd>
</dl> 
<dl> 
<dt><b>8 – Match case</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>9 – Search mode</b></dt> 
<dd>Enumeration with the following values:</dd>
</dl> <dl> 
<dt>0 = phrase</dt> 
 
<dt>1 = all words</dt> 
 
<dt>2 = at least one word</dt> 
 
<dt>3 = match exactly</dt> 
 
<dt>4 = regular expression</dt> 
 
<dt>5 = fuzzy search (tolerance in field 42; not available for extended EPG categories)</dt> 

</dl> <p>See &quot;Description of the search process&quot; in <b>epgsearch</b>(4) for how these modes control the search.</p> <dl> 
<dt><b>10 – Use title</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>11 – Use subtitle</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>12 – Use description</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>13 – Use duration</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>14 – Minimum duration [HHMM]</b></dt> 
<dd>Integer with HH = 0..23, MM = 0..59; other values may result in undefined behavior.</dd> 
<dt><b>15 – Maximum duration [HHMM]</b></dt> 
<dd>Integer with HH = 0..23, MM = 0..59; other values may result in undefined behavior.</dd> 
<dt><b>16 – Use as search timer</b></dt> 
<dd>Enumeration with the following values:</dd>
</dl> <dl> 
<dt>0 = no</dt> 
 
<dt>1 = yes</dt> 
 
<dt>2 = time span (fields 48 and 49)</dt> 

</dl> 
 <dl> 
<dt><b>17 – Use day of week</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>18 – Day of week</b></dt> 
<dd>Integer value from −127 to 6. The encoding is twofold:</dd>
</dl> <dl> 
<dt>if <i>dow</i> ≥ 0: individual weekday</dt> 
<dd>Enumeration with values 0 = Sunday, 1 = Monday, ..., 6 = Saturday.</dd> 
<dt>if <i>dow</i> &lt; 0: set of weekdays</dt> 
<dd>Integer in which the bits of −<i>dow</i> represent the weekdays. Bit masks result from shifting 0x01 by a weekday's enumeration value:   </dd>
</dl> <dl> 
<dt>0x01 = Sunday</dt> 
 
<dt>0x02 = Monday</dt> 
 
<dt>0x04 = Tuesday</dt> 
 
<dt>0x08 = Wednesday</dt> 
 
<dt>0x10 = Thursday</dt> 
 
<dt>0x20 = Friday</dt> 
 
<dt>0x40 = Saturday</dt> 

</dl> <p>To encode the desired set of weekdays, the value resulting from their ORed bit masks must be negated.</p>
<p>Example: −67 (negated: 0b01000011 = 0x40 | 0x02 | 0x01) encodes Saturday, Monday, and Sunday</p> 
<dl> 
<dt><b>19 – Series recording</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>20 – Directory for recording</b></dt> 
<dd>String with the name of a directory beneath the VDR's video directory, but without the path to that video directory.</dd> 
<dt><b>21 – Priority of recording</b></dt> 
<dd>Integer value from 0 to 99.</dd> 
<dt><b>22 – Lifetime of recording [days]</b></dt> 
<dd>Integer value from 0 to 99.</dd> 
<dt><b>23 – Margin at start [minutes]</b></dt> 
<dd>Integer with a positive value.</dd> 
<dt><b>24 – Margin at stop [minutes]</b></dt> 
<dd>Integer with a positive value.</dd> 
<dt><b>25 – Use VPS</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>26 – Action</b></dt> 
<dd>Enumeration with the following values:</dd>
</dl> <dl> 
<dt>0 = record</dt> 
 
<dt>1 = announce by OSD (no timer)</dt> 
 
<dt>2 = switch only (no timer)</dt> 
 
<dt>3 = announce by OSD and switch (no timer)</dt> 
 
<dt>4 = announce by e-mail</dt> 
 
<dt>5 = inactive record</dt> 

</dl> 
 <dl> 
<dt><b>27 – Use extended EPG information</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>28 – Extended EPG information values</b></dt> 
<dd>List of extended EPG category data, each represented by a tuple of:</dd>
</dl> <dl> 
<dt>28.1 – Identifier</dt> 
<dd>Unique identifier of the extended EPG category as specified in <i>epgsearchcats.conf</i>.</dd> 
<dt>28.2 – Category values</dt> 
<dd>Comma-separated list of values as specified for the EPG category in <i>epgsearchcats.conf</i>. Spaces around values are ignored. A ':' character, like in '16:9', must be encoded as '!^colon^!'.</dd>
</dl> <p>The '|' character separates adjacent category tuples, whereas '#' separates ID and category names.</p>
<p>Example: '1#Movie, Series|2#Horror|8#16!^colon^!9'</p> <dl> 
<dt><b>29 – Avoid repeats</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>30 – Allowed repeats</b></dt> 
<dd>Integer value from 0 to 99.</dd> 
<dt><b>31 – Compare title (when testing for repeats)</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>32 – Compare subtitle (when testing for repeats)</b></dt> 
<dd>Enumeration with value 0 = no, 1 = yes, 2 = allow empty.</dd> 
<dt><b>33 – Compare summary (when testing for repeats)</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>34 – Compare categories (when testing for repeats)</b></dt> 
<dd>Integer in which each bit represents an extended EPG category. The first EPG category specified in <i>epgsearchcats.conf</i> is represented by bit 0 (0x01), the second by bit 1 (0x02), etc. A nonzero value enables comparison. <p><b>Note:</b> The values of the EPG category identifiers (field 1 of an EPG category entry) are of no relevance for encoding the bit field. Changes to EPG categories may require an update of search timers.</p> </dd> 
<dt><b>35 – Only repeats within ... days</b></dt> 
<dd>Integer value from 0 to 999.</dd> 
<dt><b>36 – Delete recordings after ... days</b></dt> 
<dd>Integer value from 0 to 999.</dd> 
<dt><b>37 – Keep ... recordings</b></dt> 
<dd>Integer value from 0 to 999.</dd> 
<dt><b>38 – Switch ... minutes before start</b></dt> 
<dd>Integer value from 0 to 99; only considered if 'action' = 2.</dd> 
<dt><b>39 – Pause when ...recordings exist</b></dt> 
<dd>Integer value from 0 to 999.</dd> 
<dt><b>40 – Blacklist usage mode</b></dt> 
<dd>Enumeration with values 0 = only global, 1 = selection, 2 = all, 3 = none.</dd> 
<dt><b>41 – Blacklist selection</b></dt> 
<dd>List of blacklist identifiers, separated by '|' characters; only considered if 'blacklist usage mode' = 1.</dd> 
<dt><b>42 – Fuzzy tolerance</b></dt> 
<dd>Integer value from 1 to 9, serving as threshold for fuzzy searching; only considered if 'search mode' = 5.</dd> 
<dt><b>43 – Use in favorites menu</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>44 – Result menu layout for favorites menu</b></dt> 
<dd>Integer referencing a search-result template specified in <i>epgsearchmenu.conf</i>. The value is the index (starting at 0) within all entries having a prefix of 'MenuSearchResults'; see &quot;10. Customizing the EPG menus&quot; in <b>epgsearch</b>(4) for details. <p><b>Note:</b> The field is only of relevance if multiple search-result templates have been specified.</p> </dd> 
<dt><b>45 – Auto delete mode</b></dt> 
<dd>Enumeration with the following values:</dd>
</dl> <dl> 
<dt>0 = don't delete the search timer</dt> 
 
<dt>1 = delete after a number of recordings (field 46)</dt> 
 
<dt>2 = delete after a number of days after the first recording (field 47)</dt> 

</dl> 
 <dl> 
<dt><b>46 – Delete after ... recordings</b></dt> 
<dd>Integer value from 0 to 999; only considered if 'auto delete mode' = 1.</dd> 
<dt><b>47 – Delete after ... days after first recording</b></dt> 
<dd>Integer value from 0 to 999; only considered if 'auto delete mode' = 2.</dd> 
<dt><b>48 – First day (use as search timer from)</b></dt> 
<dd>Date and time in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC) from which on the search timer is active; a value of 0 disables the check. <p><b>Note:</b> Any <i>Epoch</i> value can be supplied. Thus, providing a time within a day (instead of midnight) will keep the timer inactive until that intra-day time has been reached.</p> </dd> 
<dt><b>49 – Last day (use as search timer until)</b></dt> 
<dd>Date and time in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC) until which the search timer is active; a value of 0 disables the check. <p><b>Note:</b> Any <i>Epoch</i> value can be supplied. Thus, providing a time within a day (instead of midnight) will keep the timer active until that intra-day time has been reached.</p> </dd> 
<dt><b>50 – Matching mode of extended EPG information</b></dt> 
<dd>Enumeration with the following values:</dd>
</dl> <dl> 
<dt>0 = all selected categories</dt> 
 
<dt>1 = all except missing categories</dt> 
 
<dt>2 = at least one category</dt> 

</dl> <p>This allows including events with missing or just some matching categories. But without other sufficiently limiting criteria, this could yield a huge number of results.</p> <dl> 
<dt><b>51 – Unmute sound</b></dt> 
<dd>Flag with values 0 = no, 1 = yes; only considered if 'action' = 2 or 3.</dd> 
<dt><b>52 – Minimum match in percent</b></dt> 
<dd>Integer value from 1 to 100, specifying the minimum match required to avoid repeats when summaries are to be compared; only considered if 'compare summary' = 1.</dd> 
<dt><b>53 – Content descriptors</b></dt> 
<dd>String with content descriptors to be checked. Content descriptors are values from 0 to 255 (see DIN EN 300 468, Table 18), encoded as 2-digit hexadecimal numbers. The upper nibble (bits [7..4]) constitutes a content group, and the lower nibble (bits [3..0]) represents a distinct descriptor within that group. A group's first descriptor with a value of 0 usually is a general classification of that group (like 0x10 = movie, drama), whereas values 1..15 provide a subordinate, finer classification (like 0x11 = detective, thriller; 0x14 = comedy). But since content group 11 (special characteristics) does not comply to this scheme (as can be seen from 0xB0 = original language; 0xB1 = black &amp; white), a distinct matching mode for its descriptors is available. <p>The content descriptors to be checked are the concatenation of their 2-digit hexadecimal values without separators.</p> <p><b>Example:</b> Content identifiers 17 (detective, thriller), 20 (comedy) and 176 (original language) are encoded as '1114B0'.</p> <p>The settings of fields 55 (content categories) and 56 (special characteristics) determine the conditions for an event to match the selected content descriptors.</p> <p>Leave empty for not taking content descriptors into account.</p> </dd> 
<dt><b>54 – Compare date (when testing for repeats)</b></dt> 
<dd>Enumeration with the values 0 = no, 1 = same day, 2 = same week, 3 = same month.</dd> 
<dt><b>55 – Matching mode of content categories</b></dt> 
<dd>Enumeration with the following values:</dd>
</dl> <dl> 
<dt>0 = all selected descriptors</dt> 
 
<dt>1 = any selected descriptor</dt> 
 
<dt>2 = some selected descriptor per group</dt> 

</dl> <p>Modes 0 and 1 instantly match across all category groups but nevertheless use the matching mode of field 56 for checking the special characteristics. Thus, combinations like 'AND' for the category groups and 'OR' within the special characteristics can occur, and vice versa.</p>
<p>Mode 2, however, uses a two-stage evaluation: First, category groups with selected content descriptors are checked (groups without selected content descriptors are not considered). A category group matches if an event includes at least one of the group's selected descriptors ('some selected', OR), except for the special-characteristics group that again uses the matching mode of field 56. Second, all checked groups must have matched ('per group', AND).</p>
<p>Only considered if 'content descriptors' is not empty.</p> <dl> 
<dt><b>56 – Matching mode of special characteristics</b></dt> 
<dd>Enumeration with values 0 = all selected descriptors, 1 = any selected descriptor; only considered if 'content descriptors' is not empty.</dd> 
<dt><b>57 – Use parental rating</b></dt> 
<dd>Flag with values 0 = no, 1 = yes.</dd> 
<dt><b>58 – Minimum parental rating</b></dt> 
<dd>Integer value from 0 to 18.</dd> 
<dt><b>59 – Maximum parental rating</b></dt> 
<dd>Integer value from 0 to 18.</dd>
</dl>
<p>A search timer's entry is considered valid if covers at least the first 11 fields.</p>
<p>The fields (&quot;parameters&quot;) of a search timer are separated by ':' characters. Thus, a ':' character in strings, like the search term or the directory, will be encoded as '|' character. If a '|' character should be part of the string as well, like in regular expressions, it will be encoded as '!^pipe^!' (which is rather ugly but required for backward compatibility).</p>
<p>Fields depending on another field and being void due to that field's setting can (and actually should) be left empty. For instance, a search timer not having a time constraint can leave the fields 'start after' and 'start before' empty:</p>

<pre>    1:My favorite series: 0::: 0::0:0
                          ^^^^
</pre>
<p>Furthermore, leading and trailing whitespace around a field value is discarded. This implies, however, that strings cannot start or end with whitespace.</p>
<p><b>Note:</b> Strings within fields must not be enclosed in quotations marks or apostrophes, even if this should be indicated in a field's description. These characters have just been inserted during compilation of this man page.</p> <h2>EXAMPLE</h2>
<pre> 1:Columbo:0:::2:Public broadcasting:1:3:1:0:0:0:::1:0:0:1:%Category%~%Genre%:50:99:10:60:0:0:0::1:0:1:1:0:0:0:0:0
 2:Schwarzenegger:0:::2:Major stations:0:0:0:0:0:0:::0:0:0:0:%Category%~%Genre%:50:99:10:10:0:0:1:1#|2#|3#|4#|5#|6#Arnold Schwarzenegger|7#|8#|9#|10#|11#|12#|13#:1:0:1:0:0:0:0:0:0
</pre> <h2>AUTHORS (man pages)</h2>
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
<p><b>epgsearch</b>(1), <b>epgsearch</b>(4)</p>
