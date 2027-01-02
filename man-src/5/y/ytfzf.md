---
title: "ytfzf(5)"
name: "ytfzf"
section: "5"
letter: "y"
url: "/docs/linux/man/5-ytfzf/"
description: "ytfzf – the configuration file for ytfzf."
---

<p>ytfzf – the configuration file for <b>ytfzf</b>.</p>
 <h2>SYNOPSIS</h2>
<pre><code>~/.config/ytfzf/conf.sh</code></pre><h2>DESCRIPTION</h2>
<p>The configuration file is a <i>.sh</i> file and can be used as such. The file can be completely empty and <b>ytfzf</b> will still work with the default settings. The options should be set as environment variables and functions.</p>
 <h2>CONFIGURATION FILES</h2>
<p>Configuration files are stored in <i>$XDG_CONFIG_HOME/ytfzf (or $HOME/.config/ytfzf)</i>.</p>
 <h3>conf.sh</h3>
<p>A shell script that gets sourced into ytfzf when ytfzf is run.</p>
 <h3>subscriptions</h3>
<p>A file that is a list of links to youtube channel's video page, such as:</p> <pre><i>https://www.youtube.com/channel/UCtMVHI3AJD4Qk4hcbZnI9ZQ</i>
</pre> <p>Each link should be separated by a new line.</p>
<p>If a channel appears similar to &quot;https://www.youtube.com/c/SomeOrdinaryGamers&quot;, run <br/> ytfzf --channel-link=&quot;https://www.youtube.com/c/SomeOrdinaryGamers&quot; <br/> Before adding it to your subscriptions file</p>
<p>A comment can be created by having '#comment' on its own line or after a link. For example:</p> <pre><i>link-to-channel</i>
#comment
<i>link-to-channel</i> #best channel
</pre>  <h3>scrapers</h3>
<p>A folder that contains executable files that scrape websites See CUSTOM SCRAPERS for more information</p>

 <h2>CONFIGURATION OPTIONS</h2> <h3>VARIABLES</h3>
<p>conf.sh is used mainly for setting variables for <b>ytfzf</b>. If a variable has no default, that means it is set to an empty string. <br/> To set a variable in conf.sh be sure to use <br/> variable_name=&quot;value&quot; <br/> leave out the $ at the start of the variable name.</p>

<p>Files and directories</p> 
<dl> 
<dt>$<b>cache_dir</b></dt> 
<dd>The directory to store cache files in. <br/> It is highly recommended to only change this if $__is_submenu is 0, or funky things could happen <br/> <i>default:</i> $XDG_CACHE_HOME/ytfzf (or $HOME/.cache/ytfzf)  </dd> 
<dt>$<b>hist_file</b></dt> 
<dd>The file to write watch history to if $enable_hist is 1 <br/> It is highly recommended to only change this if $__is_submenu is 0, or funky things could happen <br/> <i>default:</i> $cache_dir/watch_hist  </dd> 
<dt>$<b>search_hist_file</b></dt> 
<dd>The file to write search history to if $enable_search_hist is 1 <br/> <i>default:</i> $cache_dir/search_hist  </dd>
</dl> 
<p>How to play the selected videos.</p>
 
<dl> 
<dt>$<b>is_detach</b></dt> 
<dd>Whether or not to detach the video player from the terminal. <br/> <i>default:</i> 0  </dd> 
<dt>$<b>is_audio_only</b></dt> 
<dd>Whether or not to only play audio. <br/> <i>default:</i> 0  </dd> 
<dt>$<b>url_handler</b></dt> 
<dd>The function/programs to handle the selected videos <br/> It is recommended to not set this variable directly, but rather to use the command load_url_handler <br/> See URL handlers for a list of built-in url handlers <i>default:</i> multimedia_player  </dd> 
<dt>$<b>yt_video_link_domain</b></dt> 
<dd>The domain to play youtube videos from (does not apply to odysee and peertube or youtube playlists) <br/> If left blank, the value will be whatever invidious instance ytfzf chose <br/> <i>default:</i> https://www.youtube.com  </dd> 
<dt>$<b>info_to_print</b></dt> 
<dd>The information to print instead of playing a video. The available options for this variable are:</dd>
</dl> <dl> 
<dt><i>L</i> | <i>l</i> | <i>link</i></dt> 
<dd>Print the URL of the selected videos.</dd> 
<dt><i>VJ</i> | <i>vj</i> | <i>video-json</i></dt> 
<dd>Prints the json of the selected videos.</dd> 
<dt><i>J</i> | <i>j</i> | <i>json</i></dt> 
<dd>Prints the json of all the videos in the search results.</dd> 
<dt><i>F</i> | <i>f</i> | <i>format</i></dt> 
<dd>Prints the video format being used.</dd> 
<dt><i>R</i> | <i>r</i> | <i>raw</i></dt> 
<dd>Prints the data of the selected videos, as appears in the menu.</dd>
</dl> 
<dl> 
<dt>$<b>info_wait_action</b></dt> 
<dd>The action to do when $info_wait is 1. <br/> Valid actions:</dd>
</dl> <dl> 
<dt><i>q</i></dt> 
<dd>quit (will go back to menu, if $is_loop is 1).</dd> 
<dt><i>Q</i></dt> 
<dd>quit regardless if loop is enabled or not.</dd> 
<dt><i>m</i></dt> 
<dd>return to menu. <br/> <i>default:</i> q</dd>
</dl> 
<dl> 
<dt><b>$</b>info_wait</dt> 
<dd>Whether or not to wait for input after printing info. <br/> <i>default:</i> 0  </dd> 
<dt>$<b>video_pref</b></dt> 
<dd>The video preference to use for youtube-dl in mpv. <br/> <i>default:</i> bestvideo  </dd> 
<dt>$<b>audio_pref</b></dt> 
<dd>The audio preference to use for youtube-dl in mpv. <br/> <i>default:</i> bestaudio  </dd> 
<dt>$<b>ytdl_pref</b></dt> 
<dd>The preference to use for youtube-dl in mpv. <br/> <i>default:</i> $video_pref+$audio_pref/best/$video_pref/$audio_pref  </dd> 
<dt>$<b>url_handler_opts</b></dt> 
<dd>Opts to pass to the url handler, by default this will pass extra opts to mpv. This can also be set in the config file with <b>url_handler_opts</b></dd>
</dl> 

<p>Menu options</p>
 
<dl> 
<dt>$<b>interface</b></dt> 
<dd>The interface/menu to use. <br/> It is recommended to not use this variable directly, instead use <b>load_interface interface-name</b> <br/> Valid options.</dd>
</dl> <dl> 
<dt><i>ext</i></dt> 
<dd>same as -D</dd> 
<dt><i>scripting</i></dt> 
<dd>is applied when -a, -r, or -A is used</dd> 
<dt><i>''</i></dt> 
<dd>default</dd>
</dl> 
<dl> 
<dt>$<b>external_menu_len</b></dt> 
<dd>The amount of cols in interface_ext, (-D) <br/> <i>default:</i> 210  </dd> 
<dt>$<b>fzf_preview_side</b></dt> 
<dd>The side to show the preview in fzf. <br/> Valid options:</dd>
</dl> <dl> 
<dt><i>left</i></dt> 
 
<dt><i>right</i></dt> 
 
<dt><i>up</i></dt> 
 
<dt><i>down</i></dt> 
 
<dt><i>default:</i> left</dt> 

</dl> 
<dl> 
<dt>$<b>thumbnail_viewer</b></dt> 
<dd>The program to display images for thumbnail previews <br/> It is recommended to not use this variable directly, instead use <b>load_thumbnail_viewer viewer</b> <br/> Valid options:</dd>
</dl> <dl> 
<dt><i>sixel</i></dt> 
 
<dt><i>iterm2</i></dt> 
 
<dt><i>kitty</i></dt> 
 
<dt><i>sway</i></dt> 
 
<dt><i>wayland</i></dt> 
 
<dt><i>ueberzug</i></dt> 
 
<dt><i>chafa</i></dt> 
 
<dt><i>chafa-16</i></dt> 
<dd>Uses chafa with 16 colors</dd> 
<dt><i>chafa-tty</i></dt> 
<dd>Uses chafa with 4 colors</dd> 
<dt><i>catimg</i></dt> 
 
<dt><i>catimg-256</i></dt> 
<dd>Uses catimg with 256 colors</dd> 
<dt><i>mpv</i></dt> 
<dd>Uses the mpv player to display the images <br/> Works well with tiling window managers.</dd> 
<dt><i>imv</i></dt> 
<dd>Similar to mpv, but is a dedicated image viewer</dd> 
<dt><i>swayimg</i></dt> 
<dd>Only works on the sway wayland compositor</dd> 
<dt><i>swayimg-hyprland</i></dt> 
<dd>Only works on the hyprland compositor. Uses swayimg to render images.</dd> 
<dt><i>default:</i> ueberzug</dt> 

</dl> 
<dl> 
<dt>$<b>show_formats</b></dt> 
<dd>Whether or not to bring up the format selection menu. <br/> <i>default:</i> 0  </dd> 
<dt>$<b>format_selection_screen</b></dt> 
<dd>The format that selection screen will use. Types:</dd>
</dl>
<p><i>simple</i> <i>normal</i>
<br/>
<i>default:</i> simple</p>

<dl> 
<dt>$<b>format_selection_sort</b></dt> 
<dd>The --format-sort to use in ytdl. <br/> <i>default:</i> height  </dd> 
<dt>$<b>enable_submenus</b></dt> 
<dd>Whether or not to enable submenus, <br/> A submenu is a menu that appears after a playlist or channel is selected. (Currently only supported with youtube/invidious scraper) <i>default:</i> 1  </dd> 
<dt>$<b>enable_actions</b></dt> 
<dd>Whether or not to enable actions such as submenus, and the back button. <br/> <i>default:</i> 1  </dd> 
<dt><b>$</b>keep_vars</dt> 
<dd>Whether or not options passed into ytfzf also get passed into submenus  </dd> 
<dt>$<b>enable_back_button</b></dt> 
<dd>Whether or not to enable back button in submenus. <i>default:</i> 1  </dd> 
<dt>$<b>submenu_opts</b></dt> 
<dd>Options to use in submenus. <i>default:</i>  </dd> 
<dt>$<b>submenu_scraping_opts</b></dt> 
<dd><b>DEPRECATED (use submenu_opts instead)</b> Does the same thing as $submenu_opts <i>default:</i>  </dd> 
<dt>$<b>is_sort</b></dt> 
<dd>Whether or not to sort scraped videos by date in the menu <i>default:</i> 0  </dd> 
<dt>$<b>fancy_subs</b></dt> 
<dd>Whether or not to have a separator between each subscription <i>default:</i> 0  </dd> 
<dt>$<b>fancy_subs_left</b></dt> 
<dd>The text to display on the left of the channel name when fancy_subs is 1. <i>default:</i> -------------  </dd> 
<dt>$<b>fancy_subs_right</b></dt> 
<dd>The text to display on the right of the channel name when fancy_subs is 1. <i>default:</i> $fancy_subs_left  </dd> 
<dt>$<b>show_thumbnails</b></dt> 
<dd>Whether or not to show thumbnails in fzf. <br/> <i>default:</i> 0 <p><b>$</b>async_thumbnails Whether or not to download thumbnails asynchronously. <br/> Downloading asynchronously will open the menu before all thumbnails are downloaded. <i>default:</i> 0</p>  </dd> 
<dt>$<b>skip_thumb_download</b></dt> 
<dd>Whether or not to skip thumbnail download. <br/> <i>default:</i> 0  </dd> 
<dt>$<b>thumbnail_quality</b></dt> 
<dd>Select the quality of the thumbnails. Currently only supports youtube (uses invidious api). <br/> This does not work for the '<b>-cS</b>' scraper as it scrapes youtube not invidious (use '<b>SI</b>' instead). <br/> For lower internet speeds it is recommended to use default. <br/> Available options:</dd>
</dl> <dl> 
<dt><i>maxres</i></dt> 
 
<dt><i>maxresdefault</i></dt> 
 
<dt><i>sddefault</i></dt> 
 
<dt><i>high</i> (default)</dt> 
 
<dt><i>medium</i></dt> 
 
<dt><i>default</i></dt> 
 
<dt><i>start</i></dt> 
<dd>The first frame of the video (low quality)</dd> 
<dt><i>middle</i></dt> 
<dd>The middle frame of the video (low quality)</dd> 
<dt><i>end</i></dt> 
<dd>The end frame of the video (low quality)</dd>
</dl> 
<dl> 
<dt>$notify_playing</dt> 
<dd>Whether or not to send a notification when a video is about to be played. <br/> <i>default:</i> 0  </dd> 
<dt>$<b>is_loop</b></dt> 
<dd>Whether or not to show the menu after the selected videos have stopped playing. <br/> <i>default:</i> 0  </dd> 
<dt>$<b>search_again</b></dt> 
<dd>Whether or not to make another search after fzf is closed. <br/> <i>default:</i> 0  </dd> 
<dt>$<b>download_shortcut</b></dt> 
<dd>The shortcut to download the selected videos. <br/> <i>default:</i> alt-d  </dd> 
<dt>$<b>video_shortcut</b></dt> 
<dd>The shortcut to watch the selected videos. <br/> <i>default:</i> alt-v  </dd> 
<dt>$<b>audio_shortcut</b></dt> 
<dd>The shortcut to listen to the selected videos. <br/> <i>default:</i> alt-m  </dd> 
<dt>$<b>detach_shortcut</b></dt> 
<dd>The shortcut to use the detach player. <br/> <i>default:</i> alt-e  </dd> 
<dt>$<b>print_link_shortcut</b></dt> 
<dd>The shortcut to use to print the link. <br/> <i>default:</i> alt-l  </dd> 
<dt>$<b>show_formats_shortcut</b></dt> 
<dd>The shortcut to show formats before playing the video. <br/> <i>default:</i> alt-f  </dd> 
<dt>$<b>info_shortcut</b></dt> 
<dd>The shortcut to get all info about the selected video. <br/> <i>default:</i> alt-i  </dd> 
<dt>$<b>search_again_shortcut</b></dt> 
<dd>The shortcut to make another search. <br/> <i>default:</i> alt-s  </dd> 
<dt>$<b>shortcut_binds</b></dt> 
<dd>The keys to listen for in fzf. <br/> <i>default:</i> Enter,double-click,$download_shortcut, $video_shortcut,$detach_shortcut,$print_link_shortcut,$show_formats_shortcut, $info_shortcut,$search_again_shortcut,$custom_shortcut_binds&quot;  </dd> 
<dt>next_page_action_shortcut</dt> 
<dd>The shortcut to scrape the next page. <br/> <i>default:</i> ctrl-p  </dd> 
<dt>$<b>custom_shortcut_binds</b></dt> 
<dd>The custom shortcut keys. Automatically appended to $shortcut_binds <br/> If $shortcut_binds is set manually, this must also manually be appended.  </dd>
</dl> 
<p>Auto selecting</p>
 
<dl> 
<dt>$<b>is_auto_select</b></dt> 
<dd>Whether or not to auto select the first -n videos. (only works if $interface=scripting) <br/> <i>default:</i> 0  </dd> 
<dt>$<b>is_random_select</b></dt> 
<dd>Whether or not to randomly select -n videos. (only works if $interface=scripting) <br/> <i>default:</i> 0  </dd> 
<dt>$<b>is_specific_select</b></dt> 
<dd>Whether or not to select a specific video (use $ scripting_video_count to specify which) (only works if $interface=scripting) <br/> <i>default:</i> 0  </dd> 
<dt>$<b>scripting_video_count</b></dt> 
<dd>The amount of videos to get with -a or -r. <br/> <i>default:</i> 1  </dd>
</dl> 
<p>Scrapers</p>
 
<dl> 
<dt>$<b>scrape</b></dt> 
<dd>The website to scrape by default. The currently supported options are:</dd>
</dl> <dl> 
<dt><i>youtube</i>,</dt> 
 
<dt><i>youtube-trending</i>,</dt> 
 
<dt><i>youtube-subscriptions</i>,</dt> 
 
<dt><i>peertube</i>,</dt> 
 
<dt><i>odysee</i>/<i>lbry</i>.</dt> 
 
<dt><i>youtube-playlist</i>,</dt> 
 
<dt><i>youtube-channel</i>,</dt> 
 
<dt><i>invidious-channel</i>,</dt> 
 
<dt><i>video-recommended</i>,</dt> 
 
<dt><i>playlist/json-file</i>,</dt> 

</dl>
<p>The search will be a path to a json file laid out as described in VIDEO JSON FORMAT</p>
<dl> 
<dt><i>history</i>,</dt> 
 
<dt><i>url/U</i>,</dt> 
 
<dt><i>u</i>,</dt> 
 
<dt><i>M</i>/<i>multi</i>,</dt> 
 
<dt><i>comments</i></dt> 
<dd><i>default:</i> youtube</dd>
</dl> 
<dl> 
<dt>$<b>multi_search</b></dt> 
<dd>Whether or not to enable multi search. <i>default:</i> 0  </dd> 
<dt>$<b>search_sort_by</b></dt> 
<dd>The attribute to sort by when searching.</dd>
</dl> <dl> 
<dt><i>relevance</i> (default)</dt> 
 
<dt><i>rating</i> (youtube only)</dt> 
 
<dt><i>upload_date</i></dt> 
 
<dt><i>oldest_first</i> (odysee only)</dt> 
 
<dt><i>view_count</i> (youtube only)</dt> 

</dl> 
<dl> 
<dt>$<b>search_upload_date</b></dt> 
<dd>Search for videos within the last:</dd>
</dl> <dl> 
<dt><i>hour</i></dt> 
 
<dt><i>today</i></dt> 
 
<dt><i>week</i></dt> 
 
<dt><i>month</i></dt> 
 
<dt><i>year</i></dt> 

</dl> 
<dl> 
<dt>$<b>search_video_duration</b></dt> 
<dd>Whether or not to search for long or short videos. Possible options:</dd>
</dl> <dl> 
<dt><i>short</i></dt> 
 
<dt><i>long</i></dt> 

</dl> 
<dl> 
<dt>$<b>search_result_type</b></dt> 
<dd>The type of results to get.</dd>
</dl> <dl> 
<dt><i>video</i> (default)</dt> 
 
<dt><i>playlist</i></dt> 
 
<dt><i>channel</i></dt> 
 
<dt><i>all</i> (may not work on some instances)</dt> 

</dl> 
<dl> 
<dt>$<b>nsfw</b></dt> 
<dd>Whether or not to search for nsfw videos in odysee/O. <br/> <i>default:</i> false  </dd> 
<dt>$<b>search_result_features</b></dt> 
<dd>The features to have on a video (comma separated).</dd>
</dl> <dl> 
<dt><i>hd</i></dt> 
 
<dt><i>subtitles</i></dt> 
 
<dt><i>creative_commons</i></dt> 
 
<dt><i>3d</i></dt> 
 
<dt><i>live</i></dt> 
 
<dt><i>4k</i></dt> 
 
<dt><i>360</i></dt> 
 
<dt><i>location</i></dt> 
 
<dt><i>hdr</i></dt> 

</dl> 
<dl> 
<dt>$<b>search_region</b></dt> 
<dd>The region (country code) to search. <i>default:</i> US  </dd> 
<dt>$<b>invidious_instance</b></dt> 
<dd>The instance of invidious to use. <br/> <i>default:</i> https://vid.puffyan.us  </dd> 
<dt>$<b>pages_to_scrape</b></dt> 
<dd>The amount of pages to scrape on youtube/invidious. <br/> <i>default:</i> 1  </dd> 
<dt>$<b>pages_start</b></dt> 
<dd>The starting page to scrape. <br/> <i>default:</i> 1  </dd> 
<dt>$<b>max_thread_count</b></dt> 
<dd>The amount of threads that can be used while scraping youtube search, playlists, and channels. (this does not apply to the subscription scraper) <br/> <i>default:</i> 20  </dd> 
<dt>$<b>odysee_video_search_count</b></dt> 
<dd>The amount of videos to scrape on odysee. <br/> <i>default:</i> 30  </dd> 
<dt>$<b>sub_link_count</b></dt> 
<dd>The amount of videos to scrape per channel when getting subscriptions. <br/> <i>default:</i> 2  </dd>
</dl> 
<p>Misc</p>
 
<dl> 
<dt>$<b>scrape_search_exclude</b></dt> 
<dd>The scrapers to not ask for a search query. <br/> Be sure to have a space at the end and beginning of the string. <br/> <i>default:</i> youtube-subscriptions S SI T youtube-trending H history  </dd> 
<dt>$<b>custom_scrape_search_exclude</b></dt> 
<dd>Extra scrapers to not ask for a search query. <br/> This will automatically be appended to $ scrape_search_exclude. <br/> In addition, you do not need spaces at the start, and end, only between scrapers. <i>default:</i>  </dd> 
<dt>$<b>gap_space</b></dt> 
<dd>A number of spaces equal to half the width of your terminal <br/> <i>default:</i> 115 spaces  </dd> 
<dt>$<b>enable_hist</b></dt> 
<dd>Whether or not to keep track of history <br/> <i>default:</i> 1  </dd> 
<dt>$<b>enable_search_hist</b></dt> 
<dd>Whether or not to keep track of search history <br/> <i>default:</i> 1  </dd> 
<dt>$<b>search_source</b></dt> 
<dd>How to get the search query. The builtin values for this are:</dd>
</dl> <dl> 
<dt>args</dt> 
<dd>Use commandline arguments as the search (default)</dd> 
<dt>prompt</dt> 
<dd>Ask for a search via a prompt</dd> 
<dt>hist</dt> 
<dd>Use search history.</dd> 
<dt>next</dt> 
<dd>Used internally to use the next search in the list when <b>multi_search</b> is enabled.</dd> 
<dt>fn-args</dt> 
<dd>Used internally to use the function arguments passed to the function as the source.</dd>
</dl> 
<dl> 
<dt>$<b>log_level</b></dt> 
<dd>How much debug information to log.</dd>
</dl> <dl> 
<dt><i>2</i></dt> 
<dd>Log everything</dd> 
<dt><i>1</i></dt> 
<dd>Log only warnings and errors</dd> 
<dt><i>0</i></dt> 
<dd>Log only errors</dd> 
<dt><i>default:</i> 2</dt> 

</dl> 
<dl> 
<dt>$<b>thumbnail_debug_log</b></dt> 
<dd>The log file for thumbnail debug information. <i>default:</i>/dev/null  </dd> 
<dt>$<b>useragent</b></dt> 
<dd>The useragent to use when scraping websites. <br/> <i>default:</i> &quot;Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.152 Safari/537.36&quot;  </dd> 
<dt>$<b>ytdl_opts</b></dt> 
<dd>The command-line options to pass to youtube-dl when downloading.  </dd> 
<dt>$<b>ytdl_path</b></dt> 
<dd>Path to youtube-dl or a fork of youtube-dl for downloading. <br/> If <i>yt-dlp</i> is installed that will be preferred over <i>youtube-dl</i> <br/> <i>default:</i> youtube-dl  </dd>
</dl> 
<p>Option Parsing</p>
 
<dl> 
<dt>$<b>long_opt_char</b></dt> 
<dd>The char to use for long opts. <br/> <i>default:</i> -  </dd> 
<dt>$<b>optstring</b></dt> 
<dd>The string of options to use for the <b>getopts</b> function. <br/> It is highly unrecommended to change this variable, unless you know what you are doing. <br/> <i>default:</i> ac:de:fhi:lmn:qrstu:xADHI:LS:T:W:<i>$long_opt_char</i>:  </dd> 
<dt>$<b>YTFZF_CHECK_VARS_EXISTS</b></dt> 
<dd>Whether or not to check if variables in the environment already exist when setting default options. <br/> This option can not be set in the config, it must be set in your startup shell with export, or before running ytfzf such as: <i>YTFZF_CHECK_VARS_EXISTS=0 ytfzf ...</i> <br/> <i>default:</i>1  </dd>
</dl> 
<p>State <br/> State values are <b>NOT</b> meant to be modified by the user.</p> 
<dl> 
<dt>$<b>__is_submenu</b></dt> 
<dd>Whether or not the script is in a submenu.  </dd> 
<dt>$<b>__is_fzf_preview</b></dt> 
<dd>Whether or not the script is running to display an fzf preview  </dd> 
<dt>__scrape_count</dt> 
<dd>The current scrape count starting at 1.   </dd>
</dl> <h3>FUNCTIONS</h3>
<p>Sometimes a variable is not good enough, instead functions should be defined. To find the default value of these, check the source code by searching for <i>function_exists &quot;&lt;function_you_are_looking_for&gt;&quot;</i>.</p>

<p>Menu related functions</p> 
<dl> 
<dt><b>external_menu</b>()</dt> 
<dd>When $<b>interface</b> is <i>ext_menu</i>, call this function instead of fzf. <br/> This function takes 1 argument, a prompt string.  </dd> 
<dt><b>get_sort_by</b>()</dt> 
<dd>This function is called to get the value to sort by when $<b>is_sort</b> is <i>1</i>. <br/> This function takes in a line in the form of <i>&quot;title |channel |duration |views |date |id&quot;</i>.  </dd> 
<dt><b>data_sort_fn</b>()</dt> 
<dd>This function sorts the data that is being piped into it. <br/> This function takes no arguments, all data is piped into it.  </dd> 
<dt><b>custom_info_wait_action_&lt;text&gt;</b>()</dt> 
<dd>This function is called if an unknown $info_wait_action is given or read. <br/> &lt;text&gt; should be replaced with the text wanted from $info_wait_action, eg: <i>custom_info_wait_e</i>. <br/> This function takes no arguments.  </dd> 
<dt><b>video_info_text</b>()</dt> 
<dd>This function prints the text for the selection menu. <br/> Must end with a new line, <br/> The url must be the last thing printed. <br/> This function takes no arguments, the relevant variables are listed here:</dd>
</dl> <pre><i>title</i>
<i>channel</i>
<i>duration</i>
<i>views</i>
<i>date</i>
<i>url</i>
</pre><p>It is recommended to check the script to see how each thing is printed.</p>

<dl> 
<dt><b>thumbnail_video_info_text</b>()</dt> 
<dd>This function prints text in the preview area of fzf when thumbnails are enabled. <br/> Everything can be printed however you like. <br/> This function takes no arguments, the relevant variables are listed here:</dd>
</dl> <pre><i>title</i>
<i>channel</i>
<i>duration</i>
<i>views</i>
<i>date</i>
<i>url</i>
</pre> 
<dl> 
<dt><b>thumbnail_video_info_text_&lt;scraper&gt;</b>()</dt> 
<dd>This function is the same as thumbnail_video_info_text() for the scraper specified.  </dd> 
<dt><b>on_no_thumbnail</b>()</dt> 
<dd>This function is run when no thumbnail is found  </dd> 
<dt><b>get_ueberzug_positioning_left</b>()</dt> 
<dd>This function sets the variables, $width, $height, $x, and $y. $x, and $y, should represent cols and lines not pixels. <br/> These variables will be used to position and size the image in the fzf preview when $fzf_preview_side is left. <br/> This function takes 2 arguments:</dd>
</dl> <pre><i>max_width</i>
<i>max_height</i></pre> 
<dl> 
<dt><b>get_ueberzug_positioning_right</b>()</dt> 
<dd> <pre>This function sets the variables, $width, $height, $x, and $y.
$x, and $y, should represent cols and lines not pixels.
These variables will be used to position and size the image in the fzf preview when $fzf_preview_side is right.
This function takes 2 arguments:</pre> </dd>
</dl> <pre><i>max_width</i>
<i>max_height</i></pre> 
<dl> 
<dt><b>get_ueberzug_positioning_up</b>()</dt> 
<dd> <pre>This function sets the variables, $width, $height, $x, and $y.
$x, and $y, should represent cols and lines not pixels.
These variables will be used to position and size the image in the fzf preview when $fzf_preview_side is up.
This function takes 2 arguments:</pre> </dd>
</dl> <pre><i>max_width</i>
<i>max_height</i></pre> 
<dl> 
<dt><b>get_ueberzug_positioning_down</b>()</dt> 
<dd> <pre>This function sets the variables, $width, $height, $x, and $y.
$x, and $y, should represent cols and lines not pixels.
These variables will be used to position and size the image in the fzf preview when $fzf_preview_side is down.
This function takes 2 arguments:</pre> </dd>
</dl> <pre><i>max_width</i>
<i>max_height</i></pre> 
<dl> 
<dt><b>get_swayimg_positioning_left</b>()</dt> 
<dd> <pre>This function sets the variables, $x, $y, $img_w, and $img_h.
$x, and $y, should represent pixels.
These variables will be used to position and size the image in the fzf preview when $fzf_preview_side is left.
This function takes 8 arguments:</pre> </dd>
</dl> <pre><i>img_w</i>
<i>img_h</i>
<i>max_width</i>
<i>max_height</i>
<i>max_height</i>
<i>term_x</i>
<i>term_y</i>
<i>col_px_width</i>
<i>line_px_height</i></pre> 
<dl> 
<dt><b>get_swayimg_positioning_right</b>()</dt> 
<dd> <pre>This function sets the variables, $x, $y, $img_w, and $img_h.
$x, and $y, should represent pixels.
These variables will be used to position and size the image in the fzf preview when $fzf_preview_side is right.
This function takes 8 arguments:</pre> </dd>
</dl> <pre><i>img_w</i>
<i>img_h</i>
<i>max_width</i>
<i>max_height</i>
<i>max_height</i>
<i>term_x</i>
<i>term_y</i>
<i>col_px_width</i>
<i>line_px_height</i></pre> 
<dl> 
<dt><b>get_swayimg_positioning_up</b>()</dt> 
<dd> <pre>This function sets the variables, $x, $y, $img_w, and $img_h.
$x, and $y, should represent pixels.
These variables will be used to position and size the image in the fzf preview when $fzf_preview_side is up.
This function takes 8 arguments:</pre> </dd>
</dl> <pre><i>img_w</i>
<i>img_h</i>
<i>max_width</i>
<i>max_height</i>
<i>max_height</i>
<i>term_x</i>
<i>term_y</i>
<i>col_px_width</i>
<i>line_px_height</i></pre> 
<dl> 
<dt><b>get_swayimg_positioning_down</b>()</dt> 
<dd> <pre>This function sets the variables, $x, $y, $img_w, and $img_h.
$x, and $y, should represent pixels.
These variables will be used to position and size the image in the fzf preview when $fzf_preview_side is down.
This function takes 8 arguments:</pre> </dd>
</dl> <pre><i>img_w</i>
<i>img_h</i>
<i>max_width</i>
<i>max_height</i>
<i>max_height</i>
<i>term_x</i>
<i>term_y</i>
<i>col_px_width</i>
<i>line_px_height</i></pre> 
<dl> 
<dt><b>search_prompt_menu</b>()</dt> 
<dd> <pre>This function asks the user to make a search query, and sets the variable $_search to the query.
This function is called if ytfzf is started without a search. (and is using the default interface)
This function takes no arguments.
    </pre> </dd> 
<dt><b>search_prompt_ext</b>()</dt> 
<dd> <pre>This function asks the user to make a search query, and sets the variable $_search to the query.
This function is called if ytfzf is started without a search. (and is using the -D flag)
This function takes no arguments.
    </pre> </dd> 
<dt><b>quick_menu</b>()</dt> 
<dd> <pre>This function should take user input and echo it back
This function is called with -f, and -q. Or any other time a generic menu is needed. (and the default interface is being used)
This function takes 1 argument, and takes input from stdin
1: The prompt to use.
stdin: the items to choose from (separated by new lines)
    </pre> </dd> 
<dt><b>quick_menu_ext</b>()</dt> 
<dd> <pre>This function should do the same thing as quick_menu()
This function is called when quick_menu() would be called, but when -D is enabled.
This function takes 1 argument, and takes input from stdin
1: The prompt to use.
stdin: the items to choose from (separated by new lines)
    </pre> </dd> 
<dt><b>info_wait_prompt</b>()</dt> 
<dd> <pre>The prompt to use when <b>info_wait</b> is enabled.
This function takes no arguments.
    </pre> </dd> 
<dt><b>info_wait_prompt_ext</b>()</dt> 
<dd> <pre>Same as <b>info_wait_prompt()</b> when -D is used.
This function takes no arguments.
    </pre> </dd> 
<dt><b>info_wait_prompt_wrapper</b>()</dt> 
<dd> <pre>Call info_wait_prompt_&lt;interface_name&gt;
This function takes no arguments.
    </pre> </dd> 
<dt><b>display_text</b>()</dt> 
<dd> <pre>Print text to standard out.
This function takes an unlimited number of arguments to print.
    </pre> </dd> 
<dt><b>display_text_ext</b>()</dt> 
<dd> <pre>Print text to standard out.
This function takes an unlimited number of arguments to print.</pre> </dd>
</dl> 
<dl> 
<dt><b>display_text_wrapper</b>()</dt> 
<dd> <pre>Call display_text_&lt;interface_name&gt;
This function takes an unlimited number of arguments to print.</pre> </dd>
</dl>

<pre>URL handlers</pre> <pre>A URL handler is a function that handles the urls given,
URL handlers should take into account these modifier values,
<b>$video_pref , </b>
<b>$is_audio_only , </b>
and
<b>$is_detach</b></pre>
<pre>Modifier variables will be piped into a URL handler to allow for URL handlers to be written in any language.
They will be piped in the order shown above separated by spaces.
</pre>
<dl> 
<dt><b>multimedia_player</b>()</dt> 
<dd> <pre>The handler that is called by default.
This function opens either video_player() or audio_player() depending on whether or not
$is_audio_only (-m) is enabled.
This function takes in an unlimited amount of arguments, each of which is a link to a video.
    </pre> </dd> 
<dt><b>video_player</b>()</dt> 
<dd> <pre>Plays the urls with a video player
This function takes in an unlimited amount of arguments, each of which is a link to a video.
    </pre> </dd> 
<dt><b>audio_player</b>()</dt> 
<dd> <pre>Plays the urls with an audio player
This function takes in an unlimited amount of arguments, each of which is a link to a video.
    </pre> </dd> 
<dt><b>downloader</b>()</dt> 
<dd> <pre>Downloads the urls
This function takes in an unlimited amount of arguments, each of which is a link to a video.
    </pre> </dd> 
<dt><b>get_video_format_&lt;name&gt;()</b></dt> 
<dd> <pre>A custom format selection screen
&lt;name&gt; should be the the wanted value of $format_selection_screen
This function should set ytdl_pref
This function takes all urls as separate arguments.
    </pre> </dd> 
<dt><b>on_open_url_handler_&lt;ext&gt;()</b></dt> 
<dd> <pre>This function is run when <b>open_url_handler</b> is called, but before the url handler is actually opened.
This function takes an unlimited number of arguments, each argument is a url that was opened.
    </pre> </dd> 
<dt><b>close_url_handler_&lt;name&gt;</b></dt> 
<dd> <pre>&lt;name&gt; should be the name of the url handler with - replaced with _.
A function that happens after the url handler has finished playing.
The point of this function is to clean up anything that the url handler did.
    </pre> </dd> 
<dt><b>after_close_url_handler_&lt;ext&gt;</b></dt> 
<dd> <pre>A function that happens after the url handler has finished playing, and after
<b>close_url_handler_&lt;name&gt;</b>
has happened.
If
<b>is_detach</b>
is
<i>1</i>
this function may be called immediately after
<b>url_handler</b>
opens.
    </pre> </dd>
</dl> 
<pre>Search History</pre> 
<dl> 
<dt><b>handle_search_history()</b></dt> 
<dd> <pre>This function handles appending the search to the given search file.
This function takes 2 arguments:</pre> </dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd> <pre>The search to write</pre> </dd> 
<dt><i>2</i></dt> 
<dd> <pre>The file to append to.</pre> </dd>
</dl> 
<dl> 
<dt><b>parse_search_hist_file()</b></dt> 
<dd> <pre>This function should parse the search history file, and print out each search separated by new lines.
The search history file will be fed through stdin.
    </pre> </dd> 
<dt><b>get_search_from_&lt;src&gt;()</b></dt> 
<dd> <pre>If search_source is set to &lt;src&gt; this function will be called.
This function is expected to set the variable <b>_search</b> to a search query.
This function takes no arguments.
    </pre> </dd> 
<dt><b>on_search</b>()</dt> 
<dd> <pre>This function gets called each time a website is scraped.
This function takes 2 arguments:
<i>1</i>
    The search query
<i>2</i>
    The current scrape
    </pre>  </dd> 
<dt><b>on_search_&lt;search_query&gt;</b>()</dt> 
<dd>This function gets called each time a website is scraped if the current search matches &lt;search_query&gt;. <br/> This function takes 1 argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The current scrape</dd>
</dl>  
<p>Misc</p>
 
<dl> 
<dt><b>get_requested_info_&lt;name&gt;()</b></dt> 
<dd>If &lt;name&gt; is in <b>info_to_print</b> this function will be run. <br/> This function takes no arguments.  </dd> 
<dt><b>handle_playing_notifications()</b></dt> 
<dd>This function sends a notification for the videos that are about to be played. <br/> This function takes an unknown amount of urls as arguments.  </dd> 
<dt><b>post_scrape()</b></dt> 
<dd>This function happens after all scraping is complete  </dd> 
<dt><b>post_scrape_&lt;extension-name&gt;()</b></dt> 
<dd>Same as post_scrape() but for each extension  </dd> 
<dt><b>on_opt_parse</b>()</dt> 
<dd>This function gets called after an option is parsed, and sets variables based the options passed into it. A non 0 exit code will override the default behavior of a specific option. <br/> This function takes 4 arguments: <pre><i>1</i>
    The current option being parsed
<i>2</i>
    The current option argument being parsed
<i>3</i>
    The unmodified option being parsed.
    For an option such as -a, this value will be the same as $1.
    However, for every --long-option this value will be &quot;-&quot;.
<i>4</i>
    The unmodified option argument being parsed.
    For an option such as -c S, this value will be the same as $2.
    However, for every --long-option=value, this value will be -long-option=value.
    </pre>  </dd> 
<dt><b>on_opt_parse_&lt;opt_name&gt;</b>()</dt> 
<dd>This function gets called before an option is parsed. A non 0 exit code will override the default behavior of a specific option. <br/> This function takes 3 arguments:</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The the optarg</dd> 
<dt><i>2</i></dt> 
<dd>The raw opt</dd> 
<dt><i>3</i></dt> 
<dd>The raw optarg</dd>
</dl> 
<dl> 
<dt><b>on_post_set_vars</b>()</dt> 
<dd>This function gets called after all vars are set, and all opts are parsed. <br/> This function takes no arguments.  </dd> 
<dt><b>on_clean_up</b>()</dt> 
<dd>This function is called when the script is cleaning up files from the search, or when the script exits. <br/> This function takes no arguments.  </dd> 
<dt><b>usage</b>()</dt> 
<dd>This function calls the print_help_&lt;ext&gt; for each loaded extension. <br/> This function takes no arguments.  </dd> 
<dt><b>handle_custom_keypresses</b>()</dt> 
<dd>This function gets called in the internal handle_keypress() function. This function should return 0 to not override the default handle_keypress() function. <br/> This function takes 1 argument: <pre><i>1</i>
    The key pressed.
    </pre>  </dd> 
<dt><b>handle_custom_post_keypresses</b>()</dt> 
<dd>This function gets called in the internal handle_post_keypress() function, this function should return 0 to not override the default handle_post_keypress() function. <br/> The job of this function is to undo the changes of the last keypress. <br/> This function takes no arguments, it must get the keypress from $keypress_file  </dd> 
<dt><b>handle_keypress_*</b>()</dt> 
<dd>The name of this function should replace the &quot;*&quot; with the name of the shortcut, eg: <i>alt_d</i> <br/> in addition replace any &quot;-&quot; with &quot;_&quot;. <br/> This function is called after handle_custom_keypresses() if it returned 0, and the shortcut is not a built-in shortcut. <br/> This function takes 0 arguments.  </dd> 
<dt><b>handle_post_keypress_*</b>()</dt> 
<dd>The name of this function should replace the &quot;*&quot; with the name of the shortcut, eg: <i>alt_d</i> <br/> in addition replace any &quot;-&quot; with &quot;_&quot;. <br/> This function is called after handle_custom_post_keypresses() if it returned 0, and the shortcut is not a built-in shortcut. <br/> this function takes 0 arguments.  </dd> 
<dt><b>handle_custom_action</b>()</dt> 
<dd>This function is called when an unknown action (as described in VIDEO JSON FORMAT) is given. <br/> This function takes 1 argument: <pre>    The action.
    </pre> Exit Codes:</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>go back to menu</dd> 
<dt><i>2</i></dt> 
<dd>exit</dd>
</dl>  <h2>CUSTOM THUMBNAILS</h2>
<p>Custom thumbnails are located in $YTFZF_CUSTOM_THUMBNAILS_DIR. The name of the image must be <i>&lt;video-id&gt;.jpg</i></p>
<p>To see an example, make a search with <i>ytfzf</i> and locate the <i>thumbnails</i> folder in $cache_dir/search</p>
<p>Custom thumbnails are going to try to be loaded before the official thumbnail. <br/> If a custom thumbnail, and the official thumbnail doesn't exist, ytfzf will try to use <i>$YTFZF_CUSTOM_THUMBNAILS_DIR/YTFZF:DEFAULT.jpg .</i></p>
 <h2>VIDEO JSON FORMAT</h2>
<p>This is the format used for playlists, and custom scrapers. <br/> Videos should be objects in a list.</p>
<p>Required object keys:</p>
<pre>ID (string): a unique id to the video
url (string): the url to the video
title (string): the title of the video
scraper (string): The scraper that created the json (used for thumbnails)
</pre> <pre>thumbs (string): a url to a thumbnail/image
channel (string): the channel name
duration (string): length of the video (standard: [HH:]MM:SS)
views (string): amount of views a video has
date (string): upload date (standard: date is relative to current day, eg: 3 days ago)
action (string): an action in the format of &quot;action [key=value key2=value2...]&quot;
</pre> <p>Example JSON:</p>
<pre>[
    {
	&quot;ID&quot;: &quot;dQw4w9WgXcQ&quot;,
	&quot;url&quot;: &quot;https://www.youtube.com/watch?v=dQw4w9WgXcQ&quot;,
	&quot;title&quot;: &quot;definitely not never gonna give you up&quot;
    }
]
</pre>

 <h2>PLAYLISTS</h2>
<p>A playlist is a json file in the format of VIDEO JSON FORMAT, To easily get the formatted json for a video, run <i>ytfzf -I VJ &lt;search</i></p>
 <h2>SORT NAMES</h2>
<p>A sort name is a function in your config file, or a shell script in $YTFZF_SORT_NAMES_DIR that defines the following functions: <br/> <i>data_sort_fn()</i> <br/> <i>get_sort_by()</i></p>
 <h2>CUSTOM SCRAPERS</h2>
<p>Custom scrapers shell scripts located in $YTFZF_CUSTOM_SCRAPERS_DIR. <br/> A scraper is responsible for scraping videos from a website and APPENDING them to &quot;$ytfzf_video_json_file&quot;. <br/> The shell script must be the same shell as your /bin/sh.</p>
<p>Other functions this script may define:</p>
<p><i>on_startup_&lt;name_of_scraper&gt;</i></p>
<p>This function will be called when the scraper is sourced (which is when the user asks for it).</p><p>This function takes no arguments.</p> <p><i>thumbnail_video_info_text_&lt;name_of_scraper&gt;</i></p>
<p>This function shall print information for the thumbnails interface.</p><p>This function is effectively the same as thumbnail_video_info_text().</p> <p><i>scrape_next_page_&lt;scraper&gt;</i></p> <p>This function shall scrape more videos from &lt;scraper&gt;. <br/> In order for this function to be called properly with alt-p, or ctrl-p, the page it left off on must be written to ${session_cache_dir}/&lt;scraper&gt;-current-page. <br/> Where scraper is the name of the scraper with _ instead of -</p>
<p>&lt;scraper&gt; should be the name put in the &quot;scraper&quot; attribute in VIDEO JSON FORMAT</p>
<p>This function will happen if the user presses alt-p in fzf.</p>
<p>This function takes no arguments.</p> <p><i>handle_custom_action_&lt;action_name&gt;</i></p> <p>This function shall handle a custom action.</p>
<p>&lt;action_name&gt; should be the name of the action replacing any &quot;-&quot; with &quot;_&quot;.</p>
<p>This function takes 1 argument.</p> <dl> 
<dt><i>1</i></dt> 
<dd>The action arguments</dd>
</dl>
<p>Exit Codes:</p>
<dl> 
<dt><i>1</i></dt> 
<dd>go back to menu</dd> 
<dt><i>2</i></dt> 
<dd>exit</dd>
</dl>

  <h2>CUSTOM INTERFACES</h2>
<p>Custom interfaces are shell scripts located in $YTFZF_CUSTOM_INTERFACES_DIR. <br/> An interface is responsible for letting the user pick a video from &quot;$ytfzf_video_json_file&quot;, then writing the url(s) to &quot;$ytfzf_selected_urls&quot; <br/> The shell script must be the same shell as your /bin/sh. <br/> In addition, the script must also define the function <i>interface_&lt;name_of_interface&gt;</i> <br/> With _ replacing -. <br/> This function could handle everything itself, or call another program written in any language to handle it. <br/>
</p>
<p>interface_&lt;name_of_interface&gt; will take a path to the json file holding all data about all the videos as the first argument. <br/> The second argument will be a path to a file to store the selected url in, separated by new lines.</p>
<p>Other functions the scraper may define:</p>

<dl> 
<dt><b>search_prompt_menu_&lt;name_of_interface&gt;</b>()</dt> 
<dd>This function should do the same thing as search_prompt_menu(). This function takes no arguments. <br/> If this function is not defined, search_prompt_menu_ext() will be called instead.  </dd> 
<dt><b>quick_menu_&lt;name_of_interface&gt;</b>()</dt> 
<dd>This function should do the same thing as quick_menu(). This function takes no arguments. <br/> If this function is not defined, quick_menu_ext() will be called instead.  </dd> 
<dt><b>display_text_&lt;name_of_interface&gt;</b>()</dt> 
<dd>This function should display text in a way that is copy and pasteable. This function takes an unlimited number of arguments.</dd>
</dl> <dl> 
<dt><i>...</i></dt> 
<dd>The text to display</dd>
</dl> 
<dl> 
<dt><b>info_wait_prompt_&lt;name_of_interface&gt;</b>()</dt> 
<dd>This function should ask the user to pick an <b>info_wait_action</b> option. It should then set the variable <b>info_wait_action</b> equal to the user's choice. This function takes no arguments.   </dd>
</dl> <h2>THUMBNAIL VIEWERS</h2>
<p>Custom thumbnail viewers are programs in $YTFZF_THUMBNAIL_VIEWERS_DIR. Arguments:</p> <dl> 
<dt><i>1</i></dt> 
<dd>An action, there are 3 actions, start, stop, view, no-img</dd> 
<dt><i>2</i></dt> 
<dd>The path to the thumbnail.</dd> 
<dt><i>3</i></dt> 
<dd>x position (in columns) of the image</dd> 
<dt><i>4</i></dt> 
<dd>y position (in lines) of the image</dd> 
<dt><i>5</i></dt> 
<dd>width of image (in columns)</dd> 
<dt><i>6</i></dt> 
<dd>height of image (in lines)</dd> 
<dt><i>7</i></dt> 
<dd>max width of image (in columns) (width already accounts for this)</dd> 
<dt><i>8</i></dt> 
<dd>max height of image (in lines) (height already accounts for this)</dd> 
<dt><i>9</i></dt> 
<dd>side of the terminal to display the image (x, y, width, height already account for this) <br/> this will be either <i>up</i> <i>down</i> <i>left</i> <i>right</i></dd>
</dl>  <h2>EXTENSIONS</h2>
<p>Extensions are essentially extra config files that you can load in your own config file.</p>
<p>Extensions should either be in $YTFZF_EXTENSIONS_DIR or $YTFZF_SYSTEM_ADDON_DIR/extensions</p>
<p>An extension can do anything a config file can, this includes modifying the default utility functions in ytfzf (which could break the script)</p>
<p>Extensions will be given a variable called <b>$__loaded_path</b> which is the full path to the extension that is loaded. <br/> This is helpful when needing to determine the current runtime path for the extension.</p>
<p>To load an extension add <i>load_extension name-of-extension</i> to $YTFZF_CONFIG_FILE</p>
<p>There are two automatically loaded extensions, <i>__ytfzf__</i> and <i>__ytfzf_multisearch__</i> <br/> __ytfzf_multisearch__ is only loaded if <b>$multi_search</b> is <i>1</i></p>
<p>Functions for extensions, where &lt;ext&gt; is replaced with the name of the extension, and all - are replaced with _.</p>

<dl> 
<dt><b>on_clean_up_&lt;ext&gt;</b>()</dt> 
<dd>Runs when the script exits. This function takes no arguments.  </dd> 
<dt><b>on_no_thumbnail_&lt;ext&gt;</b>()</dt> 
<dd>Runs when no thumbnail is found. This function takes no arguments.  </dd> 
<dt><b>after_close_url_handler_&lt;ext&gt;</b>()</dt> 
<dd>Runs after the url handler is closed. This function takes no arguments.  </dd> 
<dt><b>on_post_set_vars_&lt;ext_name&gt;</b>()</dt> 
<dd>Replace ext_name with the name of an extension (with - replaced with _). This function is the same as <b>on_post_set_vars</b>  </dd> 
<dt><b>ext_on_search_&lt;ext&gt;</b>()</dt> 
<dd>Runs for before the website is scraped, for every search query. This function takes two arguments.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The current search</dd> 
<dt><i>2</i></dt> 
<dd>The current scrape type</dd>
</dl> 
<dl> 
<dt><b>post_scrape_&lt;ext&gt;</b>()</dt> 
<dd>Runs after scraping is complete. This function takes no arguments.  </dd> 
<dt><b>on_init_search_&lt;ext&gt;</b>()</dt> 
<dd>Runs when the search is being initialized. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The search</dd>
</dl>  <h2>UTILITY FUNCTIONS</h2>
<p>A utility function is any function that can be used in <i>configuration files,</i> <i>extensions,</i> <i>thumbnail viewers,</i> <i>interfaces,</i> <i>search-names,</i></p>

<dl> 
<dt><b>refresh_inv_instances</b>()</dt> 
<dd>This function writes the response from &quot;https://api.invidious.io/instances.json?sort_by=type,health,api&quot; to $cache_dir/instances.json. This function takes no arguments.  </dd> 
<dt><b>get_invidious_instances</b>()</dt> 
<dd>This function grabs invidious instances that have an api and prints them separated by a new line. This function takes no arguments.  </dd> 
<dt><b>create_sorted_video_data</b>()</dt> 
<dd>This function prints a sorted jsonl string of the scraped videos that can be used in an interface This function takes no arguments.  </dd> 
<dt><b>run_interface</b>()</dt> 
<dd>Runs the function <b>interface_&lt;interface_name&gt;</b>, and passes <b>$ytfzf_video_json_file</b>, and <b>$ytfzf_selected_urls</b> This function takes no arguments.  </dd> 
<dt><b>download_thumbnails</b>()</dt> 
<dd>If <b>$skip_thumb_download</b> is 0, this function downloads thumbnails. This function takes an unlimited number of arguments formatted in the following way: <pre><i>&lt;url_name&gt;;&lt;id&gt;</i>
    </pre> This function should download &lt;url_name&gt; and save it as &lt;id&gt;.jpg in the <b>$thumb_dir</b> folder.  </dd> 
<dt><b>prepare_for_set_args</b>()</dt> 
<dd>This function sets the variable <b>$OLD_IFS</b> to <b>$IFS</b>, then sets <b>$IFS</b> to the first argument, lastly it runs <b>set -f</b>. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The new <b>IFS</b>.</dd>
</dl> 
<dl> 
<dt><b>end_of_set_args</b>()</dt> 
<dd>This function sets <b>IFS</b> to <b>OLD_IFS</b>. This function takes no arguments.  </dd> 
<dt><b>modify_ifs</b>()</dt> 
<dd>This function sets <b>IFS</b> to the first argument. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The value to set <b>IFS</b> to.</dd>
</dl> 
<dl> 
<dt><b>end_modify_ifs</b>()</dt> 
<dd>This function unsets $IFS<b>.</b> <b>This function takes no arguments.</b>  </dd> 
<dt><b>mul_str</b>()</dt> 
<dd>This function does string multiplication, then prints the result to stdout. This function takes two arguments.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The string.  </dd> 
<dt><i>2</i></dt> 
<dd>The amount to duplicate the string.</dd>
</dl> 
<dl> 
<dt><b>remove_ansi_escapes</b>()</dt> 
<dd>This function removes ansi escape sequences from a string passed to this function through stdin. This function then prints the final string to stdout. This function takes no arguments.  </dd> 
<dt><b>do_an_event_function</b>()</dt> 
<dd>This function runs an event if it exists, then runs event_&lt;ext&gt; for every loaded extension <b>$loaded_extensions</b>, if they exist. This function takes an unlimited number of arguments.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The name of the event.</dd> 
<dt><i>...</i></dt> 
<dd>The arguments to pass to event</dd>
</dl> 
<dl> 
<dt><b>detach_cmd</b>()</dt> 
<dd>This function detaches a command from the terminal. This function takes an unlimited number of arguments.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The command to run</dd> 
<dt><i>...</i></dt> 
<dd>The arguments to pass to the command.</dd>
</dl> 
<dl> 
<dt><b>source_scrapers</b>()</dt> 
<dd>This function goes through each scraper listed in <b>$scrape</b>, and sources the appropriate file. After sourcing the file, it runs the <b>on_startup_&lt;scrape&gt;</b> function, if <b>$__is_fzf_preview</b> is <i>0</i><b>.</b> <b>This function checks the following locations for the file to source.</b></dd>
</dl> <dl> 
<dt><i><b>$YTFZF_CUSTOM_SCRAPERS_DIR</b></i></dt> 
 
<dt><i><b>$YTFZF_SYSTEM_ADDON_DIR/scrapers</b></i></dt> 
 
<dt><i><b>$YTFZF_CUSTOM_SCRAPERS_DIR</b></i></dt> 
 
<dt><i><b>$YTFZF_SYSTEM_ADDON_DIR/scrapers</b></i></dt> 

</dl> 
<dl> 
<dt><b>add_commas</b>()</dt> 
<dd>This function adds commas to a number (in the standard english way). This function gets a number from stdin, and prints the result to stdout. This function takes no arguments.  </dd> 
<dt><b>command_exists</b>()</dt> 
<dd>This function checks if a command exists. This function exits with status code <i>0</i> if it exists, and <i>1</i> if it does not. This function takes 1 argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The command to check</dd>
</dl> 
<dl> 
<dt><b>get_key_value</b>()</dt> 
<dd>This function gets the value by a key in a key_value string. <br/> A key_value string is formatted in the following way: <pre>&lt;sep&gt;key=value&lt;sep&gt;...
where &lt;sep&gt; is argument 3, by default a space.
    </pre> If there is only one key_value pair, there must still be &lt;sep&gt; on each side. <br/> After printing the value to stdout, this function sets the variable <b>$KEY_VALUE</b> to the value of the key. <br/> This function exits with status code <i>0</i> if the value is not empty, and <i>1</i> if it is empty. <br/> This function takes three arguments.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The key_value string.</dd> 
<dt><i>2</i></dt> 
<dd>The key to find the value for.</dd> 
<dt><i>3 (optional)</i></dt> 
<dd>The separator that separates each key_value pair. By default this is a space.</dd>
</dl> 
<dl> 
<dt><b>title_str</b>()</dt> 
<dd>This function capitalizes the first letter of a string, and prints it to stdout. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The string to title.</dd>
</dl> 
<dl> 
<dt><b>shuf</b>()</dt> 
<dd>This function is only created if <b>shuf</b> is not installed. This function should act the same as the base functionality of <b>shuf</b>  </dd> 
<dt><b>print_info</b>()</dt> 
<dd>This function prints information to stderr, if <b>$log_level</b> is greater than or equal to <i>2</i>. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The text to print</dd>
</dl> 
<dl> 
<dt><b>print_warning</b>()</dt> 
<dd>This function prints a warning to stderr, if <b>$log_level</b> is greater than or equal to <i>1</i>. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The text to print</dd>
</dl> 
<dl> 
<dt><b>print_error</b>()</dt> 
<dd>This function prints a warning to stderr, if <b>$log_level</b> is greater than or equal to <i>0</i>. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The text to print</dd>
</dl> 
<dl> 
<dt><b>clean_up</b>()</dt> 
<dd>This function kills all <b>ytfzf(1)</b> subprocesses, and removes <b>$session_cache_dir</b> if <b>$session_cache_dir</b> exists, and if <b>$keep_cache</b> equals <i>0</i><b>.</b> <br/> Lastly, it runs the <b>on_clean_up</b> event. This function takes no arguments.  </dd> 
<dt><b>is_relative_dir</b>()</dt> 
<dd>Checks if a string is a relative path. This function exits with status code <i>0</i> if it is relative, and <i>1</i> if it is not. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The path to check</dd>
</dl> 
<dl> 
<dt><b>die</b>()</dt> 
<dd>This function runs <b>print_error</b> with a string, then exits with a status code. This function takes two arguments.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The exit status</dd> 
<dt><i>2</i></dt> 
<dd>The text to print with <b>print_error</b>.</dd>
</dl> 
<dl> 
<dt><b>trim_url</b>()</dt> 
<dd>This function reads lines from stdin, and prints the url from them to stdout. The lines should be formatted in the following way: <pre>text....|url
    </pre> This function takes no arguments.  </dd> 
<dt><b>get_search_from_source</b>()</dt> 
<dd>This function sets <b>_search</b> to a search depending on the source. This function takes an unlimited number of arguments.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The source to get the search from.</dd> 
<dt><i>...</i></dt> 
<dd>The arguments to use as the search if <b>$1</b> is <i>fn-args</i>, or if <b>1</b> is not matched, ... is given to <b>get_search_from_&lt;1&gt;</b>.</dd>
</dl> 
<dl> 
<dt><b>load_extension</b>()</dt> 
<dd>This function adds an extension to the <b>$loaded_extensions</b> variable, and sources the extension. This function checks the following locations for the extension <pre><b>$YTFZF_EXTENSIONS_DIR</b>
<b>$YTFZF_SYSTEM_ADDON_DIR/extensions</b>
<b>$PATH</b>
    </pre> This function exits with the same exit code as when the extension was loaded. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The extension to load</dd>
</dl> 
<dl> 
<dt><b>extension_is_loaded</b>()</dt> 
<dd>This function checks if an extension is loaded. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The extension to check</dd>
</dl> 
<dl> 
<dt><b>load_sort_name</b>()</dt> 
<dd>This function loads a sort-name. This function checks the following locations for the sort-name. <pre><b>$YTFZF_SORT_NAMES_DIR</b>
<b>$YTFZF_SYSTEM_ADDON_DIR/sort-names</b>
    </pre> This function exits with status code <i>1</i> if the sort-name does not exist, otherwise it exits with the same status code as when the sort-name was loaded. This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The sort-name to load</dd>
</dl> 
<dl> 
<dt><b>load_url_handler</b>()</dt> 
<dd>This function sets <b>$url_handler</b> to a url-handler. This function checks the following locations for the url-handler. <pre><b>$PATH, and functions in config file</b>
<b>$YTFZF_URL_HANDLERS_DIR</b>
<b>$YTFZF_SYSTEM_ADDON_DIR/url-handlers</b>
If the url-handler does not exist, this function runs <b>die</b>.
This function takes one argument.</pre> </dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd> <pre>The url-handler to load</pre> </dd>
</dl> 
<dl> 
<dt><b>load_interface</b>()</dt> 
<dd> <pre>This function sets <b>$interface</b> to an interface.
If <b>$1</b> is equal to <i>ext</i>, <i>scripting</i>, or &quot;&quot;, <b>$interface</b> is set to <b>1</b>.
This function checks the following locations for the interface.
<b>$1</b>
<b>$YTFZF_CUSTOM_INTERFACES_DIR</b>
<b>$YTFZF_SYSTEM_ADDON_DIR/interfaces</b>
    </pre> This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The interface to load</dd>
</dl> 
<dl> 
<dt><b>load_thumbnail_viewer</b>()</dt> 
<dd>This function sets <b>$thumbnail_viewer</b> to a thumbnail-viewer. If <b>$i</b> is equal to a built-in thumbnail-viewer, <b>$thumbnail_viewer</b> is set to that. Otherwise, the following locations are checked. <pre><b>$1</b>
<b>$YTFZF_THUMBNAIL_VIEWERS_DIR</b>
<b>$YTFZF_SYSTEM_ADDON_DIR</b>
    </pre> This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The thumbnail viewer to load</dd>
</dl> 
<dl> 
<dt><b>_get_request</b>()</dt> 
<dd>This function sends a request to a server and prints the response. This function takes Unlimited arguments.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The url to send a request to</dd> 
<dt><i>...</i></dt> 
<dd>Arguments to pass to <b><a href="/docs/linux/man/1-curl/">curl</a>(1)</b></dd>
</dl> 
<dl> 
<dt><b>_get_real_channel_link</b>()</dt> 
<dd>This function converts a youtube channel link in the form of <pre><i>@user</i>
<i>https://www.youtube.com/user/&lt;channel-name&gt;</i>
<i>https://www.youtube.com/c/&lt;channel-name&gt;</i>
    </pre> This function takes one argument.</dd>
</dl> <dl> 
<dt><i>1</i></dt> 
<dd>The link to convert</dd>
</dl>
