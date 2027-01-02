---
title: "rabbit(1)"
name: "rabbit"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rabbit/"
description: "rabbit – presentation tool using RD, simple text format"
---

<p>rabbit – presentation tool using RD, simple text format</p> <h2>SYNOPSIS</h2>
<pre><code>rabbit [options] [SOURCE_INFOS]</code></pre><h2>DESCRIPTION</h2>
<p>Theme</p>
<dl> 
<dt><b>-I</b>, <b>--include</b>=<i>PATH</i></dt> 
<dd>Add [PATH] to load path.</dd> 
<dt><b>-t</b>, <b>--theme</b>=<i>THEME</i></dt> 
<dd>Use [THEME] as theme. (default)</dd> 
<dt><b>--comment-theme</b>=<i>THEME</i></dt> 
<dd>Use [THEME] for comment. ()</dd> 
<dt><b>--allotted-time</b>=<i>TIME</i></dt> 
<dd>Use [TIME] as allotted time. ()</dd>
</dl>
<p>Source</p>
<dl> 
<dt><b>-T</b>, <b>--type</b>=<i>TYPE</i></dt> 
<dd>Specify source type as [TYPE]. Select from [auto, memory, uri, file, argf]. Note: case insensitive. (auto)</dd> 
<dt>When select Memory</dt> 
<dd>specify [FILENAME_OR_NOT] as [SOURCE_INFOS].</dd> 
<dt>When select URI</dt> 
<dd>specify URI as [SOURCE_INFOS].</dd> 
<dt>When select File</dt> 
<dd>specify [FILENAME] as [SOURCE_INFOS].</dd> 
<dt>When select ARGF</dt> 
<dd>specify none (get from STDIN) or [FILE_NAMES] as [SOURCE_INFOS].</dd> 
<dt><b>-e</b>, <b>--encoding</b>=<i>ENCODING</i></dt> 
<dd>Specify source encoding as [ENCODING]. (auto)</dd> 
<dt><b>-B</b>, <b>--base</b>=<i>BASE</i></dt> 
<dd>Specify base URI or path of source as [BASE]. (auto)</dd>
</dl>
<p>Initial state</p>
<dl> 
<dt><b>-f</b>, <b>--[no-]full-screen</b></dt> 
<dd>Toggle full screen mode. (off)</dd> 
<dt><b>--[no-]index-mode</b></dt> 
<dd>Toggle index mode. (off)</dd> 
<dt><b>--initial-slide</b>=<i>N</i></dt> 
<dd>Show the Nth slide. (zero-based) (0)</dd>
</dl>
<p>Size</p>
<dl> 
<dt><b>-g</b>, <b>--geometry</b>=<i>GEOMETRY</i></dt> 
<dd>Set window geometry [GEOMETRY]. Format: WIDTHxHEIGHT+X+Y (nil)</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>WIDTH</i></dt> 
<dd>Set window width to [WIDTH]. (800)</dd> 
<dt><b>-h</b>, <b>--height</b>=<i>HEIGHT</i></dt> 
<dd>Set window height to [HEIGHT]. (600)</dd> 
<dt><b>-S</b>, <b>--size</b>=<i>WIDTH</i>,HEIGHT</dt> 
<dd>Set window width and height to [WIDTH] and [HEIGHT]. (800,600)</dd>
</dl>
<p>Save</p>
<dl> 
<dt><b>-s</b>, <b>--save-as-image</b></dt> 
<dd>Save as image and exit.</dd> 
<dt><b>-i</b>, <b>--saved-image-type</b>=<i>TYPE</i></dt> 
<dd>Specify saved image type as [TYPE]. (png)</dd> 
<dt><b>-bBASE_NAME</b>,</dt> 
<dd>Specify saved image base name as [BASE_NAME].</dd> 
<dt><b>--saved-image-base-name</b></dt> 
<dd>(Title of slide)</dd>
</dl>
<p><b>--saved-image-basename</b></p>
<dl> 
<dt><b>--[no-]output-html</b></dt> 
<dd>Output HTML for viewing saved images. (false)</dd> 
<dt><b>--[no-]output-index-html</b></dt> 
<dd>Output index HTML for navigating slides. (false)</dd> 
<dt><b>--rss-base-uri</b>=<i>URI</i></dt> 
<dd>Specify base URI of RSS as [URI]. RSS is generated only when HTML is output. ()</dd> 
<dt><b>--source-filename</b>=<i>FILENAME</i></dt> 
<dd>Specify source filenam as [FILENAME]. ()</dd>
</dl>
<p>Print</p>
<dl> 
<dt><b>-p</b>, <b>--print</b></dt> 
<dd>Print and exit.</dd> 
<dt><b>-o</b>, <b>--output-filename</b>=<i>FILENAME</i></dt> 
<dd>Specify printed out filename as [FILENAME]. (#{Title of slide}.pdf)</dd> 
<dt><b>--slides-per-page</b>=<i>SLIDES</i></dt> 
<dd>Set slides per page. (1)</dd> 
<dt><b>--[no-]draw-scaled-image</b></dt> 
<dd>Draw scaled image. Better look for displaying but lesser look for printing. (auto)</dd>
</dl>
<p>Paper</p>
<dl> 
<dt><b>--paper-width</b>=<i>WIDTH</i></dt> 
<dd>Set paper width to [WIDTH] Pt. (landscape A4 width)</dd> 
<dt><b>--paper-height</b>=<i>HEIGHT</i></dt> 
<dd>Set paper height to [HEIGHT] Pt. (landscape A4 height)</dd> 
<dt><b>--paper-size</b>=<i>WIDTH</i>,HEIGHT</dt> 
<dd>Set paper width and height to [WIDTH] Pt and [HEIGHT] Pt. (landscape A4 size)</dd>
</dl>
<p>Margin</p>
<dl> 
<dt><b>--margin-left</b>=<i>MARGIN</i></dt> 
<dd>Set left margin for slides per page mode print. (auto)</dd> 
<dt><b>--margin-right</b>=<i>MARGIN</i></dt> 
<dd>Set right margin for slides per page mode print. (auto)</dd> 
<dt><b>--margin-top</b>=<i>MARGIN</i></dt> 
<dd>Set top margin for slides per page mode print. (auto)</dd> 
<dt><b>--margin-bottom</b>=<i>MARGIN</i></dt> 
<dd>Set bottom margin for slides per page mode print. (auto)</dd> 
<dt><b>--margin</b>=[ALL]</dt> 
 
<dt><b>--margin</b>=[TOP_BOTTOM],[LEFT_RIGHT]</dt> 
 
<dt><b>--margin</b>=[TOP],[LEFT_RIGHT],[BOTTOM]</dt> 
 
<dt><b>--margin</b>=[TOP],[RIGHT],[BOTTOM],[LEFT]</dt> 
<dd>Set margin for slides per page mode print.</dd> 
<dt><b>--page-margin-left</b>=<i>MARGIN</i></dt> 
<dd>Set left page margin. (auto)</dd> 
<dt><b>--page-margin-right</b>=<i>MARGIN</i></dt> 
<dd>Set right page margin. (auto)</dd> 
<dt><b>--page-margin-top</b>=<i>MARGIN</i></dt> 
<dd>Set top page margin. (auto)</dd> 
<dt><b>--page-margin-bottom</b>=<i>MARGIN</i></dt> 
<dd>Set bottom page margin. (auto)</dd> 
<dt><b>--page-margin</b>=[ALL]</dt> 
 
<dt><b>--page-margin</b>=[TOP_BOTTOM],[LEFT_RIGHT]</dt> 
 
<dt><b>--page-margin</b>=[TOP],[LEFT_RIGHT],[BOTTOM]</dt> 
 
<dt><b>--page-margin</b>=[TOP],[RIGHT],[BOTTOM],[LEFT]</dt> 
<dd>Set page margin.</dd>
</dl>
<p>dRuby</p>
<dl> 
<dt><b>--[no-]use-druby</b></dt> 
<dd>Specify whether to use dRuby. (true)</dd> 
<dt><b>--druby-uri</b>=<i>URI</i></dt> 
<dd>Specify dRuby URI. (druby://127.0.0.1:10101)</dd> 
<dt><b>--[no-]output-druby-uri</b></dt> 
<dd>Specify whether to output dRuby URI. (false)</dd>
</dl>
<p>SOAP</p>
<dl> 
<dt><b>--[no-]use-soap</b></dt> 
<dd>Specify whether to use SOAP. (false)</dd> 
<dt><b>--soap-host</b>=<i>HOST</i></dt> 
<dd>Specify SOAP host as [HOST]. (0.0.0.0)</dd> 
<dt><b>--soap-port</b>=<i>PORT</i></dt> 
<dd>Specify SOAP port as [PORT]. (10103)</dd>
</dl>
<p>XML-RPC</p>
<dl> 
<dt><b>--[no-]use-xmlrpc</b></dt> 
<dd>Specify whether to use XML-RPC. (false)</dd> 
<dt><b>--xmlrpc-host</b>=<i>HOST</i></dt> 
<dd>Specify XML-RPC host as [HOST]. (0.0.0.0)</dd> 
<dt><b>--xmlrpc-port</b>=<i>PORT</i></dt> 
<dd>Specify XML-RPC port as [PORT]. (10104)</dd>
</dl>
<p>Public level</p>
<dl> 
<dt><b>--public-level</b>=<i>LEVEL</i></dt> 
<dd>Specify public level. Select from the following: [</dd> 
<dt>strict, move, read-size, change-size,</dt> 
<dd>size, read-source, change-source, source, control, all</dd> 
<dt>]</dt> 
<dd>(all)</dd>
</dl>
<p>Comment</p>
<dl> 
<dt><b>--comment-source</b>=<i>FILE</i></dt> 
<dd>Deprecated. Just ignored. Specify initial comment source. (default source)</dd> 
<dt><b>--comment-encoding</b>=<i>ENCODING</i></dt> 
<dd>Deprecated. Just ignored. Specify comment source encoding. (auto)</dd>
</dl>
<p>Migemo</p>
<dl> 
<dt><b>--migemo-dictionary-search-path</b>=<i>PATH1</i>,PATH2,...</dt> 
<dd>Specify search paths for Migemo static dictionary. (<i>/usr/share</i>, <i>/usr/local/share</i>)</dd> 
<dt><b>--migemo-dictionary-name</b>=<i>NAME</i></dt> 
<dd>Specify static dictionary name for Migemo. (migemo-dict)</dd>
</dl>
<p>3D</p>
<dl> 
<dt><b>--[no-]use-gl</b></dt> 
<dd>Specify whether to use OpenGL if available. (false)</dd>
</dl>
<p>Others</p>
<dl> 
<dt><b>--check-syntax</b></dt> 
<dd>Check slide source syntax and exit.</dd> 
<dt><b>--[no-]show-native-window-id</b> Show a native window ID of the Rabbit window if available.</dt> 
<dd>e.g. The ID is the ID of X resource on X window system. (false)</dd>
</dl>
<p>Common options</p>
<dl> 
<dt><b>--options-file</b>=<i>FILE</i></dt> 
<dd>Load options from FILE. (none)</dd> 
<dt><b>--locale-dir</b>=<i>DIR</i></dt> 
<dd>Specify locale dir as [DIR]. (auto)</dd> 
<dt><b>--logger-type</b>=<i>TYPE</i></dt> 
<dd>Specify logger type as [TYPE]. Select from [stderr, gui]. (STDERR)</dd> 
<dt><b>--log-level</b>=<i>LEVEL</i></dt> 
<dd>Specify log level as [LEVEL]. Select from [debug, info, warning, error, fatal, unknown]. (info)</dd> 
<dt><b>--help</b></dt> 
<dd>Show this message.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version.</dd>
</dl>
