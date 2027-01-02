---
title: "pelican(1)"
name: "pelican"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pelican/"
description: "pelican – tool to generate a static blog"
---

<p>pelican – tool to generate a static blog</p> <h2>DESCRIPTION</h2>
<p>usage: pelican [-h] [-t THEME] [-o OUTPUT] [-s SETTINGS] [-d] [-v] [-q] [-D]</p>
<dl> 
 
<dd>[--version] [-r] [--print-settings [SETTING_NAME ...]] [--relative-urls] [--cache-path CACHE_PATH] [--ignore-cache] [--fatal errors|warnings] [--log-handler {plain,rich}] [--logs-dedup-min-level {DEBUG,INFO,WARNING,ERROR}] [-l] [-p PORT] [-b BIND] [-e [OVERRIDES ...]] [path]</dd>
</dl>
<p>A tool to generate a static blog, with restructured text input files.</p> <h3>positional arguments:</h3>
<dl> 
<dt>path</dt> 
<dd>Path where to find the content files. (default: None)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-t</b> THEME, <b>--theme-path</b> THEME</dt> 
<dd>Path where to find the theme templates. If not specified, it will use the default one included with pelican. (default: None)</dd> 
<dt><b>-o</b> OUTPUT, <b>--output</b> OUTPUT</dt> 
<dd>Where to output the generated files. If not specified, a directory will be created, named &quot;output&quot; in the current path. (default: None)</dd> 
<dt><b>-s</b> SETTINGS, <b>--settings</b> SETTINGS</dt> 
<dd>The settings of the application, this is automatically set to pelicanconf.py if a file exists with this name. (default: None)</dd> 
<dt><b>-d</b>, <b>--delete-output-directory</b></dt> 
<dd>Delete the output directory. (default: None)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show all messages. (default: None)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Show only critical errors. (default: None)</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Show all messages, including debug messages. (default: None)</dd> 
<dt><b>--version</b></dt> 
<dd>Print the pelican version and exit.</dd> 
<dt><b>-r</b>, <b>--autoreload</b></dt> 
<dd>Relaunch pelican each time a modification occurs on the content files. (default: False)</dd> 
<dt><b>--print-settings</b> [SETTING_NAME ...]</dt> 
<dd>Print current configuration settings and exit. Append one or more setting name arguments to see the values for specific settings only. (default: None)</dd> 
<dt><b>--relative-urls</b></dt> 
<dd>Use relative urls in output, useful for site development (default: False)</dd> 
<dt><b>--cache-path</b> CACHE_PATH</dt> 
<dd>Directory in which to store cache files. If not specified, defaults to &quot;cache&quot;. (default: None)</dd> 
<dt><b>--ignore-cache</b></dt> 
<dd>Ignore content cache from previous runs by not loading cache files. (default: False)</dd> 
<dt><b>--fatal</b> errors|warnings</dt> 
<dd>Exit the program with non-zero status if any errors/warnings encountered. (default: )</dd> 
<dt><b>--log-handler</b> {plain,rich}</dt> 
<dd>Which handler to use to format log messages. The `rich` handler prints output in columns. (default: rich)</dd> 
<dt><b>--logs-dedup-min-level</b> {DEBUG,INFO,WARNING,ERROR}</dt> 
<dd>Only enable log de-duplication for levels equal to or above the specified value (default: WARNING)</dd> 
<dt><b>-l</b>, <b>--listen</b></dt> 
<dd>Serve content files via HTTP and port 8000. (default: False)</dd> 
<dt><b>-p</b> PORT, <b>--port</b> PORT</dt> 
<dd>Port to serve HTTP files at. (default: 8000) (default: None)</dd> 
<dt><b>-b</b> BIND, <b>--bind</b> BIND</dt> 
<dd>IP to bind to when serving files via HTTP (default: 127.0.0.1) (default: None)</dd> 
<dt><b>-e</b> [OVERRIDES ...], <b>--extra-settings</b> [OVERRIDES ...]</dt> 
<dd>Specify one or more SETTING=VALUE pairs to override settings. VALUE must be in JSON notation: specify string values as SETTING='&quot;some string&quot;'; booleans as SETTING=true or SETTING=false; None as SETTING=null. (default: {})</dd>
</dl>
