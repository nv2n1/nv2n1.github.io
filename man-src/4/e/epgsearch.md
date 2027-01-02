---
title: "epgsearch(4)"
name: "epgsearch"
section: "4"
letter: "e"
url: "/docs/linux/man/4-epgsearch/"
description: "EPGSearch – search timers and replacement of the VDR's default schedules menu"
---

<p>EPGSearch – search timers and replacement of the VDR's default schedules menu</p> <h2>OVERVIEW</h2>
<p>Since the former <i>README</i> got overly large, this man page serves as replacement and explains some features and behaviors in detail. It's thus not really a manual, but an extended <i>README</i>.</p> <h2>CONTENT</h2>
<dl> 
<dt>1. Using variables in the directory entry of a search timer</dt> 
 
<dt>2. The format of the file <i>epgsearch.conf</i></dt> 
 
<dt>3. Description of the search process</dt> 
 
<dt>4. How do search timers work?</dt> 
 
<dt>5. How to trigger a search-timer update?</dt> 
 
<dt>6. The sources of the 'Select directory' menu</dt> 
 
<dt>7. Language-dependent commands for the EPG</dt> 
 
<dt>8. Usage from other plugins or scripts</dt> 
 
<dt>9. The SVDRP interface</dt> 
 
<dt>10. Customizing the EPG menus</dt> 
 
<dt>11. Working with the timer-conflict menu</dt> 
 
<dt>12. User-defined variables</dt> 
 
<dt>13. E-mail notifications</dt> 
 
<dt>14. The <i>conf.d</i> directory</dt> 

</dl> <h2>1. Using variables in the directory entry of a search timer</h2>
<p>When using extended EPG information, variables can be part of the directory entry of a search timer. These variables always have the syntax '%Variable%'. The name of a variable corresponds with the internal name of an extended EPG information as specified in the file <i>epgsearchcats.conf</i>; samples can be found in subdirectory <i>conf</i> of the plugin's source directory.</p>
<p>Example:</p>

<pre>    1|Category|Kind|Information,Children,Music,Series,Show,Movie,Sports|3
</pre>
<p>The category with ID 1 has the internal name 'Category'. So you could refer to it with '%Category%'. Variable names are case-insensitive.</p>
<p>Sample directory entries could look like this:</p>

<pre>    My Movies~%Category%
    Children's Movies~%category%
    %CATEGORY%~%genre%
</pre>
<p>Three more variables are available:</p>
<dl> 
<dt><b>%Title</b><b>%</b></dt> 
<dd>Substituted by the name of the event.</dd> 
<dt><b>%Subtitle</b><b>%</b></dt> 
<dd>Substituted by the short text of the event.</dd> 
<dt><b>%ChLng</b><b>%</b></dt> 
<dd>Substituted by the long name of the channel on which the event is broadcasted.</dd>
</dl>
<p>If neither '%Title%' nor '%Subtitle%' is included or part of an inserted user-defined variable, the title is always automatically appended to the directory entry once a timer is created. If 'Series recording' is set to 'yes' in the search timer, the subtitle will be automatically appended, too. So, the directory entry:</p>

<pre>    %Category%~%Genre%~%Title%~%Subtitle%
</pre>
<p>is the same as:</p>

<pre>    %Category%~%Genre%
</pre>
<p>if 'Series recording' set to 'yes'.</p>
<p><b>Attention:</b> Title and subtitle will not be appended automatically if one of the variables '%Title%' or '%Subtitle%' is part of the directory specification. This allows forming directory entries like this one:</p>

<pre>    %Category%~%Genre%~%Title%~%Episode%~%Subtitle%
</pre>
<p>Furthermore, the following search variables are available in addition:</p>
<dl> 
<dt><b>%Search</b><b>.Query%</b></dt> 
<dd>Substituted by the search term of the search timer.</dd> 
<dt><b>%Search</b><b>.Series%</b></dt> 
<dd>Substituted by 1 if the search has the 'Series recording' flag set, or 0 otherwise.</dd>
</dl>
<p>See also <b>epgsearchuservars.conf</b>(5).</p> <h2>2. The format of the file <i>epgsearch.conf</i></h2>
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

</dl> <p>See &quot;Description of the search process&quot; for how these modes control the search.</p> <dl> 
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
<p><b>Note:</b> Strings within fields must not be enclosed in quotations marks or apostrophes, even if this should be indicated in a field's description. These characters have just been inserted during compilation of this man page.</p>
<p>See also <b>epgsearch.conf</b>(5).</p> <h2>3. Description of the search process</h2>
<p>First, a temporary search text is created for each broadcast, in which title, subtitle and description are separated by '~' characters:</p>

<pre>    title~subtitle~description
</pre>
<p>Depending on the settings of 'use title', 'use subtitle' and 'use description', these components are either inserted or remain empty.</p>
<p>If 'match case' has not been set, the search text and the search term are transformed into lowercase.</p>
<p>Depending on the search mode, the search term will then be looked up in the search text:</p>
<dl> 
<dt><b>Phrase</b></dt> 
<dd>Matches if the search term is found anywhere in the search text.</dd> 
<dt><b>All words</b></dt> 
 
<dt><b>At least one word</b></dt> 
<dd>First, the search term will be split into single words; delimiters are spaces and one of the ',;|~' characters. Second, the search succeeds if at least one word, or all words, appear in the search text.</dd> 
<dt><b>Match exactly</b></dt> 
<dd>Matches if search term and search text are identical.</dd> 
<dt><b>Regular expression</b></dt> 
<dd>The search is performed with a regular expression. Two standards are supported: extended POSIX and Perl compatible regular expressions (PCRE) (see <i>INSTALL</i>). <p><b>Note</b>: Unlike in Perl, leading and trailing '/' characters are not required for the search term.</p> </dd> 
<dt><b>Fuzzy</b></dt> 
<dd>Compares the search term based upon the Levenshtein-Distance algorithm. The value of the field 'fuzzy tolerance' determines how much deviation is acceptable. <p><b>Note:</b> The search term is limited to 32 characters when using the fuzzy mode.</p> </dd>
</dl>
<p>If the search was successful so far, the other criteria (start time, duration, weekday, etc.) are checked.</p> <h2>4. How do search timers work?</h2>
<p>With each update, the plugin first sorts the search timers by timer priority (descending) and search term, before it searches for new matches of search timers. If a new match is found, a new timer will be created.</p>
<p>For series recordings, the subtitle is appended to the recording directory. Many providers deliver the subtitle just a few days before the event. If unavailable, the plugin temporarily uses date and time for the subtitle but replaces them once the subtitle has become available.</p>
<p>Start and stop times of broadcasts often vary slightly. To avoid many different timers for the same event, the plugin checks whether another timer's start and stop times only differ by a maximum of 10 minutes; if an event's duration is less than 10 minutes, the durations will be compared instead.</p>
<p>If a match is found, a present timer will be modified, else a new timer will be created; inactive timers will not be updated. Furthermore, manually adapted priority or lifetime settings will not be changed upon updates.</p>
<p>If 'action' was set to a variant of 'announce (no timer)', no timer will be created. Instead, a notification about the event will be issued: An OSD message will be displayed upon each scan, but only if there was no previous timer for the event. An e-mail will be sent according to the schedule configured if timers have been created or changed.</p> <h2>5. How to trigger a search-timer update?</h2>
<p>The update of search timers runs in a thread of its own. An update can be triggered in several ways:</p>
<dl> 
<dt><b>Periodically</b></dt> 
<dd>The search timers will be updated a few seconds after the VDR has started. Once finished, the setup option 'Update interval [min]' determines in which intervals future updates shall be done.</dd> 
<dt><b>Externally</b></dt> 
<dd>The thread observes the file '.epgsearchupdate' in the plugin's configuration directory. After executing:</dd>
</dl> 
<pre>    touch /path_to_file/.epgsearchupdate
</pre> <p>an update will be performed. This offers a simple way to trigger an update, for example when running a script.</p> <dl> 
<dt><b>Internally</b></dt> 
<dd>Calling 'Actions' » 'Trigger search timer update' or pressing 3 in the menu 'Search entries' will also trigger an update.</dd> 
<dt><b>By other plugins</b></dt> 
<dd>The service 'Epgsearch-updatesearchtimers-v1.0' can be used with the VDR's service interface by other plugins. The caller can request an OSD notification when the update has been finished.</dd>
</dl> <h2>6. The sources of the 'Select directory' menu</h2>
<p>This menu displays directories that can be used for both search timers and ordinary timers. The items displayed are collected from the following sources:</p>
<ul> <li>current recording directories</li> <li>current timer directories</li> <li>directories used in search timers</li> <li>directories specified in <i>epgsearchdirs.conf</i>, see <b>epgsearchdirs.conf</b>(5)</li> <li>entries in the VDR's <i>folders.conf</i></li>
</ul>
<p>The menu merges these directories and displays only distinct directories. The key 'yellow' allows changing the level of the directories shown. Should there be items containing EPG category variables like '%Genre%', these entries are always shown before other directories. They also do not depend on the level, but are always shown with their full directory path.</p>
<p>If this menu is called from the timer-edit menu and the selected item already contains the variables '%Title%' or %Subtitle, the timer's 'File' entry gets cleared, since title or subtitle already included in the 'Directory' item.</p>
<p>This list can also be accessed via the SVDRP command 'LSRD'.</p> <h2>7. Language-dependent commands for the EPG</h2>
<p>If you like to have a language-dependent list of commands, simply translate your present <i>epgsearchcmds.conf</i> to your preferred OSD language and store it with the filename <i>epgsearchcmds-&lt;LOC&gt;.conf</i>, where <i>&lt;LOC&gt;</i> is the locale's code from <i>i18n.c</i>:</p>

<pre>    { &quot;eng,dos&quot;,
      &quot;deu,ger&quot;,
      &quot;slv&quot;,
      &quot;ita&quot;,
      &quot;dut,nla,nld&quot;,
      &quot;por&quot;,
      &quot;fra,fre&quot;,
      &quot;nor&quot;,
      &quot;fin,smi&quot;,
      &quot;pol&quot;,
      &quot;esl,spa&quot;,
      &quot;ell,gre&quot;,
      &quot;sve,swe&quot;,
      &quot;rom,rum&quot;,
      &quot;hun&quot;,
      &quot;cat,cln&quot;,
      &quot;rus&quot;,
      &quot;hrv&quot;,
      &quot;est&quot;,
      &quot;dan&quot;
      // see the source file
      // for the complete list
    }
</pre>
<p>If more codes are listed for a language, like 'eng,dos', choose one of them.</p>
<p>If a file corresponding to the VDR's OSD language is available, it will be loaded. If no such file exists, the system will attempt to load the <i>epgsearchcmds.conf</i> file instead.</p>
<p>See also <b>epgsearchcmds.conf</b>(5).</p> <h2>8. Usage from other plugins or scripts</h2>
<p>Searching the EPG and other functionality can be used by other plugins or scripts. There are two approaches:</p> <h3>8.1. File-based (intended for use in scripts)</h3>
<p>Therefore simply create the file <i>.epgsearchrc</i> in the plugin's configuration directory with the following lines in it:</p>

<pre>    Search=the search term
    SearchMode=x  // 0 = phrase, 1 = all (default), 2 = single, 3 = exactly, 4 = regex
    ChannelNr=x   // searches on a specific channel, if present
    UseTitle=x    // 1 (default) or 0
    UseSubtitle=x // 1 (default) or 0
    UseDescr=x    // 1 (default) or 0
</pre>
<p>At startup, EPGSearch will look for this file and, if found, return the search results for the specified search. Once the search has finished, the file will be removed.</p>
<p>Later on, another search can be triggered by means of the SVDRP interface. Supposing that the key 'green' has been assigned to EPGSearch (see <b>epgsearch</b>(1), chapter 5), just call EPGSearch via <i>svdrpsend</i>:</p>

<pre>    svdrpsend HITK green
</pre>
<p>A sample script <i>recrep.sh</i> that searches for the repeats of a recording is provided in the subdirectory <i>scripts</i> of EPGSearch.</p> <h3>8.2 Via plugin interface (intended for use in plugins)</h3>
<p>A plugin can directly call two functions of EPGSearch with only some lines of code:</p>
<ul> <li>searching the EPG for some criteria and displaying the list of results</li> <li>invoking the extended timer-edit menu</li>
</ul>
<p>A quick-and-dirty sample plugin provided in the EPGSearch <i>source</i> directory (<i>vdr-epgsearchclient-0.0.1.tgz</i>) demonstrates the usage.</p> <h2>9. The SVDRP interface</h2>
<p>EPGSearch implements an SVDRP interface that can be accessed like this:</p>

<pre>    svdrpsend PLUG epgsearch LSTS
</pre>
<p>The following sections describe the commands available at the SVDRP interface.</p> <h3>9.1 Search management</h3>
<dl> 
<dt><b>LSTS</b> [<i>ID</i>]</dt> 
<dd>Lists all searches, or just the one with the supplied <i>ID</i>. The format of the returned data is the same as in <i>epgsearch.conf</i> (see above).</dd> 
<dt><b>NEWS</b> <i>settings</i></dt> 
<dd>Adds a new search. The data format of <i>settings</i> is identical to the one used in <i>epgsearch.conf</i> (see above). <p>The unique identifier (field 1) will be ignored. EPGSearch will always assign the next free identifier and reports it in the response:</p> </dd>
</dl> 
<pre>    svdrpsend PLUG epgsearch NEWS &quot;0:Sample search:::::::::&quot;
    220 HostName SVDRP VideoDiskRecorder 2.7.7; ...
    900 search 'Sample search' (with new ID 6) added
    221 HostName closing connection
</pre> 
<dl> 
<dt><b>EDIS</b> <i>parameters</i></dt> 
<dd>Modifies an existing search. The data format of <i>parameters</i> is identical to the one used in <i>epgsearch.conf</i> (see above). The identifier in field 1 specifies the search to be modified. <p><b>Note:</b> An empty field ('::') is ignored. However, the values of the fields 'search', 'directory' and 'content descriptors' will be cleared if no values have been supplied.</p> </dd> 
<dt><b>MODS</b> <i>ID</i> ON|OFF</dt> 
<dd>Turns the option 'Use as search timer' on or off.</dd> 
<dt><b>DELS</b> <i>ID</i></dt> 
<dd>Deletes the search with the supplied <i>ID</i>.</dd> 
<dt><b>SETS</b> ON|OFF</dt> 
<dd>Starts (switches 'ON') or stops (switches 'OFF') the search-timer background thread.</dd> 
<dt><b>UPDS</b> [OSD]</dt> 
<dd>Updates searches and search timers. Passing the optional keyword 'OSD' displays an OSD message once the update has finished.</dd> 
<dt><b>UPDT</b></dt> 
<dd>Reloads the file <i>epgsearch.conf</i>, for instance, after an external tool has modified it.</dd> 
<dt><b>UPDD</b></dt> 
<dd>Reloads the file <i>epgsearchdone.data</i>, for instance, after an external tool has modified it.</dd> 
<dt><b>FIND</b> &lt;parameters&gt;</dt> 
<dd>Searches the EPG for matching events. The data format of <i>parameters</i> is identical to the one used in <i>epgsearch.conf</i> (see above). <p>Returns one line per found event, formatted as the VDR's 'NEWT' command. This comprises the following fields:</p> </dd>
</dl> 
<pre>    timer    : // 1 = create new timer
    channel  : // channel number in VDR's channel list
    date     : // date on which the event starts [YYYY-MM-DD]
    begin    : // start time of the event [HHMM]
    end      : // stop  time of the event [HHMM]
    priority : // priority for recording
    lifetime : // lifetime for recording
    file     : // timer file
</pre> <p>Example:</p>

<pre>    svdrpsend PLUG epgsearch FIND &quot;0:The Rookie:::::::::&quot;
    220 HostName SVDRP VideoDiskRecorder 2.7.7; ...
    900-NEWT 1:39:2025-08-07:1753:1845:50:99:The Rookie:
    221 HostName closing connection
</pre> <p>A search result can thus instantly be used to create a timer for the corresponding event.</p>
<p><b>Note:</b> If not controlled by VPS, the date and start/stop times include the start/stop margins specified in the parameters.</p> <dl> 
<dt><b>QRYS</b> <i>ID</i>[|<i>ID</i>|...]</dt> 
<dd>Retrieves the results for a search with the supplied <i>ID</i>. Multiple IDs, separated by '|' characters, can be supplied as well. <p>Returns one line per ID, using the following format:</p> </dd>
</dl> 
<pre>    search   : // unique identifier of the corresponding search
    event    : // unique identifier of the event within the VDR's schedules
    title    : // event title, with C&lt;:&gt; characters converted to C&lt;|&gt;
    subtitle : // event subtitle, with C&lt;:&gt; characters converted to C&lt;|&gt;
    begin    : // event start in Epoch encoding (i.e., seconds since 1970-01-01 00:00 UTC)
    end      : // event stop  as Epoch encoding (i.e., seconds since 1970-01-01 00:00 UTC)
    channel  : // channel ID in VDR's internal representation (e.g., S19.2E-1-1101-28106)
    start    : // timer start in Epoch encoding; only valid if 'timer' &gt; 0
    stop     : // timer stop  in Epoch encoding; only valid if 'timer' &gt; 0
    file         : // timer file; only valid if 'timer' &gt; 0
    timer    : // 0 = no timer, 1 = active timer, ... (VDR timer flags)
</pre> <p>Example:</p>

<pre>    svdrpsend PLUG epgsearch QRYS 0
    220 HostName SVDRP VideoDiskRecorder 2.7.7; ...
    900-0:3124:The Rookie:Heartbreak:1756901400:1756903800:S19.2E-1-1011-11130:1756901280:1756904400:The Rookie~Heartbreak:1
    221 HostName closing connection
</pre> 
<dl> 
<dt><b>QRYS</b> <i>parameters</i></dt> 
<dd>Retrieves the results for a search with the given <i>parameters</i>, ignoring the unique identifier in field 1.</dd> 
<dt><b>QRYF</b> [<i>hours</i>]</dt> 
<dd>Retrieves the results for the favorites menu; see 'QRYS' for the data format of the results. The optional parameter specifies the number of hours to be inspected and defaults to 24 hours.</dd> 
<dt><b>MENU</b> [NOW|PRG|SUM]</dt> 
<dd>Invokes an EPGSearch menu or the summary of the current event:</dd>
</dl> <ul> <li>NOW – ongoing broadcasts</li> <li>PRG – schedule of the current channel</li> <li>SUM – description of the current event</li>
</ul> <p><b>Caution:</b> The menu will only be displayed if no other menu is open at that time, else the currently shown menu will be closed. Thus, this command is not fully deterministic.</p> <h3>9.2 Channel-group management</h3>
<dl> 
<dt><b>LSTC</b> [<i>name</i>]</dt> 
<dd>Lists all channel groups, or just the one with the supplied <i>name</i>. The format of the returned data is the same as in <i>epgsearchchangrps.conf</i>.</dd> 
<dt><b>NEWC</b> <i>settings</i></dt> 
<dd>Creates a new channel group. The data format of <i>settings</i> is the same as in <i>epgsearchchangrps.conf</i>.</dd> 
<dt><b>EDIC</b> <i>settings</i></dt> 
<dd>Modifies an existing channel group. The data format of <i>settings</i> is the same as in <i>epgsearchchangrps.conf</i>.</dd> 
<dt><b>RENC</b> <i>old-name</i>|<i>new-name</i></dt> 
<dd>Renames an existing channel group.</dd> 
<dt><b>DELC</b> <i>name</i></dt> 
<dd>Deletes an existing channel group.</dd>
</dl> <h3>9.3 Blacklist management</h3>
<dl> 
<dt><b>LSTB</b> [<i>ID</i>]</dt> 
<dd>Retrieves all blacklists, or just the one with the supplied <i>ID</i>. The format of the returned data is the same as in <i>epgsearchblacklists.conf</i>.</dd> 
<dt><b>NEWB</b> <i>settings</i></dt> 
<dd>Adds a new blacklist. The data format of <i>settings</i> is the same as in <i>epgsearchblacklists.conf</i>. <p>The unique identifier (field 1) will be ignored. EPGSearch will always assign the next free identifier and reports it in the response:</p> </dd>
</dl> 
<pre>    svdrpsend PLUG epgsearch NEWB &quot;0:Sample blacklist:::::::::::::::::&quot;
    220 HostName SVDRP VideoDiskRecorder 2.7.7; ...
    900 blacklist 'Sample blacklist' (with new ID 3) added
    221 HostName closing connection
</pre> 
<dl> 
<dt><b>DELB</b> <i>ID</i></dt> 
<dd>Deletes the blacklist with the supplied <i>ID</i>.</dd> 
<dt><b>EDIB</b> <i>settings</i></dt> 
<dd>Modifies an existing blacklist. The data format of <i>settings</i> is the same as in <i>epgsearchblacklists.conf</i>. The identifier in field 1 specifies the blacklist to be modified. <p><b>Note:</b> An empty field ('::') is ignored. However, the values of the fields 'search' and 'content descriptors' will be cleared if no values have been supplied.</p> </dd>
</dl> <h3>9.4 Search-template management</h3>
<dl> 
<dt><b>LSTT</b> [<i>ID</i>]</dt> 
<dd>Lists all search templates, or just the one with the passed <i>ID</i>. The format of the returned data is the same as in <i>epgsearch.conf</i> (see above).</dd> 
<dt><b>NEWT</b> <i>settings</i></dt> 
<dd>Adds a new search template. The data format of <i>settings</i> is the same as in <i>epgsearch.conf</i> (see above). <p>The value of the search identifier (field 1) will be ignored. EPGSearch will always assign the next free identifier and reports it in the response:</p> </dd>
</dl> 
<pre>    svdrpsend PLUG epgsearch NEWT &quot;0:Sample template:::::::::&quot;
    220 HostName SVDRP VideoDiskRecorder 2.7.7; ...
    900 search template 'Sample template' (with new ID 4) added
    221 HostName closing connection
</pre> 
<dl> 
<dt><b>EDIT</b> <i>settings</i></dt> 
<dd>Modifies an existing search template The data format of <i>settings</i> is the same as in <i>epgsearch.conf</i> (see above). The identifier in field 1 specifies the search template to be modified. <p><b>Note:</b> An empty field ('::') is ignored. However, the values of the fields 'search', 'directory' and 'content descriptors' will be cleared if no values have been supplied.</p> </dd> 
<dt><b>DELT</b> <i>ID</i></dt> 
<dd>Deletes the search template with the supplied <i>ID</i>.</dd> 
<dt><b>DEFT</b> [<i>ID</i>]</dt> 
<dd>Returns the ID of the default search template. When supplying an <i>ID</i>, the corresponding search template will be set as new default.</dd>
</dl> <h3>9.5 Extended EPG categories</h3>
<dl> 
<dt><b>LSTE</b> [<i>ID</i>]</dt> 
<dd>Lists the extended EPG categories defined in <i>epgsearchcats.conf</i>, or just the one with the supplied <i>ID</i>. The format of the returned data is the same as in <i>epgsearchcats.conf</i>.</dd>
</dl> <h3>9.6 Timer conflicts</h3>
<dl> 
<dt><b>LSCC</b> [REL]</dt> 
<dd>Returns the current timer conflicts. With the option 'REL', only relevant conflicts are listed. The list of results looks like the following example of two timer conflicts at a given time:</dd>
</dl> 
<pre>    1190232780:152|30|50#152#45:45|10|50#152#45
</pre> <p>1190232780 is the time of the conflict in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC). It's followed by a list of timers that have a conflict at this time.</p>
<p>'152|30|50#152#45' is the description of the first conflicting timer:</p>
<ul> <li>152 is VDR's ID of this timer as returned by the VDR's 'LSTT' command</li> <li>30 is the percentage of recording that would be done (0..100)</li> <li>'50#152#45' is the list of all timers involved in this conflict</li>
</ul> <p>'45|10|50#152#45' describes the another conflict for this point of time.</p> <h3>9.7 Miscellaneous</h3>
<dl> 
<dt><b>LSRD</b></dt> 
<dd>Lists all recording directories used in recordings, timers, search timers or that are defined in <i>epgsearchdirs.conf</i>.</dd> 
<dt><b>SETP</b> [<i>option</i>]</dt> 
<dd>Returns the current value of the supplied setup option, or a list of selected setup options with their current values. <p>The following setup options can be accessed:</p> </dd>
</dl> <ul> <li><i>ShowFavoritesMenu</i></li> <li><i>UseSearchTimers</i></li> <li><i>DefRecordingDir</i></li> <li><i>AddSubtitleToTimerMode</i></li> <li><i>DefPriority</i></li> <li><i>DefLifetime</i></li> <li><i>DefMarginStart</i></li> <li><i>DefMarginStop</i></li>
</ul>  <h2>10. Customizing the EPG menus</h2>
<p>The file <i>epgsearchmenu.conf</i> in the EPGSearch configuration directory stores the settings for customizing the EPG menus. Each line configures the display of a certain menu. The entries specify the layouts for the following menus:</p>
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
<p>For example:</p>

<pre>    MenuWhatsOnNow=%chnr%:3|%progrt2s%:5| %time% %t_status%:8|%category%:6| %title% ~ %subtitle%:35
    MenuWhatsOnNext=%chnr%:3|%time% %t_status%:8|%category%:8| %title% ~ %subtitle%:35
    MenuWhatsOnElse=%chnr%:3|%time% %t_status%:8|%category%:8| %title% ~ %subtitle%:35
    MenuSchedule=%time% %t_status%:8|%genre%:14| %title% ~ %subtitle%:35
    MenuSearchResults=%chnr%:3|%datesh% %time% %t_status%:14|%genre%:8| %title%%colon% %subtitle%:35
    MenuFavorites=%chnr%:3|%time%:6|%timespan%:7|%t_status%:14|%genre%:8| %title%%colon%%subtitle%:35
</pre>
<p>The entry 'MenuWhatsOnNow' instructs EPGSearch how to format a line for the menu 'Now': The menu's line will start with the channel number, followed by a progress bar in <i>text2skin</i> style, a single space, the start time, the timer status, the value of the EPG category named 'Category' (e.g., &quot;Movie&quot;) and, finally, the title and subtitle.</p>
<p>The values for 'MenuWhatsOnNext', 'MenuWhatsOnElse', 'MenuSchedule', 'MenuSearchResults' and 'MenuFavorites' specify the menu settings for 'Next', the menu of a user-defined time, 'Schedule', 'Search results', and 'Favorites', respectively. Without a corresponding entry, EPGSearch uses a menu's default layout.</p>
<p>The entry 'MenuSearchResults' has a special feature: If different layouts for search results are desired depending on the search, more than one menu template can be provided. For example, suppose the following entry gets added:</p>

<pre>    MenuSearchResultsTip of the Day=%chnr%:3|%time_w%:4|%t_status%:3|%genre%:10|%title%%colon% %subtitle%:35
</pre>
<p>This will result in an additional menu item 'Result menu layout' in the menu 'Edit search' that allows choosing between the menu's default template and own templates. For the example above, 'Tip of the Day' will be listed as additional option, since EPGSearch simply strips the prefix 'MenuSearchResults'. When displaying the search results, the chosen layout will be used instead of the default one.</p>
<p>The following variables exist (case ignored):</p>
<dl> 
<dt><b>%Time</b><b>%</b></dt> 
<dd>An event's start time in 'HH:MM' format.</dd> 
<dt><b>%TimeEnd</b><b>%</b></dt> 
<dd>An event's end time in 'HH:MM' format.</dd> 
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
<dd>An event's VPS status, else a space.</dd> 
<dt><b>%R_Status</b><b>%</b></dt> 
<dd>An event's running status, else a space.</dd>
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
<dd>A graphical progress bar; not available for the menu 'Search results'. The <i>VDRSymbols</i> font must be installed to display it.</dd> 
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
<p>When using characters like '~', '-' or '#' to separate items (e.g., '%Title% ~ %Subtitle%') with trailing elements being empty, EPGSearch will attempt to remove orphaned spaces and separators.</p>
<p>You should vary the tabulation-width values to fit your needs, since the look often depends on the selected skin.</p>
<p>The file <i>epgsearchmenu.conf</i> is not reloaded with every plugin call, since this is only useful when testing the configuration file itself. To activate permanent reloading the file during testing a configuration change, add the start parameter '−r' or '−−reloadmenuconf' in the VDR's start script (e.g., <i>runvdr</i>).</p>
<p>There's a sample <i>epgsearchmenu.conf</i> in the subdirectory <i>conf</i>. To quickly trying out, copy the file to the EPGSearch configuration directory (e.g., <i>/etc/vdr/plugins/epgsearch</i>).</p>
<p>To enable icons from the font <i>VDRSymbols</i>, simply put the line:</p>

<pre>    WarEagleIcons=1
</pre>
<p>into <i>epgsearchmenu.conf</i>. The font <i>VDRSymbols</i> is available at &lt;http://andreas.vdr-developer.org/fonts/download.html&gt;.</p>
<p><b>Note:</b> Once a file <i>epgsearchmenu.conf</i> is present and includes an entry for a certain menu, the default settings for displaying this menu are ignored.</p>
<p>See also <b>epgsearchmenu.conf</b>(5).</p> <h2>11. Working with the timer-conflict menu</h2>
<p>If a conflict is detected within the periodic background conflict check, an an OSD message will notify about this conflict. Pressing 'OK' will raise a menu that displays all relevant conflicts. This menu can also be opened in EPGSearch navigating to 'Search entries' » 'Actions' » 'Timer conflict check'.</p>
<p>Besides the relevant conflicts (relevance is controlled via the setup options of EPGSearch), conflicts not classified as important may have been detected as well. Pressing 'Show all' will display the complete list. The title of the timer-conflict menu will always displays the number of relevant conflicts and the total number.</p>
<p>The list first displays the time when a conflict appears, followed by all timers that will be affected. Each timer entry includes the channel number and name, the timer's priority, and the percentage of how much of the event will be recorded. Finally, the timer's file entry is displayed.</p>
<p>Selecting a timer's entry and pressing 'OK' or invoking 'Details' opens a new menu that displays all concurrent timers. This menu allows resolving the conflict by:</p>
<ul> <li>searching for the repeat of an event</li> <li>disabling or deleting a timer</li> <li>changing the timers' start or stop time, or alternatively its priority</li> <li>executing other commands on this timer</li>
</ul>
<p>An entry of this menu consists of the '&gt;' character to indicate an active timer, the channel number, the start and stop times, the priority, the number of the device that will be used for recording (or 'C' for a conflict) and the timer's file entry. Pressing 'OK' on a timer entry will show its event description, if present.</p>
<p>When returning from this menu, the conflict-overview menu will be updated to see if a conflict was really resolved. Some changes of a timer in the conflict-details menu (like modifying start/stop times or deleting a timer) will also bring up the updated conflict-overview menu.</p>
<p><b>Note:</b> A &quot;hidden&quot; setup option 'ConflCheckCmd' allows executing a command for each timer causing a conflict. This command must directly be entered in the VDR's <i>setup.conf</i> like this:</p>

<pre>    epgsearch.ConflCheckCmd = system(your_script_handling_the_conflict.sh, any_arguments like %Timer.File%)
</pre>

<p>Please refer to &quot;12.3 Calling a system command&quot; below for the possible arguments.</p>
<p>The command is evaluated for each timer causing a conflict whenever an automatic conflict check is performed. The command will not be evaluated when invoking the conflict check though the OSD.</p>
<p>As an example for its purpose, this mechanism could be employed for forwarding a timer to another VDR machine in case of a conflict.</p> <h2>12. User-defined variables</h2>
<p>Own variables can be used wherever variables are supported, like the default recording directory for manually created timers, the recording directory of a search timer, or in customized EPG menus. They are defined in the file <i>epgsearchuservars.conf</i>.</p>
<p>A variable has the syntax '%VariableName%'. Its name can comprise all alphanumeric characters, but no spaces or other special characters.</p>
<p>Examples for possible names:</p>

<pre>    %Series%
    %DocuVar1%
    %ThemesSubtitleDate%
</pre>
<p>Variable names are case-insensitive.</p> <h3>12.1 Assignment</h3>
<p>Variables always get assigned strings whose spaces are retained. This is illustrated by the following examples:</p>

<pre>    %Series%=New series~Thrillers
</pre>
<p>The variable '%Series%' will be assigned the string &quot;New series~Thrillers&quot;. This can be used arbitrarily:</p>

<pre>    %Path%=%Series%
</pre>
<p>The variable '%Path%' gets the content of the variable '%Series%' assigned.</p>

<pre>    %Path%=%Series%~Lost
</pre>
<p>The variable '%Path%' contains the string &quot;New series~Thrillers~Lost&quot;.</p> <h3>12.2 Conditional assignment</h3>
<p>Simple if-then-else constructs for assignments are supported by means of conditional expressions '<i>if</i> ? <i>then</i> : <i>else</i>'. Conditional expressions cannot contain strings, only variables; spaces are ignored.</p>

<pre>    %Foo%=Other
    %Variable%=%Path% ? %Path% : %Foo%
</pre>
<p>For the ternary operator '?:', the expression '%Path% ?' means &quot;path not empty?&quot;. If this is true, '%Variable%' gets assigned the content of '%Path%', else the content of '%Foo%'.</p>
<p>Other checks are supported as well:</p> <dl> 
<dt>== equal</dt> 
 
<dt>!= not equal</dt> 

</dl> 
<p>Thus, for example:</p>

<pre>    %Variable%=%Path%!=5 ? %Path% : %Foo%
</pre>
<p>The condition '%Path%!=5 ?' means &quot;is '%Path%' not equal 5?&quot;.</p>
<p>Comparing variables is also feasible:</p>

<pre>    %Five%=5
    %Variable%=%Path%!=%Five% ? %Path% : %Foo%
</pre> <h3>12.3 Calling a system command</h3>
<p>External commands can be called during variable evaluation as well. The returned string will be assigned to the respective variable:</p>

<pre>    %UserVar%=system(&lt;script-name&gt;[, &lt;parameters&gt;])
</pre>
<p>Calls the script <i>script-name</i> with the parameters supplied by the optional list 'parameters'. Such a parameter can be an arbitrary expression, optionally containing other variables, but no system call or conditional expression.</p>
<p>Example:</p>

<pre>    %Result%=system(/usr/local/bin/my-script.sh, -t %Title% -s %Subtitle% -u %MyOtherVar%)
</pre>
<p>Variables used as parameters will be enclosed in single quotes (apostrophes), if needed.</p>
<p>The script should return a string <b>without line feeds</b>, since their removal may cause undesired results. If the script does not return anything, an empty string will be assigned to the variable '%Result%'.</p> <h3>12.4 Calling a TCP service</h3>
<p>A TCP service can be called with the following syntax:</p>

<pre>    %Result%=connect(&lt;address&gt;, &lt;port&gt;, [&lt;data&gt;])
</pre>
<p>This will connect to 'address' through the given 'port' and pass the optional 'data'. The parameter 'address' can be an IP address or the domain name of a TCP service. The result returned by the service must be terminated <b>with a</b> <b>line feed</b>.</p> <h3>12.5 Length of arguments</h3>
<p>When passing values to the connect or system command, it can be helpful to have the length of an argument for simple parsing. The length can be retrieved by:</p>

<pre>    %Result%=length(&lt;any arguments&gt;)
</pre>
<p>Example:</p>

<pre>    %TitleLength%=length(%title%)
</pre> <h3>12.6 Other variables</h3>
<p>Refer to the section &quot;Customizing the EPG menus&quot; for a list of built-in variables. Furthermore, every variable defined in <i>epgsearchcats.conf</i> can be used; see <b>epgsearchcats.conf</b>(5).</p> <h3>12.7 Examples</h3>
<pre>    # Weekday, Date, Time
    %DateStr%=%time_w% %date% %time%
    # Themes or Subtitle or Date
    %SubtitleDate%=%Subtitle% ? %Subtitle% : %DateStr%
    %ThemesSubtitleDate%=%Themes% ? %Themes% : %SubtitleDate%
    # Calls a script to get a recording path
    %DocuScript%=system(docu.pl, -t %Title% -s %Subtitle% -e %Episode% -th %Themes% -c %Category% -g %Genre%)
    %Docu%=%DocuScript%
</pre> <h2>13. E-mail notifications</h2>
<p>EPGSearch can send e-mail notifications when timers get added, modified, or removed by the search-timer thread, or when timer conflicts have been detected.</p> <h3>13.1 Setting up e-mail notifications</h3>
<p>First, copy the script <i>sendEmail.pl</i> to the place where executables are located (e.g., <i>/usr/local/bin</i>) and configure the e-mail accounts in the setup. Press 'Test' to check if sending and receiving e-mails works. A message like 'Email successfully sent' should appear at the end of the output.</p>
<p>The content of the e-mails is defined by the files:</p>
<dl> 
<dt><b><i>epgsearchupdmail.templ</i></b><b></b></dt> 
<dd>Template for the notification of search-timer updates.</dd> 
<dt><b><i>epgsearchconflmail.templ</i></b><b></b></dt> 
<dd>Template for the notification of timer conflicts.</dd>
</dl>
<p>Sample files are included in the <i>conf</i> directory. Copy them to the EPGSearch configuration directory (e.g., <i>/etc/vdr/plugins/epgsearch</i>) and adapt them as needed.</p> <h3>13.2 Customizing the notification e-mails</h3>
<p>The content of the e-mails can be customized in many ways. E-mails can contain plain text or HTML (see the sample <i>conf/epgsearchupdmail-html.templ</i>).</p>
<p><i>13.2.1 Update-notification e-mails</i></p>
<p>For an update-notification e-mail, the following sections must be defined:</p>
<dl> 
<dt><b>Subject</b></dt> 
<dd>The term to be used as e-mail subject.</dd> 
<dt><b>MailBody</b></dt> 
<dd>The body of the e-mail. Variables control which information to be inserted at which location within the body text. <p>The variable '%Update.NewTimers%' inserts the list of new timers. Likewise, the variables '%Update.ModTimers%', '%Update.DelTimers%', and '%Update.NewEvents%' insert the list of changed or deleted timers and event announcements. Their appearance is controlled by the sections 'Timer' and 'Event'.</p> </dd> 
<dt><b>Timer</b></dt> 
<dd>Template for the representation of an individual timer. This section is used to format a timer within a timer list, like in '%Update.NewTimers%'.</dd> 
<dt><b>Event</b></dt> 
<dd>Template for the representation of an individual event. This section is used to format an event within an event list, like in '%Update.NewEvents%'.</dd>
</dl>
<p>All sections are optional. If, for instance, not using event notifications, both the sections '%Update.NewEvents%' in the mail body and the 'Event' template can be dropped. Nevertheless, the section 'MailBody' must remain.</p>
<p>Each section is enclosed with a pseudo XML tag. Their spelling is not case-sensitive.</p>
<p>13.2.1.1 Section 'MailBody'</p>
<p>The following variables can be used in the section 'MailBody':</p>
<dl> 
<dt><b>%Update</b><b>.NewTimers%</b></dt> 
<dd>Will be replaced with the list of new timers created with this update. The timers are formatted as defined in the section 'Timer'.</dd> 
<dt><b>%Update</b><b>.CountNewTimers%</b></dt> 
<dd>The number of new timers.</dd> 
<dt><b>%Update</b><b>.ModTimers%</b></dt> 
<dd>Same as '%Update.NewTimers%', but for the modified timers.</dd> 
<dt><b>%Update</b><b>.CountModTimers%</b></dt> 
<dd>The number of modified timers.</dd> 
<dt><b>%Update</b><b>.DelTimers%</b></dt> 
<dd>Same as '%Update.NewTimers%', but for the deleted timers. <p><b>Note:</b> A deleted timer possibly has no event assigned to it. In such a case, all event variables within the 'Timer' section will be substituted by an empty string.</p> </dd> 
<dt><b>%Update</b><b>.CountDelTimers%</b></dt> 
<dd>The number of deleted timers.</dd> 
<dt><b>%Update</b><b>.NewEvents%</b></dt> 
<dd>Will be replaced with the list of events to be announced. These events result from search timers with the action 'Announce by mail'. The events are formatted as defined in the section 'Event'.</dd> 
<dt><b>%Update</b><b>.CountNewEvents%</b></dt> 
<dd>The number of new events.</dd> 
<dt><b>%DateNow</b><b>%</b></dt> 
<dd>The current date in 'DD.MM.YY' format.</dd> 
<dt><b>%DateShNow</b><b>%</b></dt> 
<dd>The current date in 'DD.MM' format.</dd> 
<dt><b>%TimeNow</b><b>%</b></dt> 
<dd>Current time in 'HH:MM' format.</dd> 
<dt><b>%Colon</b><b>%</b></dt> 
<dd>The ':' character.</dd>
</dl>
<p>13.2.1.2 Section 'Timer'</p>
<p>The following variables can be used in the section 'Timer':</p>
<dl> 
<dt><b>%Timer</b><b>.Date%</b></dt> 
<dd>The start date of the timer.</dd> 
<dt><b>%Timer</b><b>.Start%</b></dt> 
<dd>A timer's start time.</dd> 
<dt><b>%Timer</b><b>.Stop%</b></dt> 
<dd>A timer's stop time.</dd> 
<dt><b>%Timer</b><b>.File%</b></dt> 
<dd>A timer's recording directory.</dd> 
<dt><b>%Timer</b><b>.ChNr%</b></dt> 
<dd>A timer's channel number.</dd> 
<dt><b>%Timer</b><b>.ChSh%</b></dt> 
<dd>The short name of a timer's channel.</dd> 
<dt><b>%Timer</b><b>.ChLng%</b></dt> 
<dd>The long name of a timer's channel.</dd> 
<dt><b>%Timer</b><b>.Search%</b></dt> 
<dd>The search term that created a timer.</dd> 
<dt><b>%Timer</b><b>.SearchID%</b></dt> 
<dd>The identifier of the search that created a timer.</dd> 
<dt><b>%Timer</b><b>.LiveID%</b></dt> 
<dd>A timer's identifier as used in the front end <i>live</i>.</dd> 
<dt><b>%Timer</b><b>.ModReason%</b></dt> 
<dd>The reason for a timer modification in plain text.</dd> 
<dt><b>%&lt;Event Variable&gt;%</b></dt> 
<dd>See &quot;10. Customizing the EPG menus&quot;.</dd> 
<dt><b>%&lt;EPG Category&gt;%</b></dt> 
<dd>An event's value of the respective EPG category as specified in <i>epgsearchcats.conf</i>, like '%Genre%' or '%Category%'.</dd> 
<dt><b>%&lt;User Variable&gt;%</b></dt> 
<dd>See &quot;12. User-defined variables&quot;.</dd>
</dl>
<p>13.2.1.3 Section 'Event'</p>
<p>The following variables can be used in the section 'Event':</p>
<dl> 
<dt><b>%Search</b><b>%</b></dt> 
<dd>The search term that triggered the event.</dd> 
<dt><b>%SearchID</b><b>%</b></dt> 
<dd>The identifier of the search that triggered the event.</dd> 
<dt><b>%&lt;Event Variable&gt;%</b></dt> 
<dd>See &quot;10. Customizing the EPG menus&quot;.</dd> 
<dt><b>%&lt;EPG Category&gt;%</b></dt> 
<dd>An event's value of the respective EPG category as specified in <i>epgsearchcats.conf</i>, like '%Genre%' or '%Category%'.</dd> 
<dt><b>%&lt;User Variable&gt;%</b></dt> 
<dd>See &quot;12. User-defined variables&quot;.</dd>
</dl>
<p><i>13.2.2 Conflict-notification e-mails</i></p>
<p>For a conflict-notification e-mail, the following sections exist:</p>
<dl> 
<dt><b>Subject</b></dt> 
<dd>The term to be used as e-mail subject.</dd> 
<dt><b>MailBody</b></dt> 
<dd>The body of the e-mail. Variables control which information to be inserted at which location within the body text. <p>The variable '%Conflict.Conflicts%' inserts the list of conflicting times. The conflicts are formatted as defined in the section 'ConflictsAt'.</p> <p><b>Note:</b> More than just one timer conflict can occur for the same time.</p> </dd> 
<dt><b>ConflictsAt</b></dt> 
<dd>Template for the representation of the time at which one or more conflicts have occurred.</dd> 
<dt><b>ConflTimer</b></dt> 
<dd>The description of a conflicting timer.</dd>
</dl>
<p>13.2.2.1 Section 'MailBody'</p>
<p>The following variables can be used in the section 'MailBody':</p>
<dl> 
<dt><b>%Conflict</b><b>.Count%</b></dt> 
<dd>The number of all timer conflicts, including both relevant and irrelevant conflicts.</dd> 
<dt><b>%Conflict</b><b>.Conflicts%</b></dt> 
<dd>The list of times with conflicting timers.</dd>
</dl>
<p>13.2.2.2 Section 'ConflictsAt'</p>
<p>The following variables can be used in the section 'ConflictsAt':</p>
<dl> 
<dt><b>%Conflict</b><b>.Date%</b></dt> 
<dd>The date of the conflict.</dd> 
<dt><b>%Conflict</b><b>.Time%</b></dt> 
<dd>The time of the conflict.</dd> 
<dt><b>%Conflict</b><b>.ConflTimers%</b></dt> 
<dd>The list of conflicting timers for this time.</dd>
</dl>
<p>13.2.2.3 Section 'ConflictTimer'</p>
<p>The section 'ConflictTimer' can use the same variables as the section 'Timer' in an update e-mail (see above).</p> <h2>14. The <i>conf.d</i> directory</h2>
<p>EPGSearch supports a configuration mechanism well-known in Linux. This applies to the settings of the following configuration files:</p>
<ul> <li><i>epgsearchuservars.conf</i></li> <li><i>epgsearchdirs.conf</i></li> <li><i>epgsearchmenu.conf</i></li> <li><i>epgsearchcats.conf</i></li>
</ul>
<p>Their settings also be provided by a single file with arbitrary name in the subdirectory <i>conf.d</i> in the plugin's configuration directory (e.g., <i>/etc/vdr/plugins/epgsearch/conf.d</i>). This allows quickly testing different setups by just exchanging files instead of editing them. The format of files within <i>conf.d</i> is:</p>

<pre>    [&lt;section name&gt;]
    &lt;settings&gt;
    ...
    [&lt;section name&gt;]
    &lt;settings&gt;
    ...
</pre>
<p>A 'section name' is one of the following keywords:</p>
<ul> <li><i>epgsearchuservars</i></li> <li><i>epgsearchdirs</i></li> <li><i>epgsearchmenu</i></li> <li><i>epgsearchcats</i></li>
</ul>
<p>The format of 'settings' is the same as in the corresponding configuration file. Comments beginning with a '#' character and blank lines are both allowed.</p>
<p>At startup, EPGSearch first reads its &quot;regular&quot; configuration files and then inspects the <i>conf.d</i> subdirectory. Variables already defined in other files can be overwritten, although this is signaled with a warning in the EPGSearch log file.</p> <h2>AUTOREN (Man-Pages)</h2>
<p>Ursprünglich erstellt von Mike Constabel &lt;epgsearch (at) constabel (dot) net&gt;.</p>
<p>Überarbeitet und an die aktuellen Features von EPGSearch adaptiert durch die derzeitigen Maintainer.</p> <h2>PROJEKTSEITE</h2>
<p>Das Plugin wird als Projekt auf GitHub geführt:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/&gt;</p> <h2>FEHLER MELDEN</h2>
<p>Fehlerberichte sowie Feature-Anfragen können über den Bugtracker des Projekts eingespeist werden:</p>
<p>&lt;https://github.com/vdr-projects/vdr-plugin-epgsearch/issues/&gt;</p> <h2>COPYRIGHT und LIZENZ</h2>
<p>Copyright © 2004-2010 Christian Wieninger</p>
<p>Copyright © 2011-2025 TomJoad (VDR-Portal) et al.</p>
<p>Dieses Programm ist freie Software. Sie können es unter den Bedingungen der GNU General Public License, wie von der Free Software Foundation veröffentlicht, weitergeben und/oder modifizieren, entweder gemäß Version 2 der Lizenz oder (nach Ihrer Option) jeder späteren Version.</p>
<p>Die Veröffentlichung dieses Programms erfolgt in der Hoffnung, dass es Ihnen von Nutzen sein wird, aber OHNE IRGENDEINE GARANTIE, sogar ohne die implizite Garantie der MARKTREIFE oder der VERWENDBARKEIT FÜR EINEN BESTIMMTEN ZWECK. Details finden Sie in der GNU General Public License.</p>
<p>Sie sollten ein Exemplar der GNU General Public License zusammen mit diesem Programm erhalten haben. Falls nicht, schreiben Sie an die Free Software Foundation, Inc. 59 Temple Place, Suite 330, Boston, MA 02111-1307, USA. Oder rufen Sie in Ihrem Browser &lt;https://www.gnu.org/licenses/old-licenses/gpl-2.0.html&gt; auf.</p>
<p>Der ursprüngliche Autor kann über cwieninger@gmx.de erreicht werden.</p>
<p>Die aktuellen Maintainer können über die Projektseite auf GitHub (siehe oben) erreicht werden.</p>
<p>Der MD5-Code ist abgeleitet aus dem Message-Digest-Algorithmus MD5 von RSA Data Security, Inc.</p> <h2>SIEHE AUCH</h2>
<p><b>epgsearch</b>(1), <b>epgsearchblacklists.conf</b>(5), <b>epgsearchcats.conf</b>(5), <b>epgsearchchangrps.conf</b>(5), <b>epgsearchcmds.conf</b>(5), <b>epgsearchdirs.conf</b>(5), <b>epgsearchdone.data</b>(5), <b>epgsearchmenu.conf</b>(5), <b>epgsearchswitchtimer.conf</b>(5), <b>epgsearchuservars.conf</b>(5)</p>
