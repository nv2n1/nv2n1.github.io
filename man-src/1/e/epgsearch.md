---
title: "epgsearch(1)"
name: "epgsearch"
section: "1"
letter: "e"
url: "/docs/linux/man/1-epgsearch/"
description: "EPGSearch – search timers and replacement of the VDR's default schedules menu"
---

<p>EPGSearch – search timers and replacement of the VDR's default schedules menu</p> <h2>OVERVIEW</h2>
<p>EPGSearch can be used as a replacement for the default schedules menu. It looks rather the same, but adds some additional functions:</p>
<ul> <li>The main menu can be configured to replace the VDR's default schedule by an extended program guide.</li> <li>The program guide allows switching between the next and the current events.</li> <li>In addition to displaying current and next events, the program guide allows viewing the events for up to four user-defined times, as well as configurable favorites.</li> <li>Shifting the time displayed in the program guide by key press (e.g., by 30 minutes).</li> <li>Progress bar in the program guide for current and next events.</li> <li>Built-in commands allow, amongst others, looking for repeats of events or create search timers for them. Own commands can be added as well, for example, to set up VDRAdmin auto-timers.</li> <li>Searching the EPG: Create reusable queries, which can also be used as search timers.</li> <li>Search timer: Background search for matching events and creation of respective timers (similar to VDRAdmin's auto-timers) or just notification via OSD.</li> <li>Support of content descriptors and extended EPG information for search timers.</li> <li>Avoiding multiple recordings of the same event:</li>
</ul> <dl> 
<dt>– timer preview</dt> 
 
<dt>– recognition of broken recordings</dt> 
 
<dt>– fuzzy event comparison</dt> 

</dl> 
<ul> <li>Extension of the timer-edit menu with a directory item, flexible selection of weekdays, and subtitle (&quot;episode name&quot;) completion.</li> <li>Background check for timer conflicts in combination with a timer-conflict manager.</li> <li>Notification of detected timer conflicts via OSD messages.</li> <li>Detailed information of timer conflicts and suuport for resolving them.</li> <li>E-mail notifications about search-timer updates and timer conflicts.</li>
</ul>
<p>Parts of the sources are based on the <i>Repeating-EPG</i> patch from Gerhard Steiner, who authorized their use. Thanks for his work!</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>−f</b> <i>file</i>, <b>−−svdrpsendcmd</b>=<i>file</i></dt> 
<dd>The path to <i>svdrpsend</i> for external SVDRP communication. As internal communication will be used by default, this option is usually not required.</dd> 
<dt><b>−c</b> <i>path</i>, <b>−−config</b>=<i>path</i></dt> 
<dd>Specifies a specific directory for all EPGSearch configuration files (defaults to <i>&lt;plugins configuration directory&gt;/epgsearch</i>).</dd> 
<dt><b>−l</b> <i>file</i>, <b>−−logfile</b>=<i>file</i></dt> 
<dd>Specifies a specific log file for EPGSearch. Default log file is <i>epgsearch.log</i> in the EPGSearch configuration directory.</dd> 
<dt>-<b>v</b> <i>n</i>, <b>−−verbose</b>=<i>n</i></dt> 
<dd>Verbose level for the log file. Value 0 means no logging. Other values are 1 (general messages), 2 (detailed messages), 3 (for debugging purposes).</dd> 
<dt><b>−r</b>, <b>−−reloadmenuconf</b></dt> 
<dd>Reload <i>epgsearchmenu.conf</i> with each plugin call within the OSD. This can be useful when testing customized menu layouts.</dd> 
<dt><b>−m</b> <i>file</i>, <b>−−mailcmd</b>=<i>file</i></dt> 
<dd>External command to be used for e-mail delivery. The default uses <i>sendEmail.pl</i>. When using a different command or script, make sure that it has the same parameter interface as <i>sendEmail.pl</i>.</dd>
</dl> <h2>CONTENT</h2>
<dl> 
<dt>1. Description</dt> 

</dl> <dl> 
<dt>1.1 Menu 'Commands'</dt> 
 
<dt>1.2 Menu 'Search'</dt> 

</dl> <dl> 
<dt>1.2.1 Menu 'Edit search'</dt> 
 
<dt>1.2.2 Menu 'Search results'</dt> 

</dl> 
<dl> 
<dt>1.3 Extended 'Now' and 'Next'</dt> 
 
<dt>1.4 Menu 'Setup'</dt> 

</dl> <dl> 
<dt>1.4.1 General</dt> 
 
<dt>1.4.2 EPG menus</dt> 
 
<dt>1.4.3 User-defined EPG times</dt> 
 
<dt>1.4.4 Timer programming</dt> 
 
<dt>1.4.5 Search and search timers</dt> 
 
<dt>1.4.6 Timer conflict checking</dt> 
 
<dt>1.4.7 E-mail notification</dt> 

</dl>  
<dl> 
<dt>2. Search timers</dt> 

</dl> <dl> 
<dt>2.1 Avoiding repeats in detail</dt> 
 
<dt>2.2 How do we compare two events?</dt> 
 
<dt>2.3 How and when do we compare?</dt> 

</dl> <dl> 
<dt>2.3.1 How to use it?</dt> 
 
<dt>2.3.3 If it does not work correctly</dt> 

</dl>  
<dl> 
<dt>3. Usage from other plugins or scripts</dt> 
 
<dt>4. Using extended EPG info</dt> 
 
<dt>5. Replacing the standard schedule menu</dt> 
 
<dt>6. Add-ons</dt> 

</dl> <h2>1. Description</h2>
<p>At first glance, EPGSearch looks like the schedules menu entry of the VDR. Pressing the key 0 toggles the bottom color keys for accessing additional functions (the default assignment of the color keys can be adjusted by setup).</p> <h3>1.1 Menu Commands</h3>
<p>This menu displays commands that can be executed on the current item. There are eight built-in commands:</p>
<dl> 
<dt><b>Repeats</b></dt> 
<dd>Searches for events with same title.</dd> 
<dt><b>Record</b></dt> 
<dd>Creates a timer for recording the event.</dd> 
<dt><b>Switch</b></dt> 
<dd>Switches to the channel broadcasting the event.</dd> 
<dt><b>Create search</b></dt> 
<dd>Switches to the search menu, adding a new search with the name of the current event (to avoid entering the name manually).</dd> 
<dt><b>Search in recordings</b></dt> 
<dd>Search the recordings for an event with the same name.</dd> 
<dt><b>Mark as 'already recorded'?</b></dt> 
<dd>Adds the selected event to the file <i>epgsearchdone.data</i> and instructs EPGSearch to avoid recording this event if the related search timer is set to 'avoid repeats'. An already created timer will be automatically removed with the next search-timer update.</dd> 
<dt><b>Add/Remove to/from switch list?</b></dt> 
<dd>Controls the switch list. If an event is in the switch list, EPGSearch will announce it and switch to the event before it starts. Call 'Search' » 'Actions' » 'Switch list' for accessing the entire switch list.</dd> 
<dt><b>Create blacklist</b></dt> 
<dd>A blacklist is used to ignore events when using search timers. A search timer can be set up to ignore events from arbitrary blacklists.</dd>
</dl>
<p>You can add your own commands to this menu by editing the file <i>epgsearchcmds.conf</i> in the EPGSearch configuration directory. There's a sample configuration file with some exemplary commands (see directory <i>scripts</i>, taken from 'vdr-wiki.de' – thanks to the authors).</p>
<p>The format of the file is the same as VDR's <i>commands.conf</i> or <i>reccmds.conf</i>; also see <b>epgsearchcmds.conf</b>(5).</p>
<p>When a command is executed, the following parameters are provided:</p>
<dl> 
<dt><b>$1</b><b></b></dt> 
<dd>Title of the EPG entry.</dd> 
<dt><b>$2</b><b></b></dt> 
<dd>Start time of the EPG entry in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC), like in the shutdown script.</dd> 
<dt><b>$3</b><b></b></dt> 
<dd>Stop time of the EPG entry in <i>Epoch</i> encoding (i.e., seconds since 1970-01-01 00:00 UTC).</dd> 
<dt><b>$4</b><b></b></dt> 
<dd>Channel number of the EPG entry.</dd> 
<dt><b>$5</b><b></b></dt> 
<dd>Long channel name of the EPG entry.</dd> 
<dt><b>$6</b><b></b></dt> 
<dd>Subtitle of the EPG entry, or an empty string if not present.</dd>
</dl>
<p>To execute a command from the main menu, you can also press its associated number without opening the commands menu.</p> <h3>1.2 Menu 'Search'</h3>
<p>This menu allows adding, editing, deleting and executing own queries on the EPG. The usage and behavior is like the VDR's timer menu.</p>
<p><i>1.2.1 Menu </i><i>'Edit search'</i></p>
<p>Most things in this menu are quite clear. Thus, only some notes on selected elements:</p>
<dl> 
<dt><b>Search term</b></dt> 
<dd>The term to search for. If you like to search for several words, separate them by blanks. Leaving this empty (combined with search mode 'phrase'), will match anything. This is, for example, useful when searching for all EPG entries that start within a span of time on a specific channel. <p>Using key 'blue', you can also select a template for the new search. If one of the templates is set to default, new searches will automatically get the settings of the default template.</p> <p><b>Note:</b> Fuzzy searching is limited to 32 characters!</p> </dd> 
<dt><b>Search mode</b></dt> 
<dd>A search can be performed in several flavors:</dd>
</dl> <dl> 
<dt><i>Phrase</i></dt> 
<dd>Searches for the expression within the EPG.</dd> 
<dt><i>All words</i></dt> 
<dd>Requires that each word of the expression occurs in the EPG item.</dd> 
<dt><i>At least one word</i></dt> 
<dd>Requires that at least one word of the expression occurs in the EPG item.</dd> 
<dt><i>Match exactly</i></dt> 
<dd>Requires that the search term exactly matches the found title, subtitle or description. This is particularly helpful for short titles, like &quot;ALF&quot;.</dd> 
<dt><i>Regular expression</i></dt> 
<dd>A regular expression serves as search term. Enclosing '/' characters are not required. <p>If the plugin's <i>Makefile</i> has automatic configuration enabled (no '#' before 'AUTOCONFIG = 1'), Perl-compatible regular expressions (PCRE) will be used by default; this requires <i>libpcre</i> or <i>libpcre2</i> being installed. Alternatively, POSIX-extended regular expressions featuring approximate matching will be employed, which requires <i>libtre</i> on your machine.</p> <p>Without automatic configuration, simply edit the <i>Makefile</i> and change '#REGEXLIB = pcre2' to 'REGEXLIB = pcre2', adapt the regular-expression library to the one desired, and recompile the plugin. The required library must possibly be installed beforehand using the machine's packet manager.</p> </dd> 
<dt><i>Fuzzy</i></dt> 
<dd>Compares the search term based upon the Levenshtein-Distance algorithm. The value of 'Tolerance' determines how much deviation is acceptable.</dd>
</dl> <p>See also &quot;Description of the search process&quot; in <b>epgsearch</b>(4).</p> <dl> 
<dt><b>Use content descriptors</b></dt> 
<dd>Some providers deliver content descriptors in their EPGs, like 'movie/drama', 'sports', and so forth. Such descriptors, which are available since VDR 1.7.11, can be included in a search. Multiple selection is possible, for which the matching scheme is configurable per search. <p>All selected descriptors must match by default (AND operator). However, you can choose that just one matching descriptor will be sufficient (OR operator). As similar content descriptors are arranged into groups, you can alternatively define that one match per used group will be sufficient (OR operator within a group, AND operator across groups).</p> <p>Furthermore, special characteristics of events (like original language, black &amp; white) are hosted in a distinct group that deviates from this similarity scheme. You can specifically define for this group whether all selected descriptors must match (defaults to AND operator) or just one of them (OR operator).</p> </dd> 
<dt><b>Use extended EPG info</b></dt> 
<dd>Only available if configured, see 'Using extended EPG info' below.</dd> 
<dt><b>Category matching mode</b></dt> 
<dd>By default, all selected categories must be present in the EPG and match the specified values. Selecting 'all except missing categories' prevents an event from being excluded from the search results simply because a selected category is not present in the EPG. Alternatively, you can specify 'at least one category', in which case matching a single category will be sufficient. <p><b>Caution:</b> Using an alternate matching mode without other sufficiently limiting criteria could flood the timers.</p> </dd> 
<dt><b>Use channel</b></dt> 
<dd>Search only for events in the given channel interval, channel group, or free-to-air (FTA) channels only. <p>Channel groups (e.g., sport channels or Pay-TV channels) can be managed with a submenu invoked with key 'blue'.</p> <p><b>Attention:</b> Please check the range settings of your search timers after changing the sequence of the channels!</p> </dd> 
<dt><b>Use day of week</b></dt> 
<dd>Besides the weekdays, you can also create a user-defined selection to search, for instance, only on Mondays and Fridays. <p>You'll find the user-defined selection after the list of weekdays ('So.', 'Mo.', ..., 'Sa.'). Press key 'red' for creating or changing the selection.</p> </dd> 
<dt><b>Use blacklists</b></dt> 
<dd>Blacklists allow excluding unwanted events. Select only global lists or one, more or all blacklists here. If any search result is also contained in one of the selected blacklists, it will be skipped.</dd> 
<dt><b>Use in favorites menu</b></dt> 
<dd>Only available if turned on in setup. With this option, you can mark a search to be used in the favorites menu. The search results of all such searches are listed in the favorites menu.</dd> 
<dt><b>Result menu layout</b></dt> 
<dd>Only available if you have defined more than one menu template for search results in <i>epgsearchmenu.conf</i>. This option is used to assign a different menu layout for the search results of this search.</dd> 
<dt><b>Use as search timer</b></dt> 
<dd>If set to 'yes', the plugin will run background scans of the EPG in certain intervals and add a timer if there is a match (you must have activated 'Use search timers' in the setup). If set to 'user-defined', one can specify a time span with the key 'blue' during which the search timer shall be active.</dd> 
<dt><b>Action</b></dt> 
<dd>The default action is creating a timer for each search result. But you can also choose to simply announce the found event via OSD as soon as it is found or to automatically switch to the event before it starts. It's also possible to get an announcement via OSD before the event starts and to switch to its channel with key 'OK'. Further available is 'Announce by mail' and 'inactive record'.</dd> 
<dt><b>Series recording</b></dt> 
<dd>If set to 'yes', the recordings will be stored in a folder with the title as name of the series, and each recording will receive the subtitle as episode name. If unavailable, the date and time of the broadcast will be used instead.</dd> 
<dt><b>Directory</b></dt> 
<dd>Here you can assign a directory in which the recording shall be stored, like 'SciFi'. Use the key 'blue' to select directory entries already used in other search entries. The list can further be extended by entries in the file <i>epgsearchdirs.conf</i>, one directory per line without the preceding path of the video directory; also see <b>epgsearch</b>(4). <p>If your provider delivers extended EPG information, you can also use variables like '%Genre%' or '%Category%' in the directory entry. These will be replaced with the event's respective EPG information once a timer gets created.</p> <p>See also &quot;Using variables in the directory entry of a search timer&quot; in <b>epgsearch</b>(4).</p> </dd> 
<dt><b>Delete recordings after ... days</b></dt> 
<dd>Some recordings should only be kept for a few days, like news. With this feature, you can instruct EPGSearch to delete them automatically after a chosen number of days.</dd> 
<dt><b>Pause when ... recordings exist</b></dt> 
<dd>If the given number of recordings exists, EPGSearch will not create further timers. After deleting one or more of these recordings, new timers will be generated again.</dd> 
<dt><b>Avoid repeats</b></dt> 
<dd>If you don't want to record repeats, this feature tries to check if an event was already programmed or recorded and then skips it. Please refer to the section &quot;Avoiding repeats in detail&quot; below before using it.</dd> 
<dt><b>Allowed repeats</b></dt> 
<dd>If you like to accept a certain number of repeats, you can specify their number here.</dd> 
<dt><b>Only repeats within ... days</b></dt> 
<dd>Specify the number of days during which a repeat must follow its first broadcast. A value of 0 means no restriction.</dd> 
<dt><b>Compare title</b></dt> 
<dd>When comparing events, specify whether the title shall be considered.</dd> 
<dt><b>Compare subtitle</b></dt> 
<dd>When comparing events, specify whether the subtitle shall be considered. With 'yes', EPGSearch will classify two events only as equal if their subtitles match and are not empty. <p>With 'allow empty', two events may be equal if both subtitles are empty. Normally you would choose 'no' in this case.</p> </dd> 
<dt><b>Compare description</b></dt> 
<dd>When comparing events, specify whether the description shall be considered. <p>Before comparing two descriptions, all parts looking like category values will be removed; the remaining texts will be compared with each other. If the percentage of similarity regarding the Levenshtein-Distance algorithm complies with the value of the next option, the descriptions will be considered equal.</p> </dd> 
<dt><b>Min. match in %</b></dt> 
<dd>The needed minimum match of descriptions in percent.</dd> 
<dt><b>Compare date</b></dt> 
<dd>Sometimes a broadcast is repeated many times within some period (day, week, month, etc.), but the repeats cannot be distinguished based on the EPG contents. So, the only available information is its time. To use this for comparison, select the appropriate period.</dd> 
<dt><b>Compare categories</b></dt> 
<dd>With the button 'Setup' you can also specify which categories should be compared. As with subtitles, an event is different if it has no corresponding category value.</dd> 
<dt><b>Priority, lifetime, margins for start and stop</b></dt> 
<dd>Each search timer can have its own settings for these parameters. Defaults can be adjusted in the plugin's setup.</dd> 
<dt><b>VPS</b></dt> 
<dd>If set to 'yes', VPS will be used if activated in VDR's setup menu and if the broadcasting provides VPS information.</dd> 
<dt><b>Auto delete</b></dt> 
<dd>For automatically deleting a search timer if one of the following conditions is met:</dd>
</dl> <ul> <li>after ... recordings</li> <li>after ... days after the first recording</li>
</ul> <p>Only complete recordings will be counted. The deletion will be executed directly after the respective recording was completed.</p> <p>To toggle the flag 'Use as search timer' without editing the search entry, you can use the key 2. This will call directly the second command of the command menu.</p>
<p><i>1.2.2 Menu </i><i>'Search results'</i></p>
<p>This menu displays the search results. A 'T' lets you know that there is already a timer for the event. A 't' indicates that there's only a partial timer for it, as in standard schedules menu.</p> <h3>1.3 Extended 'Now' and 'Next'</h3>
<p>The setup allows adding up to four additional times for extending the button 'green', like 'afternoon', 'prime time', or 'late night'. As past times are skipped, you won't get 'afternoon' in the evening. However, if a user-defined time lies less than 20 hours in the future, the menu for the next day will be displayed.</p>
<p>You can shift the currently displayed time in this menu back and forth by pressing 'FRew' or 'FFwd'. If you don't have these keys on your remote control, you can access this function by pressing 0 to toggle the buttons 'green' and 'yellow' to '&lt;&lt;' and '&gt;&gt;'. Toggling can be adjusted by setup.</p>
<p>You can also have a progress bar displayed in 'Now' and 'Next'.</p>
<p>Furthermore, you can enable a favorites menu in the setup. By enabling 'Use in favorites menu', you can configure a search to display the results as favorites. This menu displays events within (by default) the next 24 hours in chronological order.</p> <h3>1.4 Menu 'Setup'</h3>
<p><i>1.4.1 General</i></p>
<dl> 
<dt><b>Hide main menu entry</b></dt> 
<dd>This hides the main menu entry 'Search'. <p><b>Attention:</b> If the plugin is assigned to key 'green', hiding the plugin will give you VDR's standard schedule menu. See below how to avoid this.</p> </dd> 
<dt><b>Main menu entry</b></dt> 
<dd>If not hidden, the name of main menu entry can be set here. Default is 'Program guide'. <p><b>Note:</b> When changing the default name, the main menu entry no longer depends on the OSD language. Clearing or reverting to the default name restores the language mapping again.</p> </dd> 
<dt><b>Start menu</b></dt> 
<dd>Select 'Schedules' or 'Now' as start menu.</dd>
</dl>
<p><i>1.4.2 EPG menus</i></p>
<dl> 
<dt><b>OK key</b></dt> 
<dd>Choose here the behavior of key 'OK'. You can use it to display the summary or to switch to the corresponding channel. <p><b>Note:</b> The function of key 'blue' ('Switch', 'Info', or 'Search') depends on this setting.</p> </dd> 
<dt><b>Red key</b></dt> 
<dd>Select if you like to have 'Record' (default) or 'Commands' as assignment for key 'red'.</dd> 
<dt><b>Blue key</b></dt> 
<dd>Select if you like to have 'Switch' (default) or 'Search' as assignment for key 'blue'.</dd> 
<dt><b>Show progress in 'Now'</b></dt> 
<dd>Allows displaying a progress bar in the menu 'Now' that shows the already elapsed time of the current broadcast.</dd> 
<dt><b>Show channel numbers</b></dt> 
<dd>Select this if you like to have a leading channel number before each item in the EPG menus.</dd> 
<dt><b>Show channel separators</b></dt> 
<dd>Select this if you like to have separators between channel groups in the menu 'Overview - Now' and its mate menus.</dd> 
<dt><b>Show day separators</b></dt> 
<dd>Select this if you like to have a separator between broadcasts on different days in the 'Schedule' menu.</dd> 
<dt><b>Show radio channels</b></dt> 
<dd>Allows to get radio channels listed.</dd> 
<dt><b>Limit channels from 1 to</b></dt> 
<dd>If you have a large channel set, you can speed up things when you limit the displayed channels with this setting. Use 0 to disable the limit. If the current channel is above the limit, the limit is ignored, and all channels will be displayed again.</dd> 
<dt><b>'One press' timer creation</b></dt> 
<dd>If set to 'yes', a timer will immediately be created when pressing 'Record', else the timer-edit menu will be displayed.</dd> 
<dt><b>Show channels without EPG</b></dt> 
<dd>Display channels without EPG to allow switching or creating a timer.</dd> 
<dt><b>Time interval for 'FRew' / 'FFwd' [min]</b></dt> 
<dd>In the menus 'Now' and 'Next' as well as the menus with user-defined times, the displayed point in time can be shifted by pressing 'FRew' and 'FFwd' on the remote control. Adjust the number of minutes to jump here.</dd> 
<dt><b>Toggle Green/Yellow</b></dt> 
<dd>Set this to 'yes' if you don't have 'FRew' and 'FFwd' on your remote control. When pressing 0 in respective menus, this toggles the assignment of the color keys and assigns, for example, '&lt;&lt;' and '&gt;&gt;' to 'green' and 'yellow'.</dd> 
<dt><b>Show favorites menu</b></dt> 
<dd>The favorites menu can display a list of your favorite broadcasts. Enable this if you want an additional menu besides 'Now' and 'Next'. You can choose between displaying this menu before or after the menus with user-defined times. Any search can be used as a favorite; you only have to set the option 'Use in favorites menu' when editing a search.</dd> 
<dt><b>for the next ... hours</b></dt> 
<dd>This value lets you adjust the time span for displaying the favorites.</dd>
</dl>
<p><i>1.4.3 User-defined EPG times</i></p>
<dl> 
<dt><b>Use user-defined time 1..4</b></dt> 
<dd>Add up to four user-defined times to 'Now' and 'Next'.</dd> 
<dt><b>Description</b></dt> 
<dd>Name of the user-defined time, like 'Afternoon', 'Prime time', or 'Late night'.</dd> 
<dt><b>Time</b></dt> 
<dd>The time at which the user-defined span of time starts.</dd>
</dl>
<p><i>1.4.4 Timer programming</i></p>
<dl> 
<dt><b>Use VDR's timer edit menu</b></dt> 
<dd>When programming a standard timer, EPGSearch uses an extended menu that also offers a destination directory, distinct weekday selection and subtitle completion. If you are using a patched version of the VDR that also provides an extended timer edit menu and prefer using this one rather than the one of EPGSearch, set this option to 'yes'.</dd> 
<dt><b>Default recording directory</b></dt> 
<dd>This entry will be used in standard timer programming as default directory. You can also use EPG category variables, like 'Movies~%Category%~%Genre%'. When the timer edit menu is launched, EPGSearch attempts to replace all variables with the values found in the description of the event. If not all variables could be replaced, the directory entry remains empty.</dd> 
<dt><b>Add episode to manual timers</b></dt> 
<dd>When manually creating a timer, EPGSearch can automatically append the subtitle to the timer's filename. This will store the recording in a directory named like the title, using the subtitle as episode name. <p>Choose here whether or how this should be done: based on the length of the event, 'smart' attempts to determine whether a subtitle would make sense as an episode name. If the event is longer than 80 minutes, no episode name is added.</p> </dd> 
<dt><b>Default timer check method</b></dt> 
<dd>Manual timers can be checked for EPG changes. Here you can set up the default check method for each channel. The following methods exist:</dd>
</dl> <dl> 
<dt><i>No check</i></dt> 
 
<dt><i>By event ID</i></dt> 
<dd>Checks by an event ID supplied by the channel provider.</dd> 
<dt><i>By channel and time</i></dt> 
<dd>Checks by matching the duration.</dd>
</dl> <p>Not all channels provide a proper event ID. That's why you can set up the default for each channel. When programming a manual timer, this default is used in EPS-Search's own timer edit menu.</p> <p><i>1.4.5 Search and search timers</i></p>
<dl> 
<dt><b>Use search timers</b></dt> 
<dd>If 'yes', the plugin runs background scans of the EPG and adds timers if matching entries are found. This applies only to searches marked with 'Use as search timer'. <p>Search timers will always be created locally, even if another default host has been set up for recording.</p> </dd> 
<dt><b>Update interval</b></dt> 
<dd>The update interval of the background scan for search timers in minutes.</dd> 
<dt><b>SVDRP port</b></dt> 
<dd>For VDR versions through 1.7.14, the default SVDRP port was 2001. Starting with VDR 1.7.15, the port changed to 6419. If you want to use a port other than the default, enter its number here to get the search timers working.</dd> 
<dt><b>Delay internal threads</b></dt> 
<dd>The start of the search-timer update thread and the subsequent conflict check can be delayed after 'VDR Ready' between 0..300 seconds (defaulting to 10 seconds).</dd> 
<dt><b>Priority, lifetime, margin at start/stop</b></dt> 
<dd>Define the respective default values for newly created search timers.</dd> 
<dt><b>Allowed errors</b></dt> 
<dd>Allowed errors before a recording is marked as incomplete (available since VDR 2.5.4).</dd> 
<dt><b>No announcements when replaying</b></dt> 
<dd>Suppress event announcements while a replay is in progress.</dd> 
<dt><b>Recreate timers after deletion</b></dt> 
<dd>EPGSearch remembers by default which timers already had been created by search timers and will not recreate them if they were removed. Select 'yes' for disabling this behavior.</dd> 
<dt><b>Check if EPG exists for ... [h]</b></dt> 
<dd>If you get EPG content from external providers, the download may fail and thus some recordings be skipped because of the missing EPG. With this function one can check if EPG content exists for the given number of hours. A value of 0 disables the check.</dd> 
<dt><b>Warn by OSD</b></dt> 
<dd>Set this to 'yes' to receive warnings via OSD.</dd> 
<dt><b>Warn by mail</b></dt> 
<dd>Set this to 'yes' to receive warning by e-mail. Please configure the e-mail account in 'Email notification'.</dd> 
<dt><b>Channel group to check</b></dt> 
<dd>Select the channel group to check. It must have been created beforehand in 'Channel groups'.</dd> 
<dt><b>Limit timer creation [d]</b></dt> 
<dd>Limits the creation of timers to a time span in days. A value of 0 disables the limitation.</dd> 
<dt><b>Ignore PayTV channels</b></dt> 
<dd>Set this to 'yes' if you don't want to include events from PayTV channels when searching for a repeat.</dd> 
<dt><b>Search templates</b></dt> 
<dd>Here you can manage search templates that can be used when creating new searches and search timers.</dd> 
<dt><b>Blacklists</b></dt> 
<dd>Here you can manage blacklists that can be used to discard unwanted events within a search. <p>A blacklist can also be marked as global. Since the default setting of a search timer for 'Use blacklists' is 'only global', this is a simple way to exclude unwanted events from all search timers.</p> <p><b>But:</b> If 'Use blacklists' has been set to 'none' for a search timer, blacklists are not considered. Furthermore, searching for repeats from within the OSD will ignore the blacklists.</p> </dd> 
<dt><b>Channel groups</b></dt> 
<dd>Here you can set up channel groups (e.g., Sport channels, PayTV channels) that can be used as criterion in searches. The same can be done in the menu 'Edit search'.</dd>
</dl>
<p><b>Important:</b> If your EPG is retrieved from external sources, make sure that search-timer updates are disabled while the EPG is updated. The reason for this is that EPGSearch will remove timers without events assigned to them. This situation can exist while the new EPG is fed into the VDR.</p>
<p>A simple way to disable search-timer updates is using the SVDRP command 'SETS' in the EPG update script:</p>

<pre>    svdrpsend PLUG epgsearch SETS off
    perform-epg-updates
    svdrpsend PLUG epgsearch SETS on
</pre>
<p><i>1.4.6 Timer conflict checking</i></p>
<dl> 
<dt><b>Ignore below priority</b></dt> 
<dd>If a timer should fail with a priority below the given value, you won't get an OSD notification, and the conflict will be classified as irrelevant in the conflicts overview.</dd> 
<dt><b>Ignore conflict duration less ... min.</b></dt> 
<dd>If a conflict should only cover the given minutes, you won't get an OSD notification, and the conflict will be classified as irrelevant in the conflicts overview.</dd> 
<dt><b>Only check within next ... days</b></dt> 
<dd>Here you can specify the range of days that should be used for the conflict check.</dd> 
<dt><b>Check also remote conflicts</b></dt> 
<dd>If SVDRP peering is active and set to 'yes', conflicts for remote timers will be checked as well. This requires that the plugin EPGSearch is active on the remote host, too. Default is 'no'.</dd> 
<dt><b>After each timer programming</b></dt> 
<dd>This performs a conflict check after each manual timer programming and issues an OSD message if the new or modified timer should be involved in a conflict.</dd> 
<dt><b>When a recording starts</b></dt> 
<dd>Set this to 'yes' if the conflict check should be performed when a recording starts. In case of a conflict, an OSD notification will be issued immediately. However, the message will only be displayed if the conflict lies within the next two hours.</dd> 
<dt><b>After each search timer update</b></dt> 
<dd>Specify here if you want to run a conflict check after each search timer update. If set to 'no', the settings below take effect.</dd> 
<dt><b>Every ... minutes</b></dt> 
<dd>Specifies the cycle for performing conflict checks in the background. Relevant conflicts will be notified via OSD. A value of 0 disables this feature.</dd> 
<dt><b>If conflicts within next ... minutes</b></dt> 
<dd>If a conflict should be detected within the given interval, the subsequently specified check cycle shall be used.</dd>
</dl> <dl> 
<dt><b>Every ... minutes</b></dt> 
<dd>This allows a more frequent conflict check and OSD notification if a conflict should appear within the given time.</dd>
</dl> 
<dl> 
<dt><b>Avoid notification when replaying</b></dt> 
<dd>Set this to 'yes' if you don't want to get OSD notifications about conflicts while replaying some video. Nevertheless, notifications will be displayed if the first upcoming conflict is within the next two hours.</dd>
</dl>
<p>Please also consider &quot;Working with the timer-conflict menu&quot; in <b>epgsearch</b>(4).</p>
<p><i>1.4.7 E-mail notification</i></p>
<p>Please make sure that <i>sendEmail.pl</i> is in a directory of $PATH and that <i>epgsearchupdmail.templ</i> and <i>epgsearchconflmail.templ</i> exist in the configuration directory of EPGSearch.</p>
<dl> 
<dt><b>Search timer notification</b></dt> 
<dd>Enable this if you want to get an e-mail notification as soon as the search timer background thread has:</dd>
</dl> <dl> 
<dt>• created a new timer</dt> 
 
<dt>• modified an existing timer</dt> 
 
<dt>• deleted a void timer resulting from EPG changes or user actions</dt> 

</dl> <p>In addition, 'Use search timers' must be activated in the search-timer setup.</p> <dl> 
<dt><b>Time between mails [h]</b></dt> 
<dd>For search timer notifications, this specifies the minimum distance in hours between notification e-mails. Once this time has elapsed, a new e-mail will be sent after the next search-timer update. A value of 0 will cause immediate e-mail delivery.</dd> 
<dt><b>Timer conflict notification</b></dt> 
<dd>Enable this to get an e-mail notification about timer conflicts. The notification will only include relevant conflicts as specified in the timer conflict setup. EPGSearch will only send a new notification if the current conflicts have encountered a change. <p><b>Note:</b> This requires 'After each search timer update' or 'every ... minutes' to be activated in the conflict-check settings.</p> </dd> 
<dt><b>Send to</b></dt> 
<dd>The full (!) e-mail address of the recipient. <p><b>Note:</b> Some providers (like Arcor) don't allow identical e-mail addresses for sender and recipient.</p> </dd> 
<dt><b>Mail method</b></dt> 
<dd>You can choose between:</dd>
</dl> <dl> 
<dt><i>sendEmail.pl</i></dt> 
<dd>A simple script shipped with EPGSearch that allows e-mail delivery also on systems without a configured mail server. The script should be located within a directory of $PATH.</dd> 
<dt><i>sendmail</i></dt> 
<dd>Requires a properly configured e-mail system.</dd>
</dl> 
<dl> 
<dt><b>Email address</b></dt> 
<dd>The full(!) e-email address of the account to be used for sending the notifications.</dd> 
<dt><b>SMTP server</b></dt> 
<dd>The name of your SMTP server to be used for sending the notifications.</dd> 
<dt><b>Use SMTP authentication</b></dt> 
<dd>Select 'yes' if your account needs authentication to send e-mails.</dd> 
<dt><b>AUTH user</b></dt> 
<dd>Specify your account's username if the account requires authentication.</dd> 
<dt><b>AUTH password</b></dt> 
<dd>Specify your account's password if the account requires authentication. <p><b>Caution:</b> The password is saved as plain text. You must make sure that the system is secure and no VDR configuration files are accessible for unauthorized people.</p> </dd>
</dl>
<p>After the account setup, check with 'Test' that all works as intended. If using <i>sendEmail.pl</i> for e-mail delivery, the test output should end with something like 'Email sent successfully'. No test function is available for <i>sendmail</i>.</p>
<p>Please also consider &quot;E-mail notifications&quot; in <b>epgsearch</b>(4).</p> <h2>2. Search timers</h2>
<p>The search timers are rather the same as VDRAdmin's auto-timers but need no external software. When creating a search, you can designate it as search timer. The plugin then scans EPG entries in certain update intervals in the background (see 'Update interval') and creates timers if matching entries are found. If you don't want a new timer to be created, but only want to be notified about the event, select 'Announce by OSD'.</p>
<p>Since these search timers are quite useful for television series, you can set the option 'Series recording' in a search. This will result in timers whose recordings are stored in a folder with the title as name of the series, and each recording will receive the subtitle as episode name. If unavailable, the date and time of the broadcast will be used instead.</p>
<p>To use search timers, you also must activate them in the plugin's setup. Also edit the SVDRP port if you are not using the default 2001.</p>
<p>If you want to trigger a background scan manually simply execute:</p>

<pre>    touch /etc/vdr/plugins/epgsearch/.epgsearchupdate
</pre>
<p>This command can also be part of your shutdown script. However, a delay of several seconds should be appended to give the plugin sufficient time for finishing the scan.</p>
<p>For more info about search timers, please refer to <b>epgsearch</b>(4), sections &quot;Description of the search process&quot; and &quot;How do Search Timers work?&quot;.</p> <h3>2.1 Avoiding repeats in detail</h3>
<p>Preventing multiple recordings of a broadcast only by setting respective search criteria is not feasible all the time. This section explains the feature 'Avoid repeats' for a search timer.</p>
<p>The feature 'Avoid repeats' thus checks before creating a timer whether the same broadcast has already been recorded in the past or whether a timer for recording the same broadcast (but not the same event!) already exists. In this case, no new timer for the event will be created.</p> <h3>2.2 How do we compare two events?</h3>
<p>For checking whether two events are the same, a search timer offers many options. You can choose whether to compare the title, subtitle, description or extended EPG categories within the description of an event with the respective properties of another event.</p>
<p>This comparison is always case-sensitive and covers the whole term. But an event's description is an exception to this: First, all text within the description that looks like an extended category entry, like 'Rating: tip', will be eliminated. Such an extended category entry is a line of text starting with up to 40 characters, followed by a ':' character, and ending with at most 60 further characters. The reason for this filtering is that some extended categories, like the rating of an event, are often not part of the repeated event's description anymore.</p>
<p>The resulting text will then be compared by length. If the difference exceeds 90 percent, the description of the two events is considered different. Otherwise, the Levenshtein-Distance-Algorithm (LD) will be applied, which performs a fuzzy text comparison. We accept the description of the events as equal if LD yields a match of more than 90 percent.</p>
<p>Since LD is quite run-time intensive (complexity <i>O(mn)</i>), you should not choose 'Compare summary' as the only criterion but always combine it with other criteria.</p> <h3>2.3 How and when do we compare?</h3>
<p>As already mentioned, each search-timer update checks search timers with this feature for recordings in the past or an already existing timer for the same event. To remember past recordings, EPGSearch stores their information in the file <i>epgsearchdone.data</i>. You can inspect the contents of this file by calling 'Show recordings done' in the 'Actions' of the 'Search entries' menu. This file only stores information about recordings that are complete, that is, which started and stopped in time. A broken recording will hence not be stored in this file and EPGSearch will automatically attempt to record the next repeat, if there is any.</p>
<p>Since VDR 2.5.4, recordings with errors are not stored, too. If you would like to allow a certain number of errors, you can raise the value of 'Allowed errors' accordingly.</p>
<p><i>2.3.1 How to use it?</i></p>
<p>As you can see, the whole feature depends on the quality of the EPG. After creating such a search timer, you should first check if it behaves as intended. Therefore, the menu 'Search results' has an additional mode for the key 'blue', called 'Timer preview'. This preview shows which timers the next update would create. Existing timers are labeled with 'T', future timers with 'P'.</p>
<p><b>Hint:</b> If the programming results in a conflict, simply disable the conflicting timer in the menu 'Timers'. The next search timer update will attempt to program a different timer for the same event, if one should exist.</p>
<p><i>2.3.3 If it does not work correctly</i></p>
<p>To gain better insight of whether or why a timer was programmed or not when using this feature, a log file was introduced. When starting EPGSearch with a log level of 2 or above ('−v 2'), supplemental information will be recorded in the file <i>epgsearch.log</i>. Also refer to the command-line options above.</p> <h2>3. Usage from other plugins or scripts</h2>
<p>See <b>epgsearch</b>(4).</p> <h2>4. Using extended EPG information</h2>
<p>Some EPG providers deliver supplemental EPG information, like the kind of event, the video and audio format, cast, etc. in the content summary.</p>
<p><b>Note:</b> This is different from the content descriptors specified in DIN EN 300 468, Table 18. These are delivered as supplemental data and are supported since VDR 1.7.11. However, not all providers supply such data or use correct descriptors. The approach of &quot;extended EPG information&quot; thus attempts to extract such information from the content summary.</p>
<p>Using tools like <i>tvmovie2vdr</i> or <i>epg4vdr</i>, EPG content like this can be imported into the VDR. Such information allows, for instance, creating a search for finding all tips of the day broadcasted in 16:9 format quite easily. For this purpose, EPGSearch scans the summary of an event for lines starting with the names of categories, followed by ':' and a space, that have one or more values set in the search timer. The search is case-sensitive for both the category name and its values.</p>
<p>To use this kind of information in search timers, appropriate settings must have been made in the file <i>epgsearchcats.conf</i> in the EPGSearch configuration directory. Lines within this file have the following format:</p>

<pre>    ID|category name[,format]|name in menu|values|search mode
</pre>
<p>A line's fields have the following meaning:</p>
<dl> 
<dt><b>1 – Unique identifier (ID)</b></dt> 
<dd>Integer with a positive value. <p><b>Caution:</b> Changing the identifier later on will require updating the search timers!</p> </dd> 
<dt>2 – <b>Category name</b></dt> 
<dd>String with the EPG category's name as delivered by the EPG provider, like 'Genre'. <p>If an optional 'format' is supplied, the category value will be interpreted as integer and formatted as specified by the format string (see 'man printf' for applicable format strings).</p> </dd> 
<dt>3 – <b>Name in menus</b></dt> 
<dd>String with the EPG category's name for display in EPGSearch menus.</dd> 
<dt>4 – <b>Values</b></dt> 
<dd>String with an optional, comma-separated list of values for the EPG category.</dd> 
<dt>5 – <b>Search mode</b></dt> 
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

</dl>  
<p>Sample files for <i>epgsearchcats.conf</i> can be found in the directory <i>conf</i> of EPGSearch. Quite often, copying the one that fits best as <i>epgsearchcats.conf</i> to the EPGSearch configuration directory and making some minor adjustments might be sufficient. Then just restart the VDR and open a search timer's edit menu for making use of the EPG categories.</p>
<p>Since setting up a new <i>epgsearchcats.conf</i> is quite a lot of work, EPGSearch comes with the small tool <i>createcats</i> that does the biggest part of the job. It should have been installed to the directory of the VDR. Simply run:</p>

<pre>    createcats &lt;path_to&gt;/epg.data
</pre>
<p>The tool scans the existing EPG information and attempts to extract the extended information. The result is a new file <i>epgsearchcats.conf</i>, which still needs to be edited because not everything will be exactly right. Then copy the file to the plugin's configuration directory.</p>
<p>See <b>createcats</b>(1) for further information on how to use it.</p> <h2>5. Replacing the standard schedule menu</h2>
<p>To use this plugin as a replacement for the VDR's default menu 'Schedules' invoked by the key 'green', simply insert the line:</p>

<pre>    Green @epgsearch
</pre>
<p>into <i>keymacros.conf</i>. If you don't like to have the plugin's 'Program guide' appearing in the main menu, this menu entry can be hidden in the setup.</p> <h2>6. Add-ons</h2>
<p>EPGSearch includes two additional small plugins. Both require an installed EPGSearch (but EPGSearch can be hidden in the main menu):</p>
<dl> 
<dt><b><i>epgsearchonly</i></b><b></b></dt> 
<dd>If just the search feature and/or search timers are needed, or a distinct main-menu entry for the search feature is desired, this plugin does the job. It creates a main-menu entry 'Quick search' that instantly calls the EPGSearch menu 'Edit search'. <p>Activation in the VDR start script with '−Pepgsearchonly'.</p> </dd> 
<dt><b><i>conflictcheckonly</i></b><b></b></dt> 
<dd>The timer-conflict check can also have a main-menu entry of its own for instantly opening the EPGSearch menu 'Timer conflicts'. A setup option allows displaying the results of the last check directly from its main-menu entry. <p>Activation in the VDR start script with '−Pconflictcheckonly'.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b><i>epgsearch.conf</i></b><b></b></dt> 
<dd>Contains the search timers; see <b>epgsearch.conf</b>(5).</dd> 
<dt><b><i>epgsearchblacklists.conf</i></b><b></b></dt> 
<dd>Contains the blacklists; See <b>epgsearchblacklists.conf</b>(5).</dd> 
<dt><b><i>epgsearchcats.conf</i></b><b></b></dt> 
<dd>Contains the categories for the extended EPG information; see <b>epgsearchcats.conf</b>(5).</dd> 
<dt><b><i>epgsearchchangrps.conf</i></b><b></b></dt> 
<dd>Defines the channel groups; see <b>epgsearchchangrps.conf</b>(5).</dd> 
<dt><b><i>epgsearchcmds.conf</i></b><b></b></dt> 
<dd>Contains commands similar to those of the file <i>commands.conf</i> that can be applied to EPG entries; see <b>epgsearchcmds.conf</b>(5).</dd> 
<dt><b><i>epgsearchdirs.conf</i></b><b></b></dt> 
<dd>Contains predefined paths that can be selected while editing a search timer; see <b>epgsearchdirs.conf</b>(5).</dd> 
<dt><b><i>epgsearchdone.data</i></b><b></b></dt> 
<dd>Stores data about successfully recorded search timers; see <b>epgsearchdone.data</b>(5).</dd> 
<dt><b><i>epgsearchmenu.conf</i></b><b></b></dt> 
<dd>Defines the layouts of selected OSD menus; see <b>epgsearchmenu.conf</b>(5).</dd> 
<dt><b><i>epgsearchswitchtimers.conf</i></b><b></b></dt> 
<dd>Contains the switch timers; see <b>epgsearchswitchtimer.conf</b>(5).</dd> 
<dt><b><i>epgsearchtemplates.conf</i></b><b></b></dt> 
<dd>Contains templates for search timers; see <b>epgsearchtemplates.conf</b>(5).</dd> 
<dt><b><i>epgsearchuservars.conf</i></b><b></b></dt> 
<dd>Provides user-defined variables; see <b>epgsearchuservars.conf</b>(5).</dd>
</dl> <h2>NOTES</h2>
<p>A detailed description of the plugin's internal functions can be found in <b>epgsearch</b>(4).</p> <h2>AUTHORS (man pages)</h2>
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
<p><b>epgsearch</b>(4), <b>epgsearch.conf</b>(5), <b>epgsearchblacklists.conf</b>(5), <b>epgsearchcats.conf</b>(5), <b>epgsearchchangrps.conf</b>(5), <b>epgsearchcmds.conf</b>(5), <b>epgsearchdirs.conf</b>(5), <b>epgsearchdone.data</b>(5), <b>epgsearchmenu.conf</b>(5), <b>epgsearchswitchtimer.conf</b>(5), <b>epgsearchuservars.conf</b>(5)</p>
