---
title: "desktoptojson(8)"
name: "desktoptojson"
section: "8"
letter: "d"
url: "/docs/linux/man/8-desktoptojson/"
description: "desktoptojson – Converts a .desktop file to a .json file."
---

<p>desktoptojson – Converts a .desktop file to a .json file.</p> <h2>SYNOPSIS</h2>
<p>desktoptojson --input DESKTOP-FILE --output JSON-FILE</p><p>desktoptojson {--version | --help}</p><h2>DESCRIPTION</h2>
<p>The KService framework uses information contained in .desktop files to locate services, including plugins for Qt5-based applications and libraries. The Qt5 plugin system, however, uses JSON data embedded in the plugin itself. <b>desktoptojson</b> allows the information contained in a .desktop file to also be used as the embedded data for a Qt5 plugin by converting the .desktop file entries into JSON data.</p>
<p>The generated JSON data is a JSON object that maps the entries from the [Desktop Entry] group of the .desktop file. Any other groups are ignored. Most entries are just converted to JSON strings, but certain entries (such as Hidden and X-KDE-PluginInfo-EnabledByDefault) are known to be boolean values and converted as such, and similarly some (such as X-KDE-ServiceTypes and X-KDE-PluginInfo-Depends) are always converted to arrays of strings.</p> <h2>OPTIONS</h2>
<p><b>--input </b><b></b><i>DESKTOP-FILE</i></p>
<p>The .desktop file to convert.</p>
<p><b>--output </b><b></b><i>JSON-FILE</i></p>
<p>The file to write the generated JSON data to.</p>
<p><b>--help</b></p>
<p>Show a brief help text.</p>
<p><b>--version</b></p>
<p>Show version information.</p> <h2>USAGE</h2>
<p>Most users of this utility will use the CMake macro <b>kservice_desktop_to_json</b> as part of the process of building a plugin.</p>
 <pre>add_library(myplugin MODULE ${myplugin_SRCS})
kservice_desktop_to_json(myplugin myplugin.desktop)
</pre> <p>This will produce the JSON file myplugin.json, which can be referenced from the <b>K_PLUGIN_FACTORY_WITH_JSON</b> or <b>Q_PLUGIN_METADATA</b> macros.</p> <h2>BUGS</h2>
<p>Please use <b>KDE's bugtracker</b>[1] to report bugs.</p> <h2>AUTHORS</h2>
<p><b>Scarlett Clark</b> &lt;scarlett@scarlettgatelyclark.com&gt;</p>
<p>Wrote the original documentation.</p>
<p><b>Alex Merry</b> &lt;alexmerry@kde.org&gt;</p>
<p>Edited the documentation.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>KDE's bugtracker</dd>
</dl>
<p>https://bugs.kde.org</p>
