---

title: "geeqie(1)"
name: "geeqie"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geeqie/"
description: "Geeqie – GTK based multiformat image viewer"
---

<p>Geeqie – GTK based multiformat image viewer</p> <h2>DESCRIPTION</h2>
<p>Geeqie is an interactive GTK based image viewer that supports multiple image formats, zooming, panning, thumbnails and sorting images into collections.</p>
<p>Generated for version:</p> <h3>Usage:</h3>
<dl> 
 
<dd>geeqie [OPTION…] [path…]</dd>
</dl>
<p>Geeqie is an image viewer.</p>
<dl> 
 
<dd>Version: Geeqie 3.1</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gapplication</b></dt> 
<dd>Show GApplication options</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt><b>--action=</b>&lt;ACTION&gt;</dt> 
<dd>execute keyboard action (https://www.geeqie.org/help/GuideReferenceRemoteKeyboardActions.html)</dd> 
<dt><b>--action-list</b></dt> 
<dd>list available keyboard actions (some are redundant)</dd> 
<dt><b>-b</b>, <b>--back</b></dt> 
<dd>previous image</dd> 
<dt><b>--cache-metadata</b></dt> 
<dd>clean the metadata cache</dd> 
<dt><b>--cache-render=</b>&lt;folder&gt;</dt> 
<dd>render thumbnails</dd> 
<dt><b>--cache-render-recurse=</b>&lt;folder&gt;</dt> 
<dd>render thumbnails recursively</dd> 
<dt><b>--cache-render-shared=</b>&lt;folder&gt;</dt> 
<dd>render thumbnails (see Help)</dd> 
<dt><b>--cache-render-shared-recurse=</b>&lt;folder&gt;</dt> 
<dd>render thumbnails recursively (see Help)</dd> 
<dt><b>--cache-shared</b>=<i>clean</i>|clear</dt> 
<dd>clear or clean shared thumbnail cache</dd> 
<dt><b>--cache-thumbs</b>=<i>clear</i>|clean</dt> 
<dd>clear or clean thumbnail cache</dd> 
<dt><b>--close-window</b></dt> 
<dd>close window</dd> 
<dt><b>--config-load=</b>&lt;FILE&gt;</dt> 
<dd>load configuration from FILE</dd> 
<dt><b>-d</b>, <b>--delay=</b>&lt;[H:][M:][N][.M]&gt;</dt> 
<dd>set slide show delay to Hrs Mins N.M seconds,</dd> 
<dt><b>--dupes=</b>&lt;FOLDER&gt;</dt> 
<dd>find duplicates in folder</dd> 
<dt><b>--dupes-export</b></dt> 
<dd>export duplicates search result</dd> 
<dt><b>--dupes-recurse=</b>&lt;FOLDER&gt;</dt> 
<dd>find duplicates in folder recursively</dd> 
<dt><b>--file=</b>&lt;FILE&gt;|&lt;URL&gt;</dt> 
<dd>open FILE or URL bring Geeqie window to the top</dd> 
<dt><b>--File=</b>&lt;FILE&gt;|&lt;URL&gt;</dt> 
<dd>open FILE or URL do not bring Geeqie window to the top</dd> 
<dt><b>--file-extensions</b></dt> 
<dd>list known file extensions</dd> 
<dt><b>--first</b></dt> 
<dd>first image</dd> 
<dt><b>-f</b>, <b>--fullscreen</b></dt> 
<dd>start / toggle in fullscreen mode</dd> 
<dt><b>--geometry=</b>&lt;W&gt;x&lt;H&gt;[+&lt;XOFF&gt;+&lt;YOFF&gt;]</dt> 
<dd>set main window location and geometry</dd> 
<dt><b>--get-collection=</b>&lt;COLLECTION&gt;</dt> 
<dd>get collection content</dd> 
<dt><b>--get-collection-list</b></dt> 
<dd>get collection list</dd> 
<dt><b>--get-destination=</b>&lt;FILE&gt;</dt> 
<dd>get destination path of FILE (https://www.geeqie.org/help/GuidePluginsConfig.html)</dd> 
<dt><b>--get-file-info</b></dt> 
<dd>get file info</dd> 
<dt><b>--get-filelist</b>=<i>[</i>&lt;FOLDER&gt;]</dt> 
<dd>get list of files and class</dd> 
<dt><b>--get-filelist-recurse</b>=<i>[</i>&lt;FOLDER&gt;]</dt> 
<dd>get list of files and class recursive</dd> 
<dt><b>--get-rectangle</b></dt> 
<dd>get rectangle coordinates</dd> 
<dt><b>--get-render-intent</b></dt> 
<dd>get render intent</dd> 
<dt><b>--get-selection</b></dt> 
<dd>get list of selected files</dd> 
<dt><b>--get-sidecars=</b>&lt;FILE&gt;</dt> 
<dd>get list of sidecars of FILE</dd> 
<dt><b>--get-window-list</b></dt> 
<dd>get list of windows</dd> 
<dt><b>--id=</b>&lt;ID&gt;</dt> 
<dd>window id for following commands</dd> 
<dt><b>--last</b></dt> 
<dd>last image</dd> 
<dt><b>-o</b>, <b>--log-file=</b>&lt;file&gt;</dt> 
<dd>save log data to file</dd> 
<dt><b>--lua=</b>&lt;FILE&gt;,&lt;lua script&gt;</dt> 
<dd>run lua script on FILE</dd> 
<dt><b>--new-window</b></dt> 
<dd>new window</dd> 
<dt><b>-n</b>, <b>--next</b></dt> 
<dd>next image</dd> 
<dt><b>--pixel-info</b></dt> 
<dd>print pixel info of mouse pointer on current image</dd> 
<dt><b>--print0</b></dt> 
<dd>terminate returned data with null character instead of newline</dd> 
<dt><b>-q</b>, <b>--quit</b></dt> 
<dd>quit</dd> 
<dt><b>--raise</b></dt> 
<dd>bring the Geeqie window to the top</dd> 
<dt><b>--selection-add</b>=<i>[</i>&lt;FILE&gt;]</dt> 
<dd>adds the current file (or the specified file) to the current selection</dd> 
<dt><b>--selection-clear</b></dt> 
<dd>clears the current selection</dd> 
<dt><b>--selection-remove</b>=<i>[</i>&lt;FILE&gt;]</dt> 
<dd>removes the current file (or the specified file) from the current selection</dd> 
<dt><b>-w</b>, <b>--show-log-window</b></dt> 
<dd>show log window</dd> 
<dt><b>--slideshow-recurse=</b>&lt;FOLDER&gt;</dt> 
<dd>start recursive slide show in FOLDER</dd> 
<dt><b>-s</b>, <b>--slideshow</b></dt> 
<dd>toggle slide show</dd> 
<dt><b>--tell</b></dt> 
<dd>print filename [and Collection] of current image</dd> 
<dt><b>-t</b>, <b>--tools</b></dt> 
<dd>toggle tools</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version info</dd> 
<dt><b>--view=</b>&lt;FILE&gt;</dt> 
<dd>open FILE in new window</dd>
<dd>All other command line parameters are used as plain files if they exist, or a URL or a folder. The name of a collection, with or without either path or extension (.gqv) may be used.</dd> 
 
<dd>If more than one folder is on the command line, only the last will be used.</dd> 
 
<dd>If more than one file is on the command line:</dd> 
 
<dd>If they are in the same folder, that folder will be opened and those files will be selected. If they are not in the same folder, a new Collection containing those files will be opened.</dd> 
 
<dd>To run Geeqie as a new instance, use: GQ_NEW_INSTANCE=y[es] geeqie Normally a single set of configuration files is used for all instances. However, the environment variables XDG_CONFIG_HOME, XDG_CACHE_HOME, XDG_DATA_HOME can be used to modify this behavior on an individual basis e.g. XDG_CONFIG_HOME=/tmp/a XDG_CACHE_HOME=/tmp/b GQ_NEW_INSTANCE=y geeqie</dd> 
 
<dd>To run or stop Geeqie in cache maintenance (non-GUI) mode use: GQ_CACHE_MAINTENANCE=y[es] geeqie <b>--help</b> Note that bash command line completion does not work in this mode.</dd> 
 
<dd>User manual: https://www.geeqie.org/help/GuideIndex.html</dd> 
 
<dd>: https://www.geeqie.org/help-pdf/help.pdf</dd></dl> <h2>BUGS</h2>
<p>Please send bug reports and feedback to https://github.com/BestImageViewer/geeqie/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1999-2004 by John Ellis. Copyright (C) 2004-2026 by The Geeqie Team. Use this software at your own risk! This software released under the GNU General Public License. Please read the COPYING file for more information.</p>
