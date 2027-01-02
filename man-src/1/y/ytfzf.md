---
title: "ytfzf(1)"
name: "ytfzf"
section: "1"
letter: "y"
url: "/docs/linux/man/1-ytfzf/"
description: "ytfzf – search and play videos"
---

<p>ytfzf – search and play videos</p>
 <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ytfzf</code></td> <td>[<i>options</i>] [<i>search-query</i>]  </td> </tr>
</table><table> <tr> <td><code>ytfzf</code></td> <td>[<i>options</i>] -  </td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>ytfzf</b> is a POSIX script that helps you find videos from Youtube, Peertube or Odysee (without API) and opens/downloads them using mpv/youtube-dl.</p>
 <h2>SEARCH OPERATORS</h2>
<p>Search operators are special search queries.</p>
<p>Standard search operators include:</p> <dl> 
<dt><i>:help</i></dt> 
<dd>Prints a possibly brief description of how to use the scraper.</dd>
</dl> <p>Addon scrapers may have more or less search operators</p>
 <h2>SHORTCUTS</h2>
<p>These shortcuts will apply in any menu that supports it. <br/> The only menu that currently supports it is fzf. <br/> Shortcuts starting with alt, will exit the menu, shortcuts starting with ctrl will not. <br/> To change any of the defaults set the corresponding variable in your configuration file.</p>

<dl> 
<dt><b>download</b></dt> 
<dd>alt-d (download_shortcut)  </dd> 
<dt><b>watch video</b></dt> 
<dd>alt-v (video_shortcut)  </dd> 
<dt><b>audio only</b></dt> 
<dd>alt-m (audio_shortcut)  </dd> 
<dt><b>detatch</b></dt> 
<dd>alt-e (detach_shortcut)  </dd> 
<dt><b>print link</b></dt> 
<dd>alt-l (print_link_shortcut)  </dd> 
<dt><b>show formats</b></dt> 
<dd>alt-f (show_formats_shortcut)  </dd> 
<dt><b>show all info</b></dt> 
<dd>alt-i (info_shortcut)  </dd> 
<dt><b>new search</b></dt> 
<dd>alt-s (search_again_shortcut)  </dd> 
<dt><b>scrape next page</b></dt> 
<dd>ctrl-p (next_page_action_shortcut)  </dd>
</dl> <h2>OPTIONS</h2>
<p>Information</p> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help text.</dd> 
<dt><b>--version</b></dt> 
<dd>Show ytfzf's version.</dd>
</dl> 
<p>How to play the selected videos.</p> <dl> 
<dt><b>-d</b>, <b>--download</b></dt> 
<dd>Download the selected videos. This can also be set in the config file with <b>is_download</b>.</dd> 
<dt><b>-m</b>, <b>--audio-only</b></dt> 
<dd>Play audio only. This can also be set in the config file with <b>is_audio_only</b>.</dd> 
<dt><b>-f</b>, <b>--formats</b></dt> 
<dd>Show available formats before proceeding.</dd> 
<dt><b>--format-selection=<i>screen</i></b></dt> 
<dd>The format selection screen type to use.</dd>
</dl>

<p>Types:</p>
<dl> 
<dt><i>normal</i></dt> 
 
<dt><i>simple</i></dt> 

</dl> <p>This can also be set in the config file with <b>format_selection_screen</b>.</p>
<dl> 
<dt><b>--format-sort=<i>sort</i></b></dt> 
<dd>The --format-sort to use in ytdl. This can also be set in the config file with <b>format_selection_sort</b>.</dd> 
<dt><b>--video-pref=pref</b></dt> 
<dd>Set the ytdl video format to pref. This can also be set in the config file with <b>video_pref</b>.</dd> 
<dt><b>--audio-pref=pref</b></dt> 
<dd>Set the ytdl audio format to pref. This can also be set in the config file with <b>audio_pref</b>.</dd> 
<dt><b>--ytdl-pref=pref</b></dt> 
<dd>Set the ytdl format to pref. This can also be set in the config file with <b>ytdl_pref</b>.</dd> 
<dt><b>--detach</b></dt> 
<dd>Detach the video player from the terminal. This can also be set in the config file with <b>is_detach</b>.</dd> 
<dt><b>-u</b>, <b>--url-handler=handler</b></dt> 
<dd>The function/program to use as a url handler. This can also be set in the config file by adding <b>load_url_handler</b> &lt;handler&gt;<b>.</b></dd> 
<dt><b>-I</b><i> option</i></dt> 
<dd>Instead of playing the selected videos, get information about them in the selected format. The available options are:</dd>
</dl> <dl> 
<dt><i>L</i>|<i>l</i>|<i>link</i></dt> 
<dd>Prints the URL of the selected videos.</dd> 
<dt><i>VJ</i>|<i>vj</i>|<i>video-json</i></dt> 
<dd>Prints the json of the selected videos.</dd> 
<dt><i>J</i>|<i>j</i>|<i>json</i></dt> 
<dd>Prints the json of all the videos in the search results.</dd> 
<dt><i>F</i>|<i>f</i>|<i>format</i></dt> 
<dd>Prints the video format being used.</dd> 
<dt><i>R</i>|<i>r</i>|<i>raw</i></dt> 
<dd>Prints the data of the selected videos, as appears in the menu.</dd>
</dl> <dl> 
<dt><b>-L</b></dt> 
<dd>Alias for -I L</dd> 
<dt><b>--info-action=Iaction</b></dt> 
<dd>The action to do when --info-wait is 1. <b>info_wait_action</b>.</dd> 
<dt><b>--info-wait=<i>number</i></b></dt> 
<dd>Whether or not to wait after printing info requested with -I or -L. This can also be set in the config file with <b>info_wait</b>.</dd>
</dl> <dl> 
<dt><b>--url-handler-opts=opts</b></dt> 
<dd>Opts to pass to the url handler, by default this will pass extra opts to mpv. This can also be set in the config file with <b>url_handler_opts</b>.</dd>
</dl>

<p>Menu options</p> <dl> 
<dt><b>-l</b>, <b>--loop</b></dt> 
<dd>Reopen the menu when the video stops playing. This can also be set in the config file with <b>is_loop</b>.</dd> 
<dt><b>-s</b>, <b>--search-again</b></dt> 
<dd>After closing fzf make another search. This can also be set in the config file with <b>search_again</b>.</dd> 
<dt><b>-t</b>, <b>--show-thumbnails</b></dt> 
<dd>Show thumbnails. Doesn't work with <b>-D</b> or <b>-H</b>. This can also be set in the config file with <b>show_thumbnails</b>.</dd> 
<dt><b>--async-thumbnails</b></dt> 
<dd>Whether or not to download thumbnails asynchronously. <br/> Downloading asynchronously will open the menu before all thumbnails are downloaded. This can also be set in the config file with <b>async_thumbnails</b>.</dd> 
<dt><b>--skip-thumb-download</b></dt> 
<dd>Whether or not to skip the thumbnail download. This is used if you want to not have thumbnails, or use custom thumbnails in $YTFZF_CUSTOM_THUMBNAILS_DIR. <br/> For more info see CUSTOM THUMBNAILS in ytfzf(5) <br/> This can also be set in the config file with <b>skip_thumb_download</b>.</dd> 
<dt><b>--notify-playing</b></dt> 
<dd>Show notifications when a video is about to be played, and other notifications relating to playing videos. This can also be set in the config file with <b>notify_playing</b>.</dd> 
<dt><b>--preview-side=side</b></dt> 
<dd>The preview side in fzf. <br/> Options:</dd>
</dl> <dl> 
<dt><i>left</i></dt> 
 
<dt><i>right</i></dt> 
 
<dt><i>up</i></dt> 
 
<dt><i>down</i></dt> 

</dl>
<p>This can also be changed in the config file with <b>fzf_preview_side</b>.</p><dl> 
<dt><b>-T</b>, <b>--thumb-viewer=program</b></dt> 
<dd>Use program for displaying thumbnails. <br/> Built-in programs:</dd>
</dl> <dl> 
<dt><i>chafa,</i>chafa-16,<i>chafa-tty</i></dt> 
<dd>chafa, chafa with 16 colors, chafa with 4 colors.</dd> 
<dt><i>catimg,</i>catimg-256</dt> 
<dd>catimg, catimg with 256 colors.</dd> 
<dt><i>imv</i></dt> 
<dd>Good with tiling window managers.</dd> 
<dt><i>mpv</i></dt> 
<dd>Similar to imv.</dd> 
<dt><i>swayimg</i></dt> 
<dd>Only works on the sway wayland compositor.</dd> 
<dt><i>swayimg-hyprland</i></dt> 
<dd>Only works on the hyprland compositor. Uses swayimg to render an image.</dd> 
<dt><i>&lt;custom&gt;</i></dt> 
<dd>Additional viewers can be put into $YTFZF_THUMBNAIL_VIEWERS_DIR.</dd>
</dl>
<p>This can also be changed in the config file by adding
<br/>
<b>load_thumbnail_viewer</b> &lt;viewer&gt;<b>.</b></p><dl> 
<dt><b>-D</b>, <b>--external-menu</b></dt> 
<dd>Use an external menu instead of fzf. The default is <i>dmenu</i>. This can also be set in the config file with <b>interface=&quot;ext&quot;</b>.</dd> 
<dt><b>-i</b>, <b>--interface=interface</b></dt> 
<dd>Use a custom interface script, which would be in $YTFZF_CUSTOM_INTERFACES_DIR. This can also be set in the config file by adding <b>load_interface</b> &lt;interface&gt;<b>.</b></dd> 
<dt><b>--sort</b></dt> 
<dd>Sorts videos (after scraping) by upload date. This can also be set in the config file by adding <b>is_sort</b>.</dd> 
<dt><b>--sort-name=name</b></dt> 
<dd>Calls a function set in $YTFZF_CONFIG_FILE. Or sources a script in $YTFZF_SORT_NAMES_DIR (if it exists). See SORT NAMES in ytfzf(5) for more information.</dd> 
<dt><b>--fancy-subs</b></dt> 
<dd>Whether or not to have a separator between each subscription. When this option is used it automatically disables --sort as it will mess up this option. <br/> This can also be set in the config file with <b>fancy_subs</b>.</dd> 
<dt><b>--disable-back</b></dt> 
<dd>Whether or not to disable the back button in submenus. <br/> This can also be set in the config file with <b>enable_back_button</b>. <b>--disable-actions</b> Whether or not to disable actions such as submenus and the back button. <br/> This can also be set in the config file with <b>enable_actions</b>.</dd> 
<dt><b>--disable-submenus</b></dt> 
<dd>Whether or not to disable submenus. <br/> Submenus are the menus that happen after a playlist or channel (currently only supported by youtube/invidious) is selected <br/> This can also be set in the config file with <b>enable_submenus</b>.</dd> 
<dt><b>--keep-vars</b></dt> 
<dd>Whether or not options passed into ytfzf also get passed into submenus. This can also be set in the config file with <b>keep_vars</b>.</dd> 
<dt><b>--submenu-opts=opts</b></dt> 
<dd>The opts to use in the submenu. <br/> This can also be set in the config file with <b>submenu_opts</b>.</dd> 
<dt><b>--submenu-scraping-opts=opts</b></dt> 
<dd><b>DEPRECATED (use --submenu-opts instead)</b> Does the same thing as --submenu-opts. <br/> This can also be set in the config file with <b>submenu_scraping_opts</b>.</dd>
</dl> 
<p>Auto selecting</p> <dl> 
<dt><b>-a</b>, <b>--auto-select</b></dt> 
<dd>Auto-play the first result.</dd> 
<dt><b>-A</b>, <b>--select-all</b></dt> 
<dd>Select all results.</dd> 
<dt><b>-r</b>, <b>--random-select</b></dt> 
<dd>Auto-play a random result.</dd> 
<dt><b>-S</b> <i>sed address</i><b>, </b>--select=<i>sed address</i></dt> 
<dd>Auto-play a specific video.</dd>
</dl>

<p>Examples:</p>
<dl> 
<dt><i>2</i></dt> 
<dd>Select the second video</dd> 
<dt><i>$</i></dt> 
<dd>Select the last video</dd> 
<dt><i>/^h/</i></dt> 
<dd>Select all videos starting with h</dd>
</dl> 
<dl> 
<dt><b>-n</b> <i>number</i><b>, </b>--link-count=<i>number</i></dt> 
<dd>The <i>number</i> of videos to select with <b>-a</b> or <b>-r</b>.</dd>
</dl> 

<p>Scrapers</p> <dl> 
<dt><b>-c</b><i> scrapers</i><b>, </b><i>--scrape=scrapers</i></dt> 
<dd>Set which scraper to use. Multiple scrapers can be separated by comma (,). The currently supported builtin scrapers are:</dd>
</dl> <dl> 
<dt><i>youtube</i>|<i>Y</i></dt> 
<dd>Scrapes invidious' api with a search query</dd> 
<dt><i>youtube-channel</i></dt> 
<dd>Scrapes a youtube channel with youtube</dd> 
<dt><i>invidious-channel</i></dt> 
<dd>Scrapes a youtube channel with $invidious_instance <br/> When this scrape is active the search query is the link to a channel.</dd> 
<dt><i>video-recommended</i>|<i>R</i></dt> 
<dd>Scrapes recommended videos from an invidious video link</dd> 
<dt><i>youtube-playlist</i>|<i>invidious-playlist</i></dt> 
<dd>Scrapes a youtube playlist <br/> When this scrape is active the search query is the link to a playlist.</dd> 
<dt><i>youtube-trending</i>|<i>T</i></dt> 
<dd>Scrapes invidious' api to get youtube trending. <br/> When this scrape is active the search query is the tab of trending to scrape.</dd> 
<dt><i>from-cache</i></dt> 
<dd>Scrapes a previous scrape that happened using --keep-cache from the saved cache.</dd> 
<dt><i>M</i>|<i>multi</i></dt> 
<dd>Uses ytfzf recursively to scrape multiple things with multiple different options <br/> See <i>ytfzf -c M :help</i> for more info <br/> Tabs:</dd>
</dl> <dl> 
<dt><i>gaming</i></dt> 
 
<dt><i>music</i></dt> 
 
<dt><i>movies</i></dt> 

</dl> <dl> 
<dt><i>youtube-subscriptions</i>|<i>S</i>|<i>SI</i></dt> 
<dd><i>SI</i> Scrapes invidious for channels instead of youtube. Scraping youtube may result in rate limiting.</dd> 
<dt><i>scrape-list</i>|<i>SL</i></dt> 
<dd>uses your $YTFZF_SCRAPELIST_FILE as scrape and search input. See &quot;scrape lists&quot; ytfzf(5) for more information.</dd> 
<dt><i>peertube</i>|<i>P</i></dt> 
 
<dt><i>odysee</i>|<i>lbry</i>|<i>O</i></dt> 
 
<dt><i>history</i>|<i>H</i></dt> 
<dd>(Only if $enable_hist is enabled)</dd> 
<dt><i>url</i>|<i>U</i></dt> 
<dd>Opens the url in the video player and exits</dd> 
<dt><i>u</i></dt> 
<dd>Treats the url as an item, and will open fzf, or the external menu.</dd> 
<dt><i>comments</i></dt> 
<dd>Scrapes the comments of a video link from youtube</dd>
</dl> <dl> 
<dt><b>-H</b>, <b>--history</b></dt> 
<dd>Alias for -c H. <br/> Scrapes history file.</dd> 
<dt><b>--scrape+=scrapers</b></dt> 
<dd>Same as -c, but keeps the default scrape as well.</dd> 
<dt><b>--scraper-=scrapers</b></dt> 
<dd>Removes scraper from list of scrapers to use</dd> 
<dt><b>--multi-search</b></dt> 
<dd>Whether or not to use multi search. <br/> To use multi search, separate each search with a comma, this works well when using multiple scrapers. <br/> This can also be set in the config file with <b>multi_search</b>.</dd> 
<dt><b>--force-youtube</b></dt> 
<dd>When using the <i>youtube</i> scraper, convert the invidious links to youtube links before playing/downloading.</dd> 
<dt><b>--force-invidious</b></dt> 
<dd>When using the <i>youtube</i> scraper, use whatever invidious instance was chosen instead of converting to youtube links.</dd>
</dl> 
<p>Scraper Options</p> <p>Currently, --video-duration, --type, --thumbnail-quality, and --features only applies to the scrape: youtube/Y</p>
<dl> 
<dt><b>--pages=amount</b></dt> 
<dd>Amount of pages to scrape on youtube/invidious, and the comments scraper. This can also be set in the config file with <b>pages_to_scrape</b>.</dd> 
<dt><b>--pages-start=page</b></dt> 
<dd>The page to start on. This can also be set in the config file with <b>pages_start</b>.</dd> 
<dt><b>--max-threads=amount</b></dt> 
<dd>Amount of threads that can be used to scrape youtube search, playlists, and channels. (this does not apply to the subscription scraper). <br/> This can also be set in the config file with <b>max_thread_count</b>.</dd> 
<dt><b>--single-threaded</b></dt> 
<dd>Set the max_thread_count to 1, this has the same effect as making everything single threaded. (this does not apply to the subscription scraper). <br/> This can also bet set in the config file with <b>max_thread_count=1</b>.</dd> 
<dt><b>--odysee-video-count=amount</b></dt> 
<dd>Amount of videos to scrape on odysee. This can also be set in the config file with <b>odysee_video_search_count</b>.</dd> 
<dt><b>--nsfw</b></dt> 
<dd>Whether or not to search for nsfw videos. <br/> Only works with odysee/O This can also be set in the config file with <b>nsfw</b>.</dd> 
<dt><b>--sort-by=sort</b></dt> 
<dd>Works with youtube/Y and odysee/O. <br/> To use a different sort for each scrape, use comma (,) to separate the sorts. <br/> As apposed to --sort, this happens during the search, not after. Results should sort by:</dd>
</dl> <dl> 
<dt><i>relevance</i></dt> 
 
<dt><i>rating</i> (youtube only)</dt> 
 
<dt><i>upload_date</i></dt> 
 
<dt><i>oldest_first</i> (odysee only)</dt> 
 
<dt><i>view_count</i> (youtube only)</dt> 

</dl> <dl> 
<dt><b>--upload-date=time-frame</b></dt> 
<dd>Works with youtube/Y and odysee/O <br/> To use a different sort for each scrape, use comma (,) to separate the dates. <br/> Search for videos within the last:</dd>
</dl> <dl> 
<dt><i>hour</i></dt> 
 
<dt><i>today</i></dt> 
 
<dt><i>week</i></dt> 
 
<dt><i>month</i></dt> 
 
<dt><i>year</i></dt> 

</dl> <dl> 
<dt><b>--video-duration=duration</b></dt> 
<dd>Whether or not to search for long or short videos. Possible options:</dd>
</dl> <dl> 
<dt><i>short</i></dt> 
 
<dt><i>long</i></dt> 

</dl> <dl> 
<dt><b>--type=type</b></dt> 
<dd>The type of results to get.</dd>
</dl> <dl> 
<dt><i>video</i></dt> 
 
<dt><i>playlist</i></dt> 
 
<dt><i>channel</i></dt> 
 
<dt><i>all</i></dt> 

</dl> <dl> 
<dt><b>--thumbnail-quality=</b><i>quality</i></dt> 
<dd>Select the quality of the thumbnails. Available options:</dd>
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
</dl> <dl> 
<dt><b>--features=features</b></dt> 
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

</dl> <dl> 
<dt><b>--region</b></dt> 
<dd>The region (country code) to search. <br/> Supported by the scrapes youtube/Y and youtube-trending/T</dd>
</dl> 
<p>Miscellaneous</p> <dl> 
<dt><b>--ii=instance</b><i>,</i><b>--invidious-instance=instance</b></dt> 
<dd>Use a different invidious instance.</dd> 
<dt><b>--rii</b><i>,</i><b>--refresh-inv-instance</b></dt> 
<dd>If this flag is provided, refresh instance cache with healthy instances using Invidious API</dd> 
<dt><b>--available-inv-instances</b></dt> 
<dd>Prints the invidious instances that may be used and exits.</dd> 
<dt><b>--channel-link=link</b></dt> 
<dd>Converts channel links from 'https://youtube.com/c/name' to 'https://youtube.com/channel/id'</dd> 
<dt><b>-q</b></dt> 
<dd>Use search history instead of a search. This can also be set in the config file with <b>search_source=hist</b>.</dd> 
<dt><b>--search-source</b></dt> 
<dd>The source to use for the search query. Valid values include:</dd>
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
<dt>&lt;custom&gt;</dt> 
<dd>A custom search source may be used if a function called get_search_from_&lt;source&gt; exists. The function must set the _search variable to a search.</dd>
</dl> <dl> 
<dt><b>-x</b>, <b>--history-clear=&lt;search|watch&gt;</b></dt> 
<dd>Clear search and watch history (if -x or --history-clear is used) <br/> To specify either search or watch history use --history-clear=&lt;search|watch&gt;</dd> 
<dt><b>--keep-cache</b></dt> 
<dd>Whether or not to keep cache after <i>ytfzf</i> exists. This can also be set in the config file with <b>keep_cache</b>.</dd> 
<dt><b>--ytdl-opts=</b><i>option</i></dt> 
<dd>Pass command-line options to youtube-dl when downloading. <pre>example: <b>--ytdl-opts=</b><i></i>
    </pre> </dd> 
<dt><b>--ytdl-path=</b><i>path</i></dt> 
<dd>Specify the path to youtube-dl or a fork of youtube-dl for downloading. <br/> This can also be set in the config file with <b>ytdl_path</b>.</dd> 
<dt><b>-e</b><i>, </i><b>--ext=extension</b></dt> 
<dd>Load an extension. <br/> You may also add <i>load_extension extension</i> to your config file.</dd> 
<dt><b>--list-addons</b></dt> 
<dd>Lists all addons and exits.</dd> 
<dt><b>--thumbnail-log</b></dt> 
<dd>Sets the file to log thumbnail debug info to. This can also be set in the config file with <b>thumbnail_debug_log</b>.</dd>
</dl>  <h2>CONFIGURATION</h2>
<p>The default behaviour of <b>ytfzf</b> can be changed by modifying the config file. See <b>ytfzf</b>(5) for more information.</p>
 <h2>ADDONS</h2>
<p>There are a few types of addons, <br/> <b>interfaces (-i, --interface)</b> <br/> <b>scrapers (-c, --scrape)</b> <br/> <b>sort-names (--sort-name)</b> <br/> <b>thumbnail-viewers (-T, --thumb-viewer)</b> <br/> <b>url-handlers (-u, --url_handler)</b> <br/> <b>extensions (-e, --ext)</b></p>

<p>To install an addon, place the addon in <i>$YTFZF_SYSTEM_ADDON_DIR/&lt;addon-type&gt;/addon-name</i></p>
<p>To use an addon, use one of the options listed above, or add <br/> <b>load_interface &lt;interface&gt;</b> <br/> <b>scrape=&lt;scraper&gt;</b> <br/> <b>load_sort_name &lt;sort-name&gt;</b> <br/> <b>load_thumbnail_viewer &lt;viewer&gt;</b> <br/> <b>load_url_handler &lt;url-handler&gt;</b> <br/> <b>load_extension &lt;ext&gt;</b> <br/> In your configuration file</p>

 <h2>EXIT CODES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>General error</dd> 
<dt><b>2</b></dt> 
<dd>Invalid --option, option value, or configuration error.</dd> 
<dt><b>3</b></dt> 
<dd>Missing dependency</dd> 
<dt><b>5</b></dt> 
<dd>Empty search  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>$YTFZF_CONFIG_DIR</b></dt> 
<dd>The directory to store config files. The default is <i>$XDG_CONFIG_HOME/ytfzf (or ~/.config/ytfzf)</i></dd> 
<dt><b>$YTFZF_CONFIG_FILE</b></dt> 
<dd>The configuration file to use. The default is <i>$YTFZF_CONFIG_DIR/conf.sh</i></dd> 
<dt><b>$YTFZF_SUBSCRIPTIONS_FILE</b></dt> 
<dd>The subscriptions file to use. The default is <i>$YTFZF_CONFIG_DIR/subscriptions</i></dd> 
<dt><b>$YTFZF_SCRAPELIST_FILE</b></dt> 
<dd>The scrapelist file to use. The default is <i>$YTFZF_CONFIG_DIR/scrapelist</i></dd> 
<dt><b>$YTFZF_THUMBNAIL_VIEWERS_DIR</b></dt> 
<dd>The directory to keep additional thumbnail viewers. The default is <i>$YTFZF_CONFIG_DIR/thumbnail-viewers</i></dd> 
<dt><b>$YTFZF_CUSTOM_SCRAPERS_DIR</b></dt> 
<dd>The directory to store custom scraper scripts in The default is <i>$YTFZF_CONFIG_DIR/scrapers</i></dd> 
<dt><b>$YTFZF_CUSTOM_INTERFACES_DIR</b></dt> 
<dd>The directory to store custom interface scripts in the default is <i>$YTFZF_CONFIG_DIR/interfaces</i></dd> 
<dt><b>$YTFZF_SORT_NAMES_DIR</b></dt> 
<dd>The directory to store custom sort-name scripts in the default is <i>$YTFZF_CONFIG_DIR/sort-names</i></dd> 
<dt><b>$YTFZF_URL_HANDLERS_DIR</b></dt> 
<dd>The directory to store custom url handlers in the default is <i>$YTFZF_CONFIG_DIR/url-handlers</i></dd> 
<dt><b>$YTFZF_CUSTOM_THUMBNAILS_DIR</b></dt> 
<dd>The directory to store custom thumbnails the default is <i>$YTFZF_CONFIG_DIR/thumbnails</i></dd> 
<dt><b>$YTFZF_EXTENSIONS_DIR</b></dt> 
<dd>The directory to store extensions the default is <i>$YTFZF_CONFIG_DIR/extensions</i></dd> 
<dt><b>$YTFZF_SYSTEM_ADDON_DIR</b></dt> 
<dd>The directory to store system installed addons. The default may vary depending on how you installed ytfzf.</dd> 
<dt><b>$YTFZF_CHECK_VARS_EXISTS</b></dt> 
<dd>Whether or not to check if variables are set in the environment before setting default values. The default is <i>1</i></dd> 
<dt><b>$YTFZF_TEMP_DIR</b></dt> 
<dd>The temporary directory The default is is <i>$TMPDIR/ytfzf-$user-id.</i> <br/> If $TMPDIR is not defined it will use /tmp  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>~/.config/ytfzf/conf.sh</i></dt> 
<dd>The configuration file. If submenu-conf.sh does not exist, this will also be used as the config in submenus</dd> 
<dt><i>~/.config/ytfzf/submenu-conf.sh</i></dt> 
<dd>The submenu configuration file</dd> 
<dt><i>~/.config/ytfzf/subscriptions</i></dt> 
<dd>The subscriptions file.  </dd>
</dl> <h2>CACHE</h2>
<p>Each instance of ytfzf has its own directory in $YTFZF_TEMP_DIR, if $keep_cache is enabled, it uses $cache_dir instead. <br/> The structure of each instance folder looks like this: (&lt;&gt; represents a placeholder, ? means optional) <br/> If an addon scraper is used, it may use undocumented files.</p> <pre>$cache_dir
| -- watch_hist
| -- &lt;search&gt;-&lt;pid&gt;
|  | -- created-at
|  | -- searches.list
|  | -- post-scrape
|  | -- &lt;submenu-search&gt;-&lt;submenu-pid&gt;?
|  | -- thumbnails?
|  | -- environment
|  | -- tmp
|  |  | -- curl_config
|  |  | -- &lt;scrape&gt;.html
|  |  | -- &lt;scrape&gt;.json
|  |  | -- &lt;scrape&gt;.json.final?
|  |  | -- menu_keypress
|  |  | -- all-ids.list
|  |  | -- downloaded-ids.list
|  | -- ids
|  | -- videos_json
</pre> <p>An explanation of each directory/file:</p> <dl> 
<dt><i>created-at</i></dt> 
<dd>Contains the unix timestamp when the folder was created</dd> 
<dt><i>searches.list</i></dt> 
<dd>A list of all searches <br/> If --multi-search is enabled, each search is separated by a new line</dd> 
<dt><i>watch_hist</i></dt> 
<dd>The watch history file.</dd> 
<dt><i>&lt;search&gt;-&lt;pid&gt;</i></dt> 
<dd>An instance's parent folder. <br/> If no search was given it uses the name &quot;SCRAPE-&lt;scrape&gt;-&lt;pid&gt;&quot; instead.</dd> 
<dt><i>post-scrape</i></dt> 
<dd>A folder that contains files relating to the scraping of a selected result.</dd> 
<dt><i>&lt;submenu-search&gt;-&lt;submenu-pid&gt;</i></dt> 
<dd>Created when a submenu is opened (eg: when a channel/playlist is selected).</dd> 
<dt><i>thumbnails</i></dt> 
<dd>Stores the thumbnails for the instance (only with -t).</dd> 
<dt><i>environment</i></dt> 
<dd>Every variable that is set and it's value, in that instance of ytfzf</dd> 
<dt><i>tmp</i></dt> 
<dd>Stores less important temporarily used files.</dd> 
<dt><i>curl_config</i></dt> 
<dd>The configuration file for curl for downloading thumbnails (only with -t).</dd> 
<dt><i>&lt;scrape&gt;.html</i></dt> 
<dd>For scrapers that need to scrape websites, this is the output of curl.</dd> 
<dt><i>&lt;scrape&gt;.json</i></dt> 
<dd>The json scraped from a website.</dd> 
<dt><i>&lt;scrape&gt;.json.final</i></dt> 
<dd>The final json scraped from a website. (Is used when multiple threads are used for scraping)</dd> 
<dt><i>menu_keypress</i></dt> 
<dd>The key pressed in fzf.</dd> 
<dt><i>all-ids.json</i></dt> 
<dd>File that contains all scraped ids. Mainly to compare against downloaded-ids.json</dd> 
<dt><i>downloaded-ids.json</i></dt> 
<dd>File that contains which thumbnails have been downloaded</dd> 
<dt><i>ids</i></dt> 
<dd>The file that stores the id of each selected video.</dd> 
<dt><i>videos_json</i></dt> 
<dd>The file that stores a json of all videos displayed in fzf. <br/> This file is very helpful for making playlists as it is in the same format.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by pystardust. <i>&lt;</i>https://github.com/pystardust<i>&gt;</i></p>
 <h2>BUGS</h2>
<p>Report bugs on github <i>&lt;</i>https://github.com/pystardust/ytfzf/issues<i>&gt;</i></p>
 <h2>SEE ALSO</h2>
<p><b>ytfzf</b>(5) <b><a href="/docs/linux/man/1-youtube-dl/">youtube-dl</a></b>(1), <b><a href="/docs/linux/man/1-mpv/">mpv</a></b>(1) <b><a href="/docs/linux/man/1-fzf/">fzf</a></b>(1) <b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1)</p>
 <h2>COPYRIGHT</h2>
<p><b>ytfzf</b> is free software: you can redistribute it and/or modify it under the terms of the <i>GNU General Public License version 3</i> as published by the Free Software Foundation.</p>
<p><b>ytfzf</b> is distributed in the hope that it will be useful but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with <b>ytfzf</b>. If not, see <i>&lt;</i>https://www.gnu.org/licenses/<i>&gt;.</i></p>
